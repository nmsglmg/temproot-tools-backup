#!/usr/bin/env python3
"""从中关村在线(ZOL)抓取机型产品图，补充开放许可图源覆盖不到的机型。

- 通过 ZOL 品牌目录页定位机型详情页，不依赖外部搜索引擎。
- 图片取详情页产品图，统一转 800x600 尺寸落盘 photos/。
- 版权：ZOL 产品图版权属厂商/中关村在线，非开放许可，页面侧需标注来源。
- 型号匹配用全名精确比对（去空格、取括号前主体名），避免 K70/K70至尊版 之类错配。
"""
import json
import os
import re
import ssl
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_JSON = os.path.join(ROOT, 'device_images.json')
PHOTO_DIR = os.path.join(ROOT, 'photos')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
      'Referer': 'https://detail.zol.com.cn/'}
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

# slug -> (品牌关键词列表, 机型名候选列表)
TARGETS = {
    'oneplus_12': (['一加'], ['一加12']),
    'oneplus_ace_6': (['一加'], ['一加Ace 6']),
    'oneplus_ace_5_pro': (['一加'], ['一加Ace 5 Pro']),
    'oneplus_ace_3_pro': (['一加'], ['一加Ace 3 Pro']),
    'oppo_find_x8_ultra': (['OPPO'], ['OPPO Find X8 Ultra']),
    'oppo_find_n6': (['OPPO'], ['OPPO Find N6']),
    'realme_gt7_pro': (['真我'], ['真我GT7 Pro']),
    'realme_gt6': (['真我'], ['真我GT6']),
    'realme_gt5_pro': (['真我'], ['真我GT5 Pro']),
    'realme_neo7': (['真我'], ['真我Neo7']),
    'iqoo_13': (['iQOO'], ['iQOO 13']),
    'iqoo_neo8': (['iQOO'], ['iQOO Neo8']),
    'vivo_x_fold3_pro': (['vivo'], ['vivo X Fold3 Pro']),
    'redmi_k70': (['红米'], ['Redmi K70', '红米K70']),
    'poco_x6_pro': (['小米', 'POCO'], ['POCO X6 Pro', 'Poco X6 Pro']),
    'moto_razr_60_ultra': (['Moto', '摩托罗拉'], ['moto razr 60 Ultra', '摩托罗拉razr 60 Ultra']),
}

# 复用 fetch_device_images.py 里的别名表，保证页面 photoOf() 匹配逻辑一致
from fetch_device_images import CANDIDATES  # noqa: E402
ALIASES = {slug: aliases for slug, _q, aliases in CANDIDATES}
for slug, aliases in {
    'redmi_k70': [r'^redmik70$', r'^红米k70$'],
    'moto_razr_60_ultra': [r'^motorolarazr60ultra', r'^motorazr60ultra', r'^razr60ultra'],
}.items():
    ALIASES[slug] = aliases


def get(url, binary=False):
    last = None
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), context=CTX, timeout=25) as r:
                data = r.read()
                return data if binary else data.decode('gbk', errors='replace')
        except Exception as e:
            last = e
            time.sleep(2 * (attempt + 1))
    raise last


def norm(s):
    return re.sub(r'\s+', '', str(s)).lower()


def model_name(title):
    return re.split(r'[（(]', title)[0].strip()


def brand_pages(cate_base, index_path):
    """返回 [(品牌名, 列表页路径)]，并顺带返回分类下全部品牌目录。"""
    html = get(cate_base + index_path)
    pages = []
    for m in re.finditer(r'href="(/cell_phone_index/subcate\d+_(\d+)_list_1\.html)"[^>]*>([^<]+)</a>', html):
        if '手机' not in m.group(3) and m.group(3).strip() not in ('品牌',):
            pages.append((m.group(3).strip(), m.group(1)))
    return pages


def list_models(list_path):
    """抓一个品牌列表页，返回 {机型名: 详情页路径}。"""
    html = get('https://detail.zol.com.cn' + list_path)
    out = {}
    for m in re.finditer(r'href="(/cell_phone/index\d+\.shtml)"[^>]*title="([^"]+)"', html):
        name = model_name(m.group(2))
        out.setdefault(name, m.group(1))
    for m in re.finditer(r'href="(/cell_phone/index\d+\.shtml)"[^>]*>\s*([^<]{2,50})<', html):
        name = model_name(m.group(2))
        if name and name not in out:
            out.setdefault(name, m.group(1))
    return out


def detail_image(detail_path):
    """从详情页取产品图 URL（320x240 模板转 800x600）。"""
    html = get('https://detail.zol.com.cn' + detail_path)
    m = re.search(r'(https?://[a-z0-9.]*zol-img\.com\.cn/product/\d+_320x240/[a-z0-9/]+\.jpg)', html, re.I)
    if not m:
        m = re.search(r'(https?://[a-z0-9.]*zol-img\.com\.cn/product/\d+_(?:200x150|280x210)/[a-z0-9/]+\.jpg)', html, re.I)
    if not m:
        return None
    return m.group(1).replace('320x240', '800x600').replace('280x210', '800x600').replace('200x150', '800x600')


def main():
    index = json.load(open(OUT_JSON, encoding='utf-8'))
    todo = {slug: t for slug, t in TARGETS.items()
            if slug not in index or index[slug].get('source') != 'ZOL'}
    if not todo:
        print('nothing to do')
        return

    # 品牌目录：手机
    print('fetching phone brand index...')
    phones = brand_pages('https://detail.zol.com.cn', '/cell_phone/')
    brand_map = {}
    for name, path in phones:
        brand_map[norm(name)] = path
    print('phone brands:', len(brand_map))

    results = {}
    for slug, (brand_kws, model_cands) in todo.items():
        brand_path = None
        for kw in brand_kws:
            for bn, bp in brand_map.items():
                if norm(kw) in bn or bn in norm(kw):
                    brand_path = bp
                    break
            if brand_path:
                break
        if not brand_path:
            print('NOBRAND', slug, brand_kws)
            continue
        found = None
        for page_no in (1, 2, 3):
            p = brand_path.replace('_list_1.html', '_list_%d.html' % page_no)
            try:
                models = list_models(p)
            except Exception as e:
                print('ERR list', slug, page_no, e)
                break
            want = {norm(x) for x in model_cands}
            if want & {norm(x) for x in models}:
                for n, dp in models.items():
                    if norm(n) in want:
                        found = dp
                        break
                break
            time.sleep(1.0)
        if not found:
            print('MISS', slug, model_cands, '(品牌列表前3页未命中)')
            continue
        try:
            img = detail_image(found)
            if not img:
                print('NOIMG', slug, model_cands[0], found)
                continue
            blob = get(img, binary=True)
            ext = os.path.splitext(urllib.parse.urlparse(img).path)[1].lower() or '.jpg'
            fname = slug + ext
            for fn in os.listdir(PHOTO_DIR):
                if fn.startswith(slug + '.'):
                    os.remove(os.path.join(PHOTO_DIR, fn))
            with open(os.path.join(PHOTO_DIR, fname), 'wb') as f:
                f.write(blob)
            results[slug] = {
                'file': fname,
                'title': model_cands[0],
                'page': 'https://detail.zol.com.cn' + found,
                'license': '版权归厂商/中关村在线所有',
                'author': '厂商官方产品图（中关村在线收录）',
                'source': 'ZOL',
                'aliases': ALIASES.get(slug, []),
            }
            print('OK  ', slug, model_cands[0], '->', fname, len(blob), 'bytes')
        except Exception as e:
            print('ERR ', slug, type(e).__name__, e)
        time.sleep(1.5)

    if results:
        index.update(results)
        json.dump(index, open(OUT_JSON, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        used = {v.get('file') for v in index.values() if v.get('file')}
        for fn in os.listdir(PHOTO_DIR):
            if fn not in used:
                os.remove(os.path.join(PHOTO_DIR, fn))
    print('DONE ok=%d/%d' % (len(results), len(todo)))


if __name__ == '__main__':
    main()
