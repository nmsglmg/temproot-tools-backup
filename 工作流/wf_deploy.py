#!/usr/bin/env python3
"""工作流第 4-5 步：重建速查表 -> 全量校验 -> 部署 Pages -> GitHub 备份。

用法:
  python wf_deploy.py --dry-run   # 只重建+校验，不部署（核验后先跑这个）
  python wf_deploy.py             # 重建+校验+部署+备份
  python wf_deploy.py --skip-git  # 部署但不推 GitHub

校验项（任一失败即中止，不会部署坏数据）:
  1. 记录数 > 0，且比上次不减少（防止误删）
  2. 每条记录都有下载链接
  3. 无中文污染链接
  4. 内联 JS 语法通过（node --check）
  5. 品牌筛选抽查（可选，需 Edge）
"""
import argparse, json, os, re, shutil, subprocess, sys, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC_HTML = os.path.join(ROOT, '临时root机型工具速查表.html')
BUILD = os.path.join(ROOT, 'build_quick_table.py')
SITE_DIR = os.path.join(ROOT, 'deploy-site')
SITE_INDEX = os.path.join(SITE_DIR, 'index.html')
WRANGLER = os.path.join(ROOT, '.deploy-tools', 'node_modules', '.bin', 'wrangler.cmd')
BACKUP = os.path.join(ROOT, 'temproot-backup')
BACKUP_DIR = os.path.join(BACKUP, '速查表与脚本')
PROJECT = 'temproot-lookup'
URL = 'https://%s.pages.dev/' % PROJECT
STATS = os.path.join(ROOT, 'wf_review', 'last_stats.json')


def run(cmd, cwd=None, capture=False):
    print('  $', ' '.join(str(x) for x in cmd))
    if capture:
        return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    return subprocess.run(cmd, cwd=cwd)


def extract_records(html):
    m = re.search(r'var DATA\s*=\s*(\[.*?\])\s*;', html, re.S)
    if not m:
        raise RuntimeError('速查表中找不到 var DATA')
    return json.loads(m.group(1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--skip-git', action='store_true')
    args = ap.parse_args()

    print('=== 1/5 重建速查表 ===')
    r = run([sys.executable, BUILD], cwd=ROOT)
    if r.returncode != 0:
        raise SystemExit('重建失败，中止')

    print('=== 2/5 全量校验 ===')
    html = open(SRC_HTML, encoding='utf-8').read()
    data = extract_records(html)
    n = len(data)
    nlink = sum(1 for r in data if r.get('urls'))
    print('  记录数 %d，带链接 %d' % (n, nlink))
    if n == 0:
        raise SystemExit('校验失败：记录数为 0')

    prev = None
    if os.path.exists(STATS):
        try:
            prev = json.load(open(STATS, encoding='utf-8')).get('records')
        except Exception:
            pass
    if prev and n < prev:
        raise SystemExit('校验失败：记录数从 %d 减少到 %d，疑似误删' % (prev, n))

    if nlink != n:
        missing = [r.get('device', '')[:30] for r in data if not r.get('urls')]
        raise SystemExit('校验失败：%d 条记录无下载链接，例：%s' % (n - nlink, missing[:5]))

    bad = [u for r in data for u in r.get('urls', []) if re.search(r'[\u4e00-\u9fa5]', u)]
    if bad:
        raise SystemExit('校验失败：%d 条链接含中文字符，例：%s' % (len(bad), bad[:3]))

    m = re.search(r'<script>(.*?)</script>', html, re.S)
    if not m:
        raise SystemExit('校验失败：找不到内联脚本')
    chk = os.path.join(ROOT, '_wf_check.js')
    open(chk, 'w', encoding='utf-8').write(m.group(1))
    r = run(['node', '--check', chk], cwd=ROOT, capture=True)
    os.remove(chk)
    if r.returncode != 0:
        raise SystemExit('校验失败：JS 语法错误\n' + (r.stderr or '')[:600])

    print('  校验全部通过')

    json.dump({'records': n, 'with_link': nlink,
               'at': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')},
              open(STATS, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    if args.dry_run:
        print('\n[DRY-RUN] 校验通过，未部署、未备份。')
        return

    print('=== 3/5 复制到部署目录 ===')
    os.makedirs(SITE_DIR, exist_ok=True)
    shutil.copy2(SRC_HTML, SITE_INDEX)
    print('  ->', SITE_INDEX)

    print('=== 4/5 部署 Cloudflare Pages ===')
    if not os.path.exists(WRANGLER):
        raise SystemExit('找不到 Wrangler: %s' % WRANGLER)
    r = run([WRANGLER, 'pages', 'deploy', SITE_DIR, '--project-name', PROJECT, '--branch', 'main'], cwd=ROOT)
    if r.returncode != 0:
        raise SystemExit('Pages 部署失败')

    print('=== 5/5 GitHub 备份 ===')
    if not args.skip_git:
        shutil.copy2(SRC_HTML, os.path.join(BACKUP_DIR, '临时root机型工具速查表.html'))
        shutil.copy2(BUILD, os.path.join(BACKUP_DIR, 'build_quick_table.py'))
        msg = 'Update quick table %s (%d records)' % (datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), n)
        run(['git', 'add', '速查表与脚本/'], cwd=BACKUP)
        run(['git', 'commit', '-m', msg], cwd=BACKUP)
        r = run(['git', 'push', 'origin', 'HEAD:main'], cwd=BACKUP)
        if r.returncode != 0:
            print('  警告：GitHub 推送失败（不影响线上部署）')
    else:
        print('  跳过（--skip-git）')

    print('\n完成: %s' % URL)


if __name__ == '__main__':
    main()
