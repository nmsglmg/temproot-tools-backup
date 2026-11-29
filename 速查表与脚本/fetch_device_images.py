#!/usr/bin/env python3
"""从 Wikimedia Commons 抓取机型缩略图，供速查表展示。

- 只取 Commons 文件，保存本地 photos/，避免外链失效。
- 每个机型保留标题、作者、许可、文件页，供页面署名。
- 搜索结果保守过滤：标题必须命中型号 token，排除截图/广告/拆解/配件等。
- Commons 有 429 限速，脚本内置退避；抓不到的机型页面会自动显示占位图。
"""
import argparse
import json
import os
import re
import time
import html
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_JSON = os.path.join(ROOT, 'device_images.json')
PHOTO_DIR = os.path.join(ROOT, 'photos')
API = 'https://commons.wikimedia.org/w/api.php'
UA = 'TemprootLookupImageHarvester/1.0 (https://temproot-lookup.pages.dev/; local maintenance tool)'

# slug, Commons 查询词, 匹配速查表机型名的正则（作用于 norm() 后的字符串）
CANDIDATES = [
    ('oneplus_13', 'OnePlus 13', [r'^一加13$', r'^oneplus13$']),
    ('oneplus_13t', 'OnePlus 13T', [r'^一加13t$', r'^oneplus13t$', r'^13t$']),
    ('oneplus_12', 'OnePlus 12', [r'^一加12$', r'^oneplus12$']),
    ('oneplus_15', 'OnePlus 15', [r'^一加15$', r'^oneplus15$']),
    ('oneplus_ace_6', 'OnePlus Ace 6', [r'^一加ace6', r'^oneplusace6', r'^ace6']),
    ('oneplus_ace_5_pro', 'OnePlus Ace 5 Pro', [r'^一加ace5pro', r'^oneplusace5pro']),
    ('oneplus_ace_5', 'OnePlus Ace 5', [r'^一加ace5$', r'^oneplusace5$']),
    ('oneplus_ace_3_pro', 'OnePlus Ace 3 Pro', [r'^一加ace3pro', r'^oneplusace3pro']),
    ('oppo_find_x8_ultra', 'Find X8 Ultra', [r'^oppofindx8ultra', r'^findx8ultra']),
    ('oppo_find_x8', 'OPPO Find X8', [r'^oppofindx8$', r'^findx8$']),
    ('oppo_find_n5', 'OPPO Find N5', [r'^oppofindn5', r'^findn5']),
    ('oppo_find_n6', 'OPPO Find N6', [r'^oppofindn6', r'^findn6']),
    ('oppo_find_x7_ultra', 'OPPO Find X7 Ultra', [r'^oppofindx7ultra', r'^findx7ultra']),
    ('oppo_find_x9', 'OPPO Find X9', [r'^oppofindx9$', r'^findx9$']),
    ('oppo_find_x9_ultra', 'OPPO Find X9 Ultra', [r'^oppofindx9ultra', r'^findx9ultra']),
    ('realme_gt7_pro', 'realme GT7 Pro', [r'^realmegt7pro', r'^真我gt7pro']),
    ('realme_gt6', 'realme GT6', [r'^realmegt6$', r'^真我gt6$']),
    ('realme_gt5_pro', 'realme GT5 Pro', [r'^realmegt5pro', r'^真我gt5pro']),
    ('realme_neo7', 'realme Neo7', [r'^realmeneo7', r'^真我neo7']),
    ('iqoo_13', 'iQOO 13', [r'^iqoo13$']),
    ('iqoo_neo8', 'iQOO Neo8', [r'^iqooneo8$', r'^iqooneo8v2301a$']),
    ('vivo_x_fold3_pro', 'vivo X Fold3 Pro', [r'^vivoxfold3pro', r'^xfold3pro']),
    ('xiaomi_14_ultra', 'Xiaomi 14 Ultra', [r'^xiaomi14ultra', r'^小米14ultra']),
    ('redmi_k70', 'Redmi K70', [r'^redmik70', r'^红米k70']),
    ('poco_x6_pro', 'POCO X6 Pro', [r'^pocox6pro']),
    ('galaxy_s24', 'Samsung Galaxy S24', [r'^galaxys24$', r'^三星s24$', r'^s24$']),
    ('moto_razr_60_ultra', 'Motorola Razr 60 Ultra', [r'^motorolarazr60ultra', r'^motorazr60ultra', r'^razr60ultra']),
    ('honor_magic_v5', 'Honor Magic V5', [r'^荣耀magicv5', r'^honormagicv5', r'^magicv5']),
    ('infinix_gt30', 'Infinix GT 30', [r'^infinixgt30', r'^infinixgt30pro']),
    ('nothing_phone_3', 'Nothing Phone 3', [r'^nothingphone3', r'^nothingphone\(3\)']),
    ('asus_zenfone_12', 'Asus Zenfone 12', [r'^华硕zenfone12', r'^asuszenfone12', r'^zenfone12']),
    ('oneplus_pad_2_pro', 'OnePlus Pad 2 Pro', [r'^一加pad2pro', r'^一加平板2pro', r'^onepluspad2pro']),
    ('oppo_pad_4_pro', 'OPPO Pad 4 Pro', [r'^oppoad4pro', r'^oppopad4pro']),
    ('iqoo_pad5_pro', 'iQOO Pad5 Pro', [r'^iqoopad5pro']),
]

BAD = ['logo', 'icon', 'screenshot', 'wallpaper', 'case', 'cover', 'unboxing',
       'box', 'advert', 'poster', 'diagram', 'charging', 'sample', 'video',
       'review', 'banner', 'broken', 'slider', 'station', 'map', 'font',
       'camera module', 'about phone', 'sale', 'price', 'leaflet', 'manual',
       'shop', 'store', 'mall', 'package', 'contents', 'gearbest', 'ze620kl', 'zenfone5']
GOOD = ['back', 'front', 'phone', 'smartphone', 'rear', 'view', 'device']

# Commons 搜索漏掉时，Openverse 的备用查询词（含开源许可过滤）
OV_QUERY = {
    'infinix_gt30': 'Infinix GT 30 Pro',
    'nothing_phone_3': 'Nothing Phone (3)',
    'xiaomi_14_ultra': 'Xiaomi 14 Ultra',
    'oneplus_12': 'OnePlus 12',
}
# 这些条目 Commons 搜索容易选到店铺图/视频截图，优先用 Openverse 的精确匹配
PREFER_OV = {'xiaomi_14_ultra', 'nothing_phone_3', 'oneplus_12'}


def alnum(s):
    return re.sub(r'[^a-z0-9]+', '', str(s).lower())


def strip_tags(s):
    return html.unescape(re.sub(r'<[^>]+>', '', str(s or ''))).strip()


def commons_thumb(url):
    """把 upload.wikimedia.org 原图链接转成 420px 缩略图，减少体积。"""
    p = urllib.parse.urlparse(url)
    if 'upload.wikimedia.org' in p.netloc and p.path.startswith('/wikipedia/commons/') and '/thumb/' not in p.path:
        parts = p.path.split('/')
        if len(parts) >= 6:
            path = '/wikipedia/commons/thumb/' + '/'.join(parts[3:-1]) + '/' + parts[-1] + '/420px-' + parts[-1]
            return p._replace(path=path, query='').geturl()
    return url


def compress_photo(path, slug):
    """超过 400KB 的图压到 600px 长边 JPEG，避免页面体积失控。"""
    try:
        from PIL import Image
    except ImportError:
        return None
    if os.path.getsize(path) < 400_000:
        return None
    im = Image.open(path)
    im.thumbnail((600, 600), Image.LANCZOS)
    out = slug + '.jpg'
    bg = Image.new('RGB', im.size, 'white')
    rgba = im.convert('RGBA')
    bg.paste(rgba, mask=rgba.getchannel('A'))
    bg.save(os.path.join(PHOTO_DIR, out), 'JPEG', quality=84, optimize=True)
    os.remove(path)
    return out


def fetch(url, binary=False):
    last = None
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read() if binary else json.loads(r.read().decode('utf-8'))
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(min(40, 5 * (2 ** attempt)))
                continue
            raise
        except Exception as e:
            last = e
            time.sleep(2 * (attempt + 1))
    raise last


def search(query):
    params = {
        'action': 'query', 'generator': 'search', 'gsrsearch': query,
        'gsrnamespace': 6, 'gsrlimit': 12, 'prop': 'imageinfo',
        'iiprop': 'url|size|extmetadata', 'iiurlwidth': 420, 'format': 'json',
        'formatversion': 2,
    }
    url = API + '?' + urllib.parse.urlencode(params)
    data = fetch(url)
    pages = (data.get('query') or {}).get('pages') or []
    return sorted(pages, key=lambda p: p.get('index', 99))


def pick(query, pages, slug):
    tokens = [t for t in re.findall(r'[a-z0-9]+', query.lower()) if t]
    qnorm = alnum(query)
    bad_extra = []
    if 'ultra' not in tokens:
        bad_extra.append('ultra')
    if 'pro' not in tokens:
        bad_extra.append('pro')
    scored = []
    for p in pages:
        title = p.get('title', '')
        tnorm = alnum(title)
        if not tnorm or not all(tok in tnorm for tok in tokens):
            continue
        if any(b in tnorm for b in BAD + bad_extra):
            continue
        info = (p.get('imageinfo') or [{}])[0]
        thumb = info.get('thumburl') or info.get('url')
        if not thumb:
            continue
        score = 12 if qnorm in tnorm else 0
        score += sum(3 for w in GOOD if w in tnorm)
        score += max(0, 8 - abs(len(tnorm) - len(qnorm)) // 4)
        if re.search(r'\.(png|jpe?g)$', urllib.parse.urlparse(thumb).path, re.I):
            score += 1
        scored.append((score, p))
    if not scored:
        return None
    scored.sort(key=lambda x: -x[0])
    return scored[0][1]


def openverse_search(query):
    params = {'q': query, 'page_size': 12, 'license': 'cc0,pdm,by,by-sa'}
    url = 'https://api.openverse.org/v1/images/?' + urllib.parse.urlencode(params)
    data = fetch(url)
    return (data.get('results') or [])


def pick_openverse(query, results):
    tokens = [t for t in re.findall(r'[a-z0-9]+', query.lower()) if t]
    qnorm = alnum(query)
    bad_extra = ['ultra'] if 'ultra' not in tokens else []
    bad_extra += ['pro'] if 'pro' not in tokens else []
    scored = []
    for item in results:
        title = item.get('title') or ''
        tnorm = alnum(title)
        if not tnorm or not all(tok in tnorm for tok in tokens):
            continue
        if qnorm not in tnorm and tnorm not in qnorm:
            continue
        if any(b in tnorm for b in BAD + bad_extra):
            continue
        score = 15 if qnorm == tnorm else (10 if qnorm in tnorm else 0)
        score += sum(3 for w in GOOD if w in tnorm)
        score += max(0, 10 - abs(len(tnorm) - len(qnorm)) // 3)
        scored.append((score, item))
    if not scored:
        return None
    scored.sort(key=lambda x: -x[0])
    return scored[0][1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--refresh', default='', help='逗号分隔的 slug，强制重抓（覆盖已有图片）')
    args = ap.parse_args()
    refresh = set(x.strip() for x in args.refresh.split(',') if x.strip())

    os.makedirs(PHOTO_DIR, exist_ok=True)
    index = {}
    if os.path.exists(OUT_JSON):
        try:
            index = json.load(open(OUT_JSON, encoding='utf-8'))
        except Exception:
            index = {}
    ok, miss, skipped = 0, [], 0
    for slug, query, aliases in CANDIDATES:
        old = index.get(slug) or {}
        oldfile = os.path.join(PHOTO_DIR, old.get('file', ''))
        if slug not in refresh and old.get('file') and os.path.exists(oldfile):
            skipped += 1
            continue
        ovq = OV_QUERY.get(slug, query)
        chosen, source = None, ''
        try:
            if slug not in PREFER_OV:
                pages = search(query)
                chosen = pick(query, pages, slug)
                if chosen:
                    source = 'Commons'
            if not chosen:
                ov = pick_openverse(ovq, openverse_search(ovq))
                if ov:
                    chosen, source = ov, 'Openverse'
            if not chosen and slug not in PREFER_OV:
                pages = search(query)
                chosen = pick(query, pages, slug)
                if chosen:
                    source = 'Commons'
            if not chosen:
                miss.append(query)
                print('MISS', query, '| Commons/Openverse 均无合适真机图')
                time.sleep(1.5)
                continue

            # 覆盖旧图时清掉旧扩展名文件
            for fn in os.listdir(PHOTO_DIR):
                if fn.startswith(slug + '.'):
                    os.remove(os.path.join(PHOTO_DIR, fn))

            if source == 'Commons':
                info = (chosen.get('imageinfo') or [{}])[0]
                thumb = info.get('thumburl') or info.get('url')
                meta = info.get('extmetadata') or {}
                title = strip_tags(meta.get('ObjectName', {}).get('value') or chosen.get('title', ''))
                page = info.get('descriptionurl') or ('https://commons.wikimedia.org/wiki/' + urllib.parse.quote(chosen['title'].replace(' ', '_')))
                lic = strip_tags(meta.get('LicenseShortName', {}).get('value') or 'Commons')
                author = strip_tags(meta.get('Artist', {}).get('value') or 'Commons 贡献者')
            else:
                # Openverse 的 /thumb/ 端点常返回 424，直接用原图 URL（数量少，页面侧懒加载）
                thumb = chosen.get('url')
                title = chosen.get('title') or ''
                page = chosen.get('foreign_landing_url') or chosen.get('source_url') or ''
                lic = str(chosen.get('license') or 'Commons').upper()
                author = chosen.get('creator') or 'Openverse 贡献者'

            ext = os.path.splitext(urllib.parse.urlparse(thumb).path)[1].lower()
            if ext not in ('.jpg', '.jpeg', '.png', '.webp'):
                ext = '.jpg'
            fname = slug + ext
            with open(os.path.join(PHOTO_DIR, fname), 'wb') as f:
                f.write(fetch(thumb, binary=True))
            fname = compress_photo(os.path.join(PHOTO_DIR, fname), slug) or fname
            index[slug] = {
                'file': fname, 'title': title, 'page': page,
                'license': lic, 'author': author, 'source': source,
                'aliases': aliases,
            }
            ok += 1
            print('OK  ', query, '->', fname, '|', source, '|', title[:60])
        except Exception as e:
            miss.append(query)
            print('ERR ', query, type(e).__name__, e)
        time.sleep(1.5)
    json.dump(index, open(OUT_JSON, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    used = {v.get('file') for v in index.values() if v.get('file')}
    for fn in os.listdir(PHOTO_DIR):
        if fn not in used:
            os.remove(os.path.join(PHOTO_DIR, fn))
    print('DONE ok=%d miss=%d skipped=%d' % (ok, len(miss), skipped))
    print('MISS_LIST', ' | '.join(miss))


if __name__ == '__main__':
    main()
