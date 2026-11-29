#!/usr/bin/env python3
"""工作流第 3 步：把核验通过的记录写入汇总 HTML（供 build_quick_table.py 抽取）。

输入 wf_review/approved.json，格式为对象数组，每条字段：
  device 必填  机型/设备（多个用 / 分隔）
  tool   必填  工具名
  kernel 可选  内核串
  cve    可选  CVE 编号
  link   可选  下载链接（URL）
  note   可选  验证状态 / 要点
  source 可选  来源作者
  kind   可选  默认「适配」

用法:
  python wf_apply.py                          # 读取 approved.json
  python wf_apply.py --file xxx.json          # 指定文件
  python wf_apply.py --dry-run                # 只预览要写入的表格，不落盘

写入后会在汇总 HTML 末尾追加一个「核验新增」章节，build_quick_table.py
能识别表头 ['机型 / 设备','可用工具',...] 并自动抽取。
"""
import argparse, json, os, datetime, re

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, '酷安临时root案例与工具汇总.html')
APPROVED = os.path.join(ROOT, 'wf_review', 'approved.json')
HISTORY = os.path.join(ROOT, 'wf_review', 'applied_history.jsonl')


def esc(s):
    return (str(s or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def cell_link(s):
    """把 URL 转成 <a>；多个链接用空格分隔。"""
    if not s:
        return ''
    parts = str(s).split()
    out = []
    for p in parts:
        if p.startswith('http'):
            out.append('<a href="%s" target="_blank">%s</a>' % (esc(p), esc(p[:46])))
        else:
            out.append(esc(p))
    return ' '.join(out)


def build_table(recs):
    head = ['机型 / 设备', '可用工具', '内核', '漏洞', '下载', '备注', '来源']
    th = ''.join('<th>%s</th>' % h for h in head)
    trs = ''
    for r in recs:
        cells = [
            esc(r.get('device', '')),
            esc(r.get('tool', '')),
            esc(r.get('kernel', '')),
            esc(r.get('cve', '')),
            cell_link(r.get('link', '')),
            esc(r.get('note', '')),
            esc(r.get('source', '')),
        ]
        trs += '<tr>' + ''.join('<td>%s</td>' % c for c in cells) + '</tr>\n'
    return '<div class="table-wrap"><table class="grid"><thead><tr>%s</tr></thead><tbody>\n%s</tbody></table></div>' % (th, trs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--file', default=APPROVED)
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()

    if not os.path.exists(args.file):
        raise SystemExit('找不到核验结果文件: %s' % args.file)
    data = json.load(open(args.file, encoding='utf-8'))
    if isinstance(data, dict):
        data = data.get('records', [])
    recs = [r for r in data if r.get('device') and r.get('tool')]
    if not recs:
        raise SystemExit('没有有效记录（需要 device + tool）')

    now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
    sid = 'sec-wf-%s' % datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    table = build_table(recs)
    section = (
        '\n<section class="blk lvl-h2" id="%s" data-cves="" data-kernels="" data-link="0">'
        '<h2 class="blk-head">核验新增（%s）<button class="collapse" title="折叠/展开" type="button">−</button></h2>'
        '<div class="tags"></div>\n<p>工作流核验通过的新增记录，共 %d 条。</p>\n%s\n</section>\n'
    ) % (sid, now, len(recs), table)

    print('待写入 %d 条记录:\n' % len(recs))
    for r in recs:
        print('  %s | %s | %s | %s' % (r['device'][:28], r['tool'][:20], r.get('kernel', '')[:24], r.get('link', '')[:36]))
    if args.dry_run:
        print('\n[DRY-RUN] 不落盘。预览章节:\n', section[:800])
        return

    original = open(SRC, encoding='utf-8').read()
    html = original
    if sid in html:
        raise SystemExit('章节 id 已存在，请稍后重试')
    # 在 body 结束前插入（兼容有无 </body>）
    if '</body>' in html:
        html = html.replace('</body>', section + '</body>', 1)
    else:
        html += section
    # 备份原文件
    bak = SRC + '.bak-wf'
    open(bak, 'w', encoding='utf-8').write(original)
    open(SRC, 'w', encoding='utf-8').write(html)

    with open(HISTORY, 'a', encoding='utf-8') as f:
        f.write(json.dumps({'at': now, 'sid': sid, 'records': recs}, ensure_ascii=False) + '\n')

    print('\n已写入汇总 HTML: %s' % SRC)
    print('章节 id: %s' % sid)
    print('备份: %s' % bak)


if __name__ == '__main__':
    main()
