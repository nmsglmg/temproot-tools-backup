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
PHOTO_DIR = os.path.join(ROOT, 'photos')
SITE_PHOTOS = os.path.join(SITE_DIR, 'photos')
WRANGLER = os.path.join(ROOT, '.deploy-tools', 'node_modules', '.bin', 'wrangler.cmd')
BACKUP = os.path.join(ROOT, 'temproot-backup')
BACKUP_DIR = os.path.join(BACKUP, '速查表与脚本')
PROJECT = 'temproot-lookup'
URL = 'https://%s.pages.dev/' % PROJECT
STATS = os.path.join(ROOT, 'wf_review', 'last_stats.json')
KLINE_SRC = os.path.join(ROOT, '编年史_日K图.html')
KLINE_SITE = os.path.join(SITE_DIR, 'kline.html')
KLINE_BACKUP = os.path.join(BACKUP_DIR, '编年史_日K图.html')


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
    ap.add_argument('--allow-decrease', action='store_true',
                    help='允许记录数比上次减少（有意剔除时放行，跳过误删保护）')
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
        if args.allow_decrease:
            print('  记录数 %d -> %d，已 --allow-decrease 放行（有意剔除）' % (prev, n))
        else:
            raise SystemExit('校验失败：记录数从 %d 减少到 %d，疑似误删（确属有意剔除请加 --allow-decrease）' % (prev, n))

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
    if os.path.isdir(PHOTO_DIR):
        used = set()
        img_json = os.path.join(ROOT, 'device_images.json')
        if os.path.exists(img_json):
            try:
                used = {v.get('file') for v in json.load(open(img_json, encoding='utf-8')).values() if v.get('file')}
            except Exception:
                pass
        if os.path.isdir(SITE_PHOTOS):
            shutil.rmtree(SITE_PHOTOS)
        os.makedirs(SITE_PHOTOS, exist_ok=True)
        for fn in sorted(used):
            src = os.path.join(PHOTO_DIR, fn)
            if os.path.exists(src) and os.path.getsize(src) > 0:
                shutil.copy2(src, os.path.join(SITE_PHOTOS, fn))
        print('  ->', SITE_PHOTOS, '(%d files)' % len(os.listdir(SITE_PHOTOS)))

    if os.path.exists(KLINE_SRC):
        shutil.copy2(KLINE_SRC, KLINE_SITE)
        print('  ->', KLINE_SITE)
    else:
        print('  警告：找不到 K 线页源文件 %s（跳过，线上沿用旧版）' % KLINE_SRC)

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
        if os.path.exists(KLINE_SRC):
            shutil.copy2(KLINE_SRC, KLINE_BACKUP)
        for extra in ('device_images.json', 'fetch_device_images.py', 'zol_device_images.py'):
            src = os.path.join(ROOT, extra)
            if os.path.exists(src):
                shutil.copy2(src, os.path.join(BACKUP_DIR, extra))
        counter_src = os.path.join(ROOT, 'counter-worker')
        counter_dst = os.path.join(BACKUP_DIR, 'counter-worker')
        if os.path.isdir(counter_src):
            if os.path.isdir(counter_dst):
                shutil.rmtree(counter_dst)
            shutil.copytree(counter_src, counter_dst)
        if os.path.isdir(PHOTO_DIR):
            dst = os.path.join(BACKUP_DIR, 'photos')
            if os.path.isdir(dst):
                shutil.rmtree(dst)
            os.makedirs(dst, exist_ok=True)
            for fn in sorted(used):
                src = os.path.join(PHOTO_DIR, fn)
                if os.path.exists(src) and os.path.getsize(src) > 0:
                    shutil.copy2(src, os.path.join(dst, fn))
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
