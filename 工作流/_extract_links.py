import json, urllib.request, os, re, time, html, datetime

cfg = json.load(open(os.path.join(os.getenv('APPDATA'), 'com.coolapk.desktop', 'agent-bridge.json'), encoding='utf-8'))
BASE = 'http://127.0.0.1:%d' % cfg.get('port', 47653)
HDR = {'Authorization': 'Bearer ' + cfg['token'], 'User-Agent': 'Mozilla/5.0 link-ext'}
OUT = 'wf_review'


def get(path, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(BASE + path, headers=HDR)
            with urllib.request.urlopen(req, timeout=25) as r:
                return json.load(r)
        except Exception as e:
            if i < retries - 1:
                time.sleep(2)
            else:
                return {'ERR': str(e)}


c = json.load(open(OUT + '/candidates.json', encoding='utf-8'))
# 资源形态（正文里挂着下载/附件/口令的才算"有链接"候选）
RES = re.compile(r'查看链接|点击链接|附件|网盘|密码[:：]|提取码|123pan|drive\.|蓝奏')
tgt = [x for x in c if RES.search((x.get('text_full') or '') + (x.get('text') or ''))]
# 按 作者+正文前缀 去重，同一作者刷屏只留一条
seen, uniq = set(), []
for x in tgt:
    k = (x['user'], x['text'][:80])
    if k in seen:
        continue
    seen.add(k)
    uniq.append(x)
print('挂资源形态候选: %d, 去重后: %d' % (len(tgt), len(uniq)))

a_re = re.compile(r'<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', re.S)
res = {}
for i, x in enumerate(uniq):
    d = get('/v1/feed/' + x['id'])
    raw = ''
    if d.get('code') == 200 and d.get('data'):
        raw = d['data'].get('message') or ''
    pairs = [(html.unescape(h).strip(), re.sub(r'<[^>]+>', '', t).strip()) for h, t in a_re.findall(raw)]
    real = [h for h, t in pairs if re.match(r'https?://', h, re.I)]
    # 站内相对链接（/feed /product /user）和酷安话题 tag 不算
    site = [h for h, t in pairs if h.startswith('/')]
    res[x['id']] = {
        'no': x['no'], 'user': x['user'], 'score': x.get('score'),
        'kernels': x.get('kernels') or [], 'cves': x.get('cves') or [],
        'text': (x.get('text') or '')[:300],
        'real_urls': real, 'site_urls': site, 'text_link': [t for h, t in pairs if re.match(r'https?://', h, re.I)],
    }
    if (i + 1) % 8 == 0:
        print('  %d/%d' % (i + 1, len(uniq)), flush=True)
    time.sleep(1.1)

json.dump(res, open(OUT + '/候选_带链接.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
have = [v for v in res.values() if v['real_urls']]
print('有真实 http 链接的: %d / %d' % (len(have), len(res)))
for v in sorted(have, key=lambda a: (a['no']), reverse=False):
    print('#%-3d %-14s %s' % (v['no'], v['user'], ' '.join(v['real_urls'])))
