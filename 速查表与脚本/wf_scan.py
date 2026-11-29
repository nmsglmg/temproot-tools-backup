#!/usr/bin/env python3
"""工作流第 1-2 步：酷安采集 + 筛选去重 -> 生成核验清单。

用法:
  python wf_scan.py                      # 默认采集最近 24 小时
  python wf_scan.py --hours 12           # 指定时间窗
  python wf_scan.py --hours 48 --detail  # 同时拉取候选正文详情

产物 (wf_review/ 目录):
  candidates.json   结构化候选（供核验后写入汇总文档）
  核验清单.html      带勾选框的可视化清单（浏览器打开勾选，导出编号）
  run_meta.json     本次运行的关键词、时间窗、统计
"""
import argparse, json, os, re, time, html, urllib.request, urllib.parse, datetime, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, 'wf_review')
os.makedirs(OUT, exist_ok=True)

cfg = json.load(open(os.path.join(os.getenv('APPDATA'), 'com.coolapk.desktop', 'agent-bridge.json'), encoding='utf-8'))
BASE = 'http://127.0.0.1:%d' % cfg.get('port', 47653)
HDR = {'Authorization': 'Bearer ' + cfg['token'], 'User-Agent': 'Mozilla/5.0 coolapk-wf'}

KEYWORDS = [
    '临时root', '临时root免解bl锁', '免解bl', '提权', '一键root', '内核', '漏洞', '适配', 'uname',
    '98260', '43499', '99491', 'DirtyFrag', '43284', '43500', '53316',
    '手雷', 'DFRoot', 'GhostKey', 'GhostLock', 'KSuRoot', '月虹', 'Shark', 'TimerRoot',
    'RootMyVivo', 'DashRoot', '幽影', 'uhidroot', '绿手雷', 'HOneClick', '4系临时root',
]
MAXPAGE = {'临时root': 14, '临时root免解bl锁': 14, '免解bl': 8, '提权': 10,
           '一键root': 6, '内核': 6, '漏洞': 5, '适配': 6, 'uname': 4}

# 重点监控作者：从关注页整理，采集时定向补搜，核验清单里标记【关注】
WATCH_FILE = os.path.join(OUT, 'watch_authors.json')
watch = json.load(open(WATCH_FILE, encoding='utf-8')) if os.path.exists(WATCH_FILE) else {}
WATCH_NAMES = [n for n in watch.get('names', []) if n not in watch.get('excluded', [])]
EXCLUDED = watch.get('excluded', [])
# 作者 -> UID 映射（有 UID 直接拉动态，避免同名账号误拉）
watch_authors = watch.get('authors', {})
WATCH_UIDS = {n: str(v.get('uid') or '') for n, v in watch_authors.items() if v.get('uid')}

NOISE = ['有偿', '接单', '私信我', '私我', '便宜教', '包退', '小黄鱼', '闲鱼', 'QQ群', '微信群',
         '求教', '求大佬', '怎么临时root', '怎么弄', '求助', '不会弄', '谁能帮', '有大佬能帮',
         '收费', '代root', '远程root', '拜师', '出售', '卖号']
SIGNAL = ['发布', '更新', '新增', '支持', '适配', '已测', '实测', '成功', '开源', 'github',
          '下载', '链接', '蓝奏', '夸克', '123云盘', '迅雷', 'alipan', 'pan.quark', '内核',
          'uname', '机型', '一键', '提权', '工具', '新工具', '版本', '98260', '43499',
          '99491', 'DirtyFrag', 'kernel', 'KernelSU', '光鸭']
KRE = re.compile(r'(?<![\d.])(4\.14|4\.19|5\.4|5\.10|5\.15|6\.1|6\.6|6\.7|6\.12|6\.18)(?=\.|\b)')
CRE = re.compile(r'CVE-2026-\d+')
URLRE = re.compile(r'https?://[^\s<>"\']+')


def get(path, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(BASE + path, headers=HDR)
            with urllib.request.urlopen(req, timeout=25) as r:
                return json.loads(r.read().decode('utf-8'))
        except Exception as e:
            if i == retries - 1:
                print('  ERR', path[:60], repr(e), file=sys.stderr)
                return None
            time.sleep(1.5)


def clean(s):
    s = re.sub(r'<br\s*/?>', '\n', s or '', flags=re.I)
    s = re.sub(r'</p>', '\n', s, flags=re.I)
    s = re.sub(r'<[^>]+>', '', s)
    return html.unescape(s).strip()


def evaluate(text, username):
    """给候选打分并抽取关键字段。返回 (score, kernels, cves, urls, is_noise)。"""
    low = (text or '').lower()
    noisy = [n for n in NOISE if n in text]
    # 「发布/开源/新增/实测」能抵消求助噪声
    offset = any(k in text for k in ['发布', '开源', '新增', '支持', '实测', '成功'])
    is_noise = bool(noisy) and not offset
    score = sum(1 for s in SIGNAL if s.lower() in low)
    urls = list(dict.fromkeys(URLRE.findall(text or '')))
    return score, sorted(set(KRE.findall(text or ''))), sorted(set(CRE.findall(text or ''))), urls, is_noise


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--hours', type=float, default=24, help='采集时间窗（小时）')
    ap.add_argument('--detail', action='store_true', help='拉取候选正文详情')
    ap.add_argument('--max-detail', type=int, default=200, help='最多拉多少条详情（链接多在正文里，建议拉全）')
    args = ap.parse_args()

    now = datetime.datetime.now()
    cutoff = now.timestamp() - args.hours * 3600
    print('采集时间窗: %s ~ %s (%gh)' % (
        datetime.datetime.fromtimestamp(cutoff).strftime('%m-%d %H:%M'),
        now.strftime('%m-%d %H:%M'), args.hours))

    feeds, stats = {}, []
    for kw in KEYWORDS:
        maxp = MAXPAGE.get(kw, 3)
        nnew = 0
        for page in range(1, maxp + 1):
            d = get('/v1/search?q=%s&type=feed&page=%d' % (urllib.parse.quote(kw), page))
            if not d or d.get('code') != 200:
                break
            rows = d.get('data') or []
            if not rows:
                break
            stop = False
            for x in rows:
                try:
                    dt = int(x.get('dateline') or 0)
                except Exception:
                    dt = 0
                if dt < cutoff:
                    stop = True
                    continue
                fid = str(x.get('id') or x.get('entityId'))
                if fid and fid not in feeds:
                    x['_kw'] = kw
                    feeds[fid] = x
                    nnew += 1
            if stop:
                break
            time.sleep(1.0)
        stats.append((kw, nnew))
        print('  %-18s 新增 %d' % (kw, nnew), flush=True)
        time.sleep(0.9)

    # 关注作者定向补搜：用作者名作为关键词，抓可能被通用词漏掉的动态
    if WATCH_NAMES:
        print('关注作者定向补搜 (%d 位，其中 %d 位有 UID)...' % (len(WATCH_NAMES), len(WATCH_UIDS)))
        for name in WATCH_NAMES:
            uid = WATCH_UIDS.get(name, '')
            if not uid:
                # 无 UID：搜用户并做精确名校验，防止同名误拉
                d = get('/v1/search?q=%s&type=user&page=1' % urllib.parse.quote(name))
                data = (d or {}).get('data') or []
                exact = [u for u in data if str(u.get('username') or '').lower() == name.lower()
                         or str(u.get('displayUsername') or '') == name]
                if not exact:
                    if data:
                        print('  %-16s 跳过（无精确匹配，首位=%s）' % (name, data[0].get('username')))
                    continue
                uid = str(exact[0].get('uid') or exact[0].get('entityId') or '')
            if not uid:
                continue
            ud = get('/v1/user/%s/feeds?page=1' % uid)
            if ud and ud.get('code') == 200 and ud.get('data'):
                added = 0
                for x in ud['data']:
                    dt = int(x.get('dateline') or 0)
                    fid = str(x.get('id') or x.get('entityId'))
                    if dt >= cutoff and fid and fid not in feeds:
                        x['_kw'] = '关注:' + name
                        feeds[fid] = x
                        added += 1
                if added:
                    print('  %-16s 补 %d 条' % (name, added))
            time.sleep(0.6)

    print('去重后时间窗内动态:', len(feeds))

    candidates = []
    for fid, x in feeds.items():
        text = clean(x.get('message'))
        score, kern, cves, urls, is_noise = evaluate(text, x.get('username') or '')
        if is_noise:
            continue
        if score < 2 and not urls:
            continue
        uname = x.get('username') or ''
        candidates.append({
            'id': fid,
            'time': datetime.datetime.fromtimestamp(int(x.get('dateline') or 0)).strftime('%m-%d %H:%M'),
            'user': uname,
            'watched': uname in WATCH_NAMES,
            'kw': x.get('_kw', ''),
            'text': text[:600],
            'score': score,
            'kernels': kern,
            'cves': cves,
            'urls': urls,
            'has_link': bool(urls),
        })

    # 关注作者优先，其次高分，再按时间倒序
    candidates.sort(key=lambda c: (bool(c.get('watched')), c['score'], c['time']), reverse=True)

    if args.detail and candidates:
        print('拉取正文详情 (%d 条)...' % min(args.max_detail, len(candidates)))
        for i, c in enumerate(candidates[:args.max_detail]):
            d = get('/v1/feed/' + c['id'])
            if d and d.get('code') == 200 and d.get('data'):
                full = clean(d['data'].get('message'))
                c['text_full'] = full[:2000]
                sc, kern, cves, urls, _ = evaluate(full, c['user'])
                c['kernels'] = sorted(set(c['kernels'] + kern))
                c['cves'] = sorted(set(c['cves'] + cves))
                c['urls'] = list(dict.fromkeys(c['urls'] + urls))
                c['has_link'] = bool(c['urls'])
            if (i + 1) % 10 == 0:
                print('  %d/%d' % (i + 1, min(args.max_detail, len(candidates))), flush=True)
            time.sleep(0.8)

    # 编号，写入文件
    for i, c in enumerate(candidates, 1):
        c['no'] = i

    json.dump(candidates, open(os.path.join(OUT, 'candidates.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    meta = {
        'run_at': now.strftime('%Y-%m-%d %H:%M:%S'),
        'hours': args.hours,
        'keywords': KEYWORDS,
        'raw': len(feeds),
        'candidates': len(candidates),
        'with_link': sum(1 for c in candidates if c['has_link']),
        'detail': args.detail,
        'stats': stats,
    }
    json.dump(meta, open(os.path.join(OUT, 'run_meta.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    write_review_html(candidates, meta)
    print('\n候选 %d 条（带链接 %d 条）-> %s' % (len(candidates), meta['with_link'], OUT))
    print('核验清单: %s' % os.path.join(OUT, '核验清单.html'))


def esc(s):
    return html.escape(str(s or ''))


def write_review_html(cands, meta):
    """生成带勾选框的核验清单：可搜索、全选、导出选中编号。"""
    rows = []
    for c in cands:
        linkflag = ('<span class="ok">有链接</span>' if c['has_link']
                    else '<span class="bad">无链接</span>')
        if c.get('watched'):
            linkflag = '<span class="watch">关注</span> ' + linkflag
        urls = ' '.join('<a href="%s" target="_blank">%s</a>' % (esc(u), esc(u[:40])) for u in c['urls'][:3])
        tags = ' '.join('<span class="tag k">%s</span>' % esc(k) for k in c['kernels'])
        tags += ' '.join('<span class="tag c">%s</span>' % esc(v) for v in c['cves'])
        rows.append(
            '<tr data-no="%d" data-txt="%s">'
            '<td><input type="checkbox" class="pick" value="%d"></td>'
            '<td class="no">%d</td><td>%s</td><td>%s</td><td class="score">%d</td>'
            '<td>%s</td><td class="mid">%s%s<div class="urls">%s</div></td></tr>' % (
                c['no'], esc((c['text'] + c['user'] + ' '.join(c['kernels'])).lower()),
                c['no'], c['no'], esc(c['time']), esc(c['user']), c['score'],
                linkflag, tags, esc(c['text'][:240]), urls))
    html_doc = '''<!doctype html><meta charset="utf-8"><title>酷安候选核验清单</title>
<style>
body{font:14px/1.6 system-ui,sans-serif;margin:0;padding:20px;background:#f7f7f8;color:#222}
h1{font-size:18px;margin:0 0 6px}.meta{color:#666;font-size:13px;margin-bottom:14px}
.bar{display:flex;gap:10px;align-items:center;margin-bottom:12px;flex-wrap:wrap}
input[type=text]{padding:7px 10px;border:1px solid #ccc;border-radius:6px;font-size:14px;min-width:220px}
button{padding:7px 14px;border:1px solid #185FA5;background:#185FA5;color:#fff;border-radius:6px;cursor:pointer}
button.ghost{background:#fff;color:#185FA5}
#out{width:100%;box-sizing:border-box;padding:8px;font:13px monospace;margin-top:12px}
table{border-collapse:collapse;width:100%;background:#fff;font-size:13px}
th,td{border:1px solid #e3e3e6;padding:7px 9px;text-align:left;vertical-align:top}
th{background:#eef2f7;position:sticky;top:0}tr:hover td{background:#fafbfd}
.no{color:#888;width:34px}.score{width:40px;text-align:center}.mid{max-width:620px}
.ok{color:#0F6E56;background:#E1F5EE;padding:1px 6px;border-radius:4px;white-space:nowrap}
.bad{color:#A32D2D;background:#FCEBEB;padding:1px 6px;border-radius:4px;white-space:nowrap}
.watch{color:#534AB7;background:#EEEDFE;padding:1px 6px;border-radius:4px;white-space:nowrap}
.tag{padding:1px 5px;border-radius:4px;margin-right:3px;font-size:12px;white-space:nowrap}
.tag.k{background:#E6F1FB;color:#0C447C}.tag.c{background:#FAEEDA;color:#854F0B}
.urls{margin-top:4px}.urls a{color:#185FA5;text-decoration:none;margin-right:8px;word-break:break-all}
</style>
<h1>酷安候选核验清单</h1>
<div class="meta">运行 __RUN_AT__ · 时间窗 __HOURS__h · 原始 __RAW__ 条 → 候选 __CANDS__ 条 · 带链接 __WITHLINK__ 条</div>
<div class="bar">
 <input type="text" id="q" placeholder="搜索机型 / 内核 / 作者 / 工具…">
 <button class="ghost" onclick="selFilter(1)">全选可见</button>
 <button class="ghost" onclick="selFilter(0)">清空</button>
 <button onclick="exportNo()">导出选中编号</button>
 <span id="cnt" class="meta"></span>
</div>
<table><thead><tr><th></th><th>#</th><th>时间</th><th>作者</th><th>分</th><th>链接</th><th>内容 / 内核 / CVE / 链接</th></tr></thead>
<tbody>__ROWS__</tbody></table>
<textarea id="out" rows="2" placeholder="选中编号会显示在这里，复制发给我即可"></textarea>
<script>
var q=document.getElementById('q'),picks=[].slice.call(document.querySelectorAll('.pick'));
function vis(){return [].slice.call(document.querySelectorAll('tbody tr')).filter(function(r){return r.style.display!=='none'})}
q.addEventListener('input',function(){var v=q.value.toLowerCase().trim();document.querySelectorAll('tbody tr').forEach(function(r){r.style.display=(!v||r.dataset.txt.indexOf(v)>=0)?'':'none'})});
function selFilter(on){vis().forEach(function(r){r.querySelector('.pick').checked=!!on});upd()}
function upd(){var n=picks.filter(function(p){return p.checked}).length;document.getElementById('cnt').textContent='已选 '+n+' 条'}
picks.forEach(function(p){p.addEventListener('change',upd)});
function exportNo(){var ns=picks.filter(function(p){return p.checked}).map(function(p){return +p.value});
 document.getElementById('out').value=ns.join(',');document.getElementById('out').select();
 try{document.execCommand('copy')}catch(e){}
 document.getElementById('cnt').textContent='已导出 '+ns.length+' 条编号';}
</script>'''
    html_doc = (html_doc.replace('__RUN_AT__', esc(meta['run_at']))
                .replace('__HOURS__', str(meta['hours']))
                .replace('__RAW__', str(meta['raw']))
                .replace('__CANDS__', str(len(cands)))
                .replace('__WITHLINK__', str(meta['with_link']))
                .replace('__ROWS__', '\n'.join(rows)))
    open(os.path.join(OUT, '核验清单.html'), 'w', encoding='utf-8').write(html_doc)


if __name__ == '__main__':
    main()
