#!/usr/bin/env python3
"""从汇总 HTML 抽取记录，生成「按厂家/机型 + 按工具」联动速查页。"""
import re, json, os, zipfile, collections
from bs4 import BeautifulSoup

D = 'C:/Users/Administrator/WorkBuddy/2026-11-26-19-16-29/'
SRC = D + '酷安临时root案例与工具汇总.html'
OUT = D + '临时root机型工具速查表.html'

soup = BeautifulSoup(open(SRC, encoding='utf-8').read(), 'html.parser')
records = []
KRE = re.compile(r'(?<![\d.])(4\.14|4\.19|5\.4|5\.10|5\.15|6\.1|6\.6|6\.7|6\.12|6\.18)(?=\.|\b)')
CRE = re.compile(r'CVE-2026-\d+')


def txt(node):
    if node is None:
        return ''
    return re.sub(r'\s+', ' ', node.get_text(' ', strip=True)).replace('\xa0', ' ').strip()


def links_from_text(s):
    return list(dict.fromkeys(re.findall(r'https?://[^\s<>"\']+', s or '')))


def links(node):
    if node is None:
        return []
    out = []
    for a in node.find_all('a', href=True):
        u = a['href'].strip()
        if u.startswith('http') and u not in out:
            out.append(u)
    for u in links_from_text(txt(node)):
        if u not in out:
            out.append(u)
    return out


def kernels(s):
    return sorted(set(KRE.findall(s or '')))


TOOL_CVE = [
    (r'GhostLock|LSPrivilege|KSuRoot|RootMyVivo', 'CVE-2026-43499'),
    (r'手雷|DFRoot|DirtyFrag(?!X)', 'CVE-2026-43284'),
    (r'TimerRoot|GhostKey', 'CVE-2026-98260'),
    (r'99491|lhasa31|uhidroot', 'CVE-2026-99491'),
    (r'ExtractKit|53316', 'CVE-2026-53316'),
]


# 无下载链接且无工具/无内核的纯宣称、求助、未发布、负面传闻记录，不进速查表
DROP_SOURCE = {'@爱玩机的大峰 11-28 机型清单'}
DROP_TOOL = {'（未公开）', '求解', '求包'}
DROP_KIND = {'待适配', '不采纳'}
# 来源展示归一：无意义占位合并为「未标注」，渠道/作者仍作为来源保留
SOURCE_NORM = {
    '': '未标注', '—': '未标注', '同上': '未标注', '见动态': '未标注',
    '原帖无链接': '未标注', '原帖无直链，作者 AI 自制工具（@东风风光你就）': '未标注',
    '原帖预告，未发布（@Himer）': '未标注', '原帖指向模块区': '未标注',
    '投币自取（含 shizuku-next）': '未标注', '原帖教程': '未标注',
    '见 7.1': '未标注', '见 7.1 白鹿链接': '未标注', '见 7.1 方法': '未标注',
    '评论区': '未标注', '评论区取包': '未标注', '进组织免费': '未标注',
    '网盘总资源': '未标注', '月虹内': '未标注', '安装包': '未标注',
    'GitHub 开源，GPL-3.0': '未标注', 'RS鹤辞': '酷安实测帖',
}
NOISE_SOURCE = re.compile(r'^(求|求解|求包|\(|（|@|原帖|见|未|iQOO Z9x$|OPPO Pad 4 Pro$|荣耀 Play9c$|荣耀 WIN|vivo Pad3 Pro$|X300S$)')


def add(device='', model='', system='', kernel='', tool='', cve='', link='', note='', source='', kind='适配', sec=None):
    kernel = re.sub(r'\s+', ' ', kernel or '').strip(' `')
    if hasattr(device, 'get_text'):
        device = txt(device)
    # 「覆盖 A/B/C...」这类清单总览不是具体机型，避免被拆成假机型污染品牌筛选
    if re.match(r'^\s*覆盖', str(device)) and str(device).count('/') >= 2:
        device = '多机型（原帖清单总览，未列具体机型）'
    if hasattr(link, 'find_all'):
        urls, link = links(link), txt(link)
    else:
        link = re.sub(r'\s+', ' ', link or '').strip(' `')
        urls = links_from_text(link)
    blob = ' '.join([device, model, system, kernel, tool, cve, link, note, source])
    found = set(CRE.findall(blob))
    for pat, cv in TOOL_CVE:
        if re.search(pat, str(tool or ''), re.I):
            found.add(cv)
    kind = {'明确不支持': '负面', '负面记录': '负面', '工具缺口': '待适配',
            '求工具': '待适配', '求确认': '待适配',
            '求完整 profile 或带 BTF 固件': '待适配'}.get(kind, kind)
    rec = {
        'device': txt(device) if hasattr(device, 'get_text') else str(device or ''),
        'model': str(model or ''), 'system': str(system or ''),
        'kernel': str(kernel or ''), 'kf': kernels(str(kernel or '')),
        'tool': str(tool or ''), 'cve': sorted(found),
        'link': str(link or ''), 'urls': urls,
        'note': str(note or ''), 'source': str(source or ''), 'kind': kind,
    }
    if any([rec['device'], rec['kernel'], rec['tool']]):
        records.append(rec)


def rows_of(table):
    return [[td for td in tr.find_all(['td', 'th'])] for tr in table.find_all('tr')]


# 手雷提权（工具 4 / sec-7）的下载页：所有 DirtyFrag v1.17 适配行共用
def section_links(sid):
    sec = soup.find('section', id=sid)
    return [a['href'] for a in sec.find_all('a', href=True) if a['href'].startswith('http')] if sec else []


DF_LINKS = section_links('sec-7')


def section_devices(sec):
    """从工具章节的「适配机型 / 已知实测机型 / 适配对象」条目里抽机型名。"""
    out = []
    for li in sec.find_all('li'):
        strong = li.find('strong')
        if not strong:
            continue
        label = txt(strong)
        if not re.search(r'适配机型|已知实测机型|支持机型|适配对象', label):
            continue
        content = txt(li)
        content = re.sub(r'^' + re.escape(label) + r'\s*[:：]\s*', '', content)
        for part in re.split(r'\s*[\/｜|、，,；;]\s*', content):
            p = re.sub(r'[（(][^）)]*[）)]', '', part).strip(' 。；;：:、')
            p = re.sub(r'^(仅|支持|含)', '', p)
            p = re.sub(r'(已验证|测试通过|可用)$', '', p).strip()
            if not p or len(p) > 45:
                continue
            bad = ['HyperOS', '联发科', '部分', '原版', '系统', '架构', 'Android', 'KMI',
                   '管理器', '内核', '版本', '全系', '全机型', '配套', '非单一', '设备表',
                   '项目', '清单', '文档', '.md', 'arm64', 'UAPI', 'boot', '步骤', '作者',
                   '教程', '下载', '链接', '说明', '配置', '脚本', '签名', '尾号', '补丁',
                   '数字', '支持', '下载页', '管理器', '环境']
            bad2 = ['无需', '自动识别', '保证', '明确列出', '可用联网', '等功能', '同源', '亲测',
                    '见工具', '已更新', '方案', '教程', '不绑', '按内核', '未列', '冷门', '部分不支持']
            if any(w in p for w in bad2):
                continue
            if any(w.lower() in p.lower() for w in bad):
                continue
            if re.fullmatch(r'(vivo|OPPO|iQOO|小米|一加|三星|荣耀|Pixel|红米|真我|realme|谷歌|华为)', p, re.I):
                continue
            if len(p) < 4 and not re.search(r'\d', p):
                continue
            if p not in out:
                out.append(p)
    return out

for table in soup.find_all('table'):
    sec = table.find_parent('section')
    rows = rows_of(table)
    if not rows:
        continue
    head = [txt(x) for x in rows[0]]
    data = rows[1:]

    def cell(r, name, default=''):
        for i, h in enumerate(head):
            if name in h:
                return txt(r[i]) if i < len(r) else default
        return default

    def cellhtml(r, name):
        for i, h in enumerate(head):
            if name in h:
                return r[i] if i < len(r) else None
        return None

    if head[:3] == ['内核族', '内核串', '适配机型']:
        for r in data:
            status = cell(r, '状态')
            add(device=cell(r, '适配机型'), kernel=cell(r, '内核串'),
                tool='手雷 / DFRoot（DirtyFrag v1.17）', cve='CVE-2026-43284',
                link=' '.join(DF_LINKS), note=status + ' · 下载页见工具 4',
                source='忍者_神龟', kind='适配', sec=sec)
    elif head[:3] == ['内核', '构建尾号', '适配机型']:
        for r in data:
            add(device=cell(r, '适配机型'), kernel=cell(r, '内核') + '（尾号 ' + cell(r, '构建尾号') + '）',
                tool='AAA-临时ROOT', note='按内核尾号精确匹配', source='忍者_神龟', kind='适配', sec=sec)
    elif head[:2] == ['机型 / 设备', '可用工具']:
        for r in data:
            add(device=cell(r, '机型'), tool=cell(r, '可用工具'), kernel=cell(r, '内核'),
                link=cellhtml(r, '下载'), note=cell(r, '备注'), source=cell(r, '来源'), kind='适配', sec=sec)
    elif '工具/案例' in head:
        for r in data:
            add(device=cell(r, '手机型号'), tool=cell(r, '工具'), kernel=cell(r, '版本/内核'),
                cve=cell(r, '漏洞'), link=cellhtml(r, '下载'), note='动态ID ' + cell(r, '动态ID'), kind='案例', sec=sec)
    elif head[:2] == ['工具', '适配对象']:
        for r in data:
            add(device=cell(r, '适配对象'), tool=cell(r, '工具'), cve=cell(r, '漏洞'),
                note=cell(r, '要点'), source=cell(r, '获取') or cell(r, '作者'), kind='工具', sec=sec)
    elif head[:2] == ['工具', '机型']:
        for r in data:
            add(device=cell(r, '机型'), model=cell(r, '型号'), system=cell(r, '系统'),
                kernel=cell(r, '内核'), tool=cell(r, '工具'), note=cell(r, '验证状态'),
                source=cell(r, '来源作者'), kind='适配', sec=sec)
    elif head[:2] == ['机型', '内核/版本备注']:
        for r in data:
            add(device=cell(r, '机型'), kernel=cell(r, '内核'), tool='11月28日新增机型清单',
                note=cell(r, '内核/版本备注'), source='颜川爱搞机Y', kind='宣称', sec=sec)
    elif head[:2] == ['所需工具/文件', '机型']:
        for r in data:
            add(device=cell(r, '机型'), model=cell(r, '型号'), system=cell(r, '系统'),
                kernel=cell(r, '内核'), tool=cell(r, '所需工具'), note=cell(r, '备注'),
                source=cell(r, '作者'), kind='待适配', sec=sec)
    elif head[:2] == ['工具 / 链路', '漏洞 / 链路']:
        for r in data:
            add(device=cell(r, '适配对象'), tool=cell(r, '工具'), cve=cell(r, '漏洞'),
                note=cell(r, '要点'), link=cellhtml(r, '下载'), source=cell(r, '来源'), kind='工具', sec=sec)
    elif head[:2] == ['机型', '型号 / 系统'] or (head and head[0] == '机型' and '内核（uname -r）' in head):
        for r in data:
            add(device=cell(r, '机型'), model=cell(r, '型号'), system=cell(r, '系统'),
                kernel=cell(r, '内核'), tool=cell(r, '工具'), note=cell(r, '结果'),
                link=cellhtml(r, '下载'), source=cell(r, '来源'), kind='适配', sec=sec)
    elif head[:2] == ['模式', '机制']:
        for r in data:
            add(device=cell(r, '机型范围'), kernel=cell(r, '内核'), tool='Help Root v1.6.33 · ' + cell(r, '模式'),
                note=cell(r, '注意'), link='https://api.xionggaoai.online/r/k01-40?c=ca', kind='工具', sec=sec)
    elif head[:2] == ['机型 / 来源', '型号']:
        for r in data:
            add(device=cell(r, '机型'), model=cell(r, '型号'), kernel=cell(r, '内核'),
                note=cell(r, '现象'), source=cell(r, '来源'), kind=cell(r, '状态') or '负面', sec=sec)
    elif head[:2] == ['实现', '仓库 / 下载']:
        for r in data:
            add(device=cell(r, '机型'), kernel=cell(r, '内核'), tool=cell(r, '实现'),
                link=cellhtml(r, '仓库'), cve='CVE-2026-99491', kind='工具', sec=sec)

# 工具章节里的真实链接
for sec in soup.find_all('section', id=re.compile(r'^sec-\d+$')):
    sid = int(sec.get('id').split('-')[1])
    if not (4 <= sid <= 35):
        continue
    head = sec.find(['h2', 'h3'])
    if not head:
        continue
    name = txt(head).replace('−', '').strip()
    if not name or name.startswith(('工具 ×', '3.')):
        continue
    us = [a['href'] for a in sec.find_all('a', href=True) if a['href'].startswith('http')]
    devs = section_devices(sec)
    kern = (sec.get('data-kernels') or '').replace(',', ' / ')
    cv = sec.get('data-cves') or ''
    if devs:
        for dev in devs:
            add(device=dev, tool=name, kernel=kern, cve=cv,
                link=' '.join(dict.fromkeys(us)), note='工具章节列出的适配机型',
                source='工具章节', kind='工具', sec=sec)
    else:
        add(device='多机型（原帖未列具体机型）', tool=name, kernel=kern, cve=cv,
            link=' '.join(dict.fromkeys(us)), note='见原汇总工具条目',
            kind='工具', sec=sec)

# 用户提供的 TimerRoot 半官方适配列表
TIMER_TXT = r'C:/Users/Administrator/Downloads/适配列表.txt'
TIMER_URL = 'https://wwbuq.lanzoum.com/b007v04pcb'
if os.path.exists(TIMER_TXT):
    for line in open(TIMER_TXT, encoding='utf-8-sig'):
        parts = line.rstrip('\n\r').split('\t')
        if len(parts) < 3 or not parts[1].strip():
            continue
        fam, kern, dev = parts[0].strip(), parts[1].strip(), parts[2].strip()
        add(device=dev.replace('|', ' / '), kernel=kern, tool='TimerRoot',
            cve='CVE-2026-98260', link=TIMER_URL,
            note='密码 424H · 半官方下载 · 内核族 ' + fam, source='适配列表.txt', kind='适配')

# 11.28 新增机型清单：从汇总文档详情里抽出的具体机型（此前被笼统「覆盖…」串盖住）
LIST1128_URL = 'https://drive.uc.cn/s/9e39cbf129454?public=1'
for dev in ['华硕 Zenfone 12', '华硕 Zenfone 11 Ultra', '华硕 ROG Phone 9',
            '联想拯救者平板 Gen5', '联想小新 Pad Pro 12.7', '联想 Yoga Tab Plus',
            '红魔 11 Pro+', '摩托罗拉 Razr Fold', 'Nothing Phone 3', 'Infinix GT30 Pro']:
    add(device=dev, tool='11.28 新增可临时root机型清单',
        link=LIST1128_URL, note='清单更新帖列出（宣称覆盖，非实测）',
        source='11.28 新增机型清单', kind='适配')

# uhidroot 官方适配清单（docs/supported-devices.md，2026-11-28）
# 旧的「13 个机型」概括行已被逐机型清单取代，避免重复与误拆分
records = [r for r in records if not (r['tool'] == 'uhidroot' and '欧加真 SM8750' in r['device'])]
UHID_JSON = D + 'uhidroot_supported.json'
if os.path.exists(UHID_JSON):
    uh = json.load(open(UHID_JSON, encoding='utf-8'))
    uurls = uh['downloads']
    for dev in uh['devices']:
        for b in dev['builds']:
            add(device=dev['name'], model=dev['code'], system='、'.join(b['rom']),
                kernel=b.get('release') or '%s（build %s）' % (b['k'], b['id']), tool='uhidroot',
                cve='CVE-2026-99491 / CVE-2026-98499', link=' '.join(uurls),
                note='%s · %s · 系统版本 %d 个 · 按完整 uname -r 精确选档' % (
                    dev['code'], dev['level'], len(b['rom'])),
                source='uhidroot 官方适配文档', kind='适配')

# 用户手机传来的本地工具包：补录汇总文档未收录的工具与机型
LOCAL = r'C:/Users/Administrator/Desktop/临时root工具'
if os.path.isdir(LOCAL):
    src = '手机传递本地包'
    # OPPO 4 系 temproot v2.3：APK 内置 devices.json
    oppo_apk = os.path.join(LOCAL, 'OPPO 系列', 'base.apk')
    if os.path.exists(oppo_apk):
        try:
            z = zipfile.ZipFile(oppo_apk)
            dj = json.loads(z.read('assets/devices.json').decode('utf-8'))
            for dev in dj['devices']:
                add(device=dev['label'], model=' / '.join(dev['models'][:4]),
                    kernel='4.19（载荷 %s）' % dev.get('version', ''),
                    tool='OPPO 4系提权 / temproot v2.3',
                    note='包名 com.xiao.temproot v2.3 · %s · 平台 %s · 载荷来自 4系提权文件.zip' % (
                        dev.get('note', ''), dev.get('platform', '')),
                    source=src, kind='工具')
        except Exception as e:
            print('OPPO local parse error', e)
    # 其他本地独立工具
    local_rows = [
        ('vivo V2547DA（PD2547M） / iQOO 15（PD2505）', 'PD2547M',
         '6.12.58-android16-6-gdf8d34cadbf7-abogki584560711-4k',
         'OneClick Root PD2547M r2.2', 'CVE-2026-99491',
         'https://github.com/Yunnijian/CVE-2026-99491',
         'pc-autoclaw 2026-11-28 一键包；载荷 Yunnijian tools/w61258（GPL-2.0）；model+kernel 双对，一次开机仅一次；本地 zip r2.2-public_20261128'),
        ('多机型（包名 df.root）', '', '', 'DirtyFragX v2.0.0', 'CVE-2026-98260', '',
         '本地 APK；用户归入 CVE-2026-98260；与 DirtyFrag v1.17 同包名但版本 2.0.0'),
        ('vivo PD2118 / PD2055（专用包）', '', '', 'GhostLock PD2118 v0.6.1', 'CVE-2026-43499', '',
         '本地 APK；包名 dev.pd2118.ghostlock；内置 pd2055_exploit / perfleak2 / koreloc'),
        ('iQOO Neo3（PD1981）', '', '', 'amm工具 v0.9（GhostLock PD1981）', 'CVE-2026-43499', '',
         '本地 APK；包名 com.pdroot.app；内置 ghostlock_pd1981 / ksu_uapi_patched.ko'),
        ('OPPO Reno6 Pro+', '', '', 'OneClick Reno6 Pro+ v1.0', '', '',
         '本地 APK；包名 com.penm00.oneclick；内置 f.bin，未标注漏洞与内核'),
        ('iQOO Neo5', '', '', 'GhostLock v0.1.0 + SukiSU Nova v3.3.1', 'CVE-2026-43499', '',
         '本地 zip（IQOONEO5临时root.zip）：Ghostlock_0.1.0.apk、KernelSU_v3.3.1.apk、Shizuku-Next 14.0.33、LSPosed/Zygisk'),
        ('OPPO 4 系（A2/A1s/A55/A57/A97/A58/A95/Reno5Pro/Reno6/Reno7SE/Reno8）', '', '4.19',
         'OPPO4系提权 v1.15（载荷包）', '', '',
         '本地 APK com.laity.oppo4ksu v1.15 + 提权文件.zip（10 个机型载荷包）'),
    ]
    for dev, model, kern, tool, cve, link, note in local_rows:
        add(device=dev, model=model, kernel=kern, tool=tool, cve=cve,
            link=link, note=note, source=src, kind='工具')

seen, uniq = set(), []
for r in records:
    key = (r['device'], r['kernel'], r['tool'], r['link'][:80], r['note'][:40])
    if key not in seen:
        seen.add(key)
        uniq.append(r)
records = uniq

# ---- 清理：无工具下载链接的纯宣称 / 传闻 / 求助记录 ----
def is_rumor(r):
    s, t, k, u = r['source'], r['tool'], r['kind'], r['urls']
    if s == '颜川爱搞机Y' and k == '宣称':
        return True                      # 11.28 清单：无工具无链接的纯宣称
    if s == '11.28 新增机型清单':
        return True                      # 从同一清单补录的机型（链接只是清单帖）
    if s == '@爱玩机的大峰 11-28 机型清单' or k == '不采纳':
        return True
    if '预告' in s and '未发布' in s:
        return True
    if re.match(r'^[一二三四五六七八九十]+、', t):
        return True                      # 章节标题混入
    if k == '待适配' and not u:
        return True                      # 求工具/需求帖，不是成功案例
    if t.strip() in ('', '同上', '（未公开）', '（作者未公开工具名）', '求解', '求包') and not u:
        return True
    return False

before = len(records)
records = [r for r in records if not is_rumor(r)]
print('rumor removed', before - len(records))

# ---- 来源归一：占位 / 错位 / 零散单条作者合并 ----
src_count = collections.Counter(r['source'] for r in records)
for r in records:
    s = r['source']
    if s in SOURCE_NORM:
        r['source'] = SOURCE_NORM[s]
    elif NOISE_SOURCE.match(s):
        r['source'] = '未标注'
    elif r['urls'] and re.search(r'网盘|商店|镜像|提取码', s):
        # 带真实链接的渠道来源：去掉冗长作者后缀，保留渠道名便于筛选
        m = re.match(r'([^（(]+)', s)
        r['source'] = m.group(1).strip() if m and m.group(1).strip() else s
    elif src_count[s] <= 2 and not re.search(r'官方|文档|本地包|章节|适配列表|忍者', s):
        if s and r['kind'] in ('适配', '工具', '案例'):
            r['note'] = (r['note'] + ' · ' if r['note'] else '') + '来源：' + s
        r['source'] = '酷安实测帖'

# 光鸭云盘备份包：给无下载链接的记录统一补上合集链接
GUANGYA_URL = 'https://www.guangyapan.com/s/1974105069891584008_awwI2NyhnxiEXkqp'
gy_added = 0
for r in records:
    if not r['urls']:
        r['urls'] = [GUANGYA_URL]
        r['link'] = GUANGYA_URL
        r['note'] = (r['note'] + ' · ' if r['note'] else '') + '光鸭云盘工具合集（备份包）'
        gy_added += 1
print('guangya added', gy_added)

# 原帖无公开直链的工具：标注「QQ群/评论区获取，链接为社区备份包」
# 依据：汇总文档各工具条目的「下载 / 获取」字段如实记录
NO_DIRECT = [
    ('轮椅', 'QQ群 / 私信'),           # 工具19：主页组织获取 / 私信发群 / 加企鹅
    ('4系临时root工具', 'QQ群 / 组织'),  # 工具17：工具主页组织获取
    ('4系提权 / temproot', 'QQ群 / 群内'),  # OPPO 4系 temproot：本地包/群内分发
    ('山茶yu', '私信白名单'),           # 工具22：私信作者加云端白名单
    ('lhasa31', '评论区 / 网盘内'),     # 工具23：动态未给直链，网盘内取
    ('月虹提权助手', '原帖 / 评论区'),   # 工具28：原帖/评论区取
    ('iQOO Neo8', '评论区'),            # 工具30：看评论区取包
    ('全量包 资源总览', '网盘 / QQ群'),   # iQOO 资源合集：无单一直链
    ('免 ADB', '评论区'),               # momo12166 / 礼貌的Lim 版
    ('KsuRoot + GhostLock', '评论区'),
]
NO_DIRECT_FLAG = '⚠️ 原帖无公开直链'
NO_DIRECT_NOTE = '原帖未给公开直链（QQ群 / 评论区 / 私信获取），表中为社区备份包链接，非作者官方发布 · 版权归原作者，如不妥还请原作者莫怪'
def no_direct_note(tool):
    for kw, via in NO_DIRECT:
        if kw.lower() in tool.lower():
            return NO_DIRECT_FLAG + '（' + via + '获取）'
    return ''
nd_cnt = 0
for r in records:
    flag = no_direct_note(r['tool'])
    if flag:
        r['note'] = (flag + ' · ' + r['note']) if r['note'] else flag
        r['no_direct'] = True
        nd_cnt += 1
print('no-direct marked', nd_cnt)

# 机型串清洗：无具体机型的描述统一为占位，避免污染品牌筛选
PLACEHOLDER = re.compile(r'^(按内核版本匹配|多机型|全机型|适配机型|见工具|其他不保证|帖中称|应用内|esim|5-6 系内核|见 7\.1|主内核|[0-9]+\s*系基本|^6\.\d+\s*[；;])')
for r in records:
    if PLACEHOLDER.match(r['device']) or (not re.search(r'[A-Za-z\u4e00-\u9fa5]{2,}\d|[A-Za-z]{3,}', r['device']) and '多机型' in r['device']):
        r['device'] = '多机型（按内核匹配，未列具体机型）'

# ---- 作者主页映射：仅挂已精确核实 uid 的酷安作者；无酷安主页但有开源仓库的挂 GitHub ----
# 核实方式：酷安搜索 type=user 精确匹配用户名；R鑫/ColdWindy 由私信/动态 uid 直接确认。
AUTHOR_HOME = {
    '忍者_神龟': 'https://www.coolapk.com/u/42115602',
    '细节kmi': 'https://www.coolapk.com/u/44504488',
    '小宛2026': 'https://www.coolapk.com/u/1190416',
    '网盘专员': 'https://www.coolapk.com/u/44402286',
    '时念提权': 'https://www.coolapk.com/u/28900464',
    '风易冷': 'https://www.coolapk.com/u/41576374',
    '吴月': 'https://www.coolapk.com/u/11721652',
    '熊稿玩机带练': 'https://www.coolapk.com/u/2523768',
    'R鑫他居然': 'https://www.coolapk.com/u/2286959',
    'ColdWindy冷风': 'https://www.coolapk.com/u/23347323',
    'NKU100': 'https://www.coolapk.com/u/0',  # 占位，下行用 GitHub 覆盖
}
AUTHOR_HOME['NKU100'] = 'https://github.com/NKU100'
author_n = 0
for r in records:
    src = str(r.get('source', ''))
    base = src.replace('(关注)', '').strip()
    url = AUTHOR_HOME.get(src) or AUTHOR_HOME.get(base)
    if not url:
        # note 里点名的作者（source 被归一成"酷安实测帖"的情况）
        blob = str(r.get('note', ''))
        for name, u in AUTHOR_HOME.items():
            if name in blob:
                url = u
                base = name
                break
    if url:
        r['author'] = base
        r['authorUrl'] = url
        author_n += 1
print('author home attached', author_n)

data_json = json.dumps(records, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

# K 线数据（可 Root 机型累积，编年史收官版）——内嵌到速查表顶部
try:
    _kl = json.load(open(D + '编年史_日K数据.json', encoding='utf-8'))
    kline_json = json.dumps(_kl, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
except Exception as _e:
    print('kline data load error', _e)
    kline_json = '{"days":[],"candles":[],"total":0}'

tpl = r'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>临时 root 机型 · 内核 · 工具速查表</title>
<style>
:root{--bg:#080d18;--bg2:#0d1526;--panel:rgba(18,27,45,.86);--panel-solid:#121b2d;--panel2:#19243a;--line:rgba(130,165,215,.18);--line2:rgba(130,165,215,.34);--fg:#eaf1ff;--dim:#a1b2cd;--muted:#7689a6;--accent:#5bd0ff;--accent2:#9b8cff;--cve:#ff9e7a;--kern:#77e0a8;--brand:#c4a6ff;--warn:#ffb86b;--shadow:0 16px 38px rgba(0,0,0,.28);--radius:14px}
body.light{--bg:#f3f7fd;--bg2:#e8eff9;--panel:rgba(255,255,255,.9);--panel-solid:#fff;--panel2:#f0f4fb;--line:rgba(45,75,125,.16);--line2:rgba(45,75,125,.3);--fg:#14213a;--dim:#53667f;--muted:#7a8aa3;--accent:#0b7fd4;--accent2:#6d4bd8;--cve:#c64d20;--kern:#128252;--brand:#6f45c4;--warn:#a05a00;--shadow:0 12px 30px rgba(30,60,110,.12)}
*{box-sizing:border-box}
body{margin:0;min-height:100vh;background:radial-gradient(1100px 560px at 8% -12%,rgba(91,208,255,.15),transparent 62%),radial-gradient(900px 520px at 92% -6%,rgba(155,140,255,.15),transparent 58%),linear-gradient(180deg,var(--bg),var(--bg2));color:var(--fg);font:14px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI","Microsoft YaHei",sans-serif}
body:before{content:"";position:fixed;inset:0;pointer-events:none;background-image:linear-gradient(rgba(130,165,215,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(130,165,215,.045) 1px,transparent 1px);background-size:44px 44px;-webkit-mask-image:linear-gradient(to bottom,rgba(0,0,0,.55),transparent 70%);mask-image:linear-gradient(to bottom,rgba(0,0,0,.55),transparent 70%);z-index:0}
.wrap{position:relative;z-index:1;max-width:1560px;margin:0 auto;padding:24px 22px 70px}
.topbar{display:flex;align-items:center;gap:15px;margin-bottom:16px}
.logo{width:54px;height:54px;flex:none;border-radius:15px;background:linear-gradient(135deg,var(--accent),var(--accent2));display:grid;place-items:center;box-shadow:0 12px 28px rgba(91,208,255,.22)}
.logo svg{width:34px;height:34px}
.brandtxt{min-width:0;flex:1}
h1{font-size:23px;margin:0;letter-spacing:.4px;line-height:1.25}
.eyebrow{font-size:10.5px;letter-spacing:2.4px;color:var(--accent);font-weight:700;text-transform:uppercase;margin-bottom:2px}
.sub{color:var(--dim);font-size:12.5px;margin-top:3px}
.stats{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}
.stat{background:var(--panel);border:1px solid var(--line);border-radius:11px;padding:8px 13px;font-size:11.5px;color:var(--dim);backdrop-filter:blur(8px)}
.stat b{color:var(--fg);font-size:15px;margin-right:5px}
.stat-hit{border-color:rgba(122,183,255,.38);color:var(--accent)}
.stat-hit b{color:var(--accent)}
.toolbar{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:12px;box-shadow:var(--shadow);margin-bottom:14px;backdrop-filter:blur(12px)}
.controls{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
#q{flex:2 1 360px;min-width:260px;background:var(--panel2);border:1px solid var(--line);border-radius:10px;color:var(--fg);padding:11px 14px;font-size:14px;outline:none}
#q:focus{border-color:var(--accent);box-shadow:0 0 0 3px rgba(91,208,255,.14)}
select{background:var(--panel2);border:1px solid var(--line);border-radius:9px;color:var(--fg);padding:9px 10px;font-size:12.5px;outline:none;max-width:190px}
select:focus{border-color:var(--accent)}
label.chk{color:var(--dim);font-size:12.5px;display:flex;align-items:center;gap:6px;cursor:pointer;white-space:nowrap;border:1px solid var(--line);border-radius:9px;padding:8px 10px;background:var(--panel2)}
button{background:var(--panel2);border:1px solid var(--line);border-radius:9px;color:var(--dim);padding:9px 12px;font-size:12.5px;cursor:pointer;transition:.15s}
button:hover{color:var(--fg);border-color:var(--accent)}
button:focus-visible,select:focus-visible,input:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
button.vbtn.on{color:#07121f;background:linear-gradient(135deg,var(--accent),var(--accent2));border-color:transparent;font-weight:700}
button.icon{min-width:38px;padding:9px 10px}
.count{color:var(--dim);font-size:12.5px;margin:0 0 10px}
.count b{color:var(--accent)}
.notice{background:rgba(255,158,122,.08);border:1px solid rgba(255,158,122,.28);border-radius:12px;padding:11px 14px;margin-bottom:14px;font-size:12.5px;color:var(--warn);line-height:1.7}
.notice b{color:var(--cve)}
.about{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px;margin-bottom:14px}
.about-col{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.about-col h3{margin:0 0 8px;font-size:14px;color:var(--accent)}
.about-col p{margin:0;font-size:12.5px;color:var(--dim);line-height:1.8}
.about-col ul{margin:0;padding-left:18px;font-size:12.5px;color:var(--dim);line-height:1.9}
.about-col ul b{color:var(--fg);font-weight:600}
.footer{margin-top:26px;padding-top:14px;border-top:1px solid var(--line);color:var(--dim);font-size:12px;display:flex;flex-wrap:wrap;gap:6px 18px;align-items:center}
.footer b{color:var(--accent)}
.footer a{color:var(--dim)}
#hits{white-space:nowrap}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(268px,1fr));gap:13px}
.devcard{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;cursor:pointer;transition:.18s;box-shadow:var(--shadow);content-visibility:auto;contain-intrinsic-size:268px 240px}
.devcard:hover{transform:translateY(-3px);border-color:var(--line2);box-shadow:0 20px 44px rgba(0,0,0,.3)}
.thumb{height:112px;position:relative;display:grid;place-items:center;overflow:hidden;background:radial-gradient(circle at 50% 110%,rgba(91,208,255,.2),transparent 60%),linear-gradient(135deg,rgba(155,140,255,.16),rgba(91,208,255,.08))}
.thumb:after{content:"";position:absolute;left:50%;bottom:-28px;width:130px;height:130px;transform:translateX(-50%);border-radius:50%;border:1px solid rgba(130,165,215,.16)}
.thumb img{position:relative;z-index:2;width:100%;height:100%;object-fit:contain;padding:9px 0 2px}
.thumb .ph{position:relative;z-index:0;font-size:27px;font-weight:800;letter-spacing:2px;color:rgba(234,241,255,.24);text-shadow:0 2px 12px rgba(0,0,0,.15)}
body.light .thumb .ph{color:rgba(20,40,80,.2)}
.photocap{position:absolute;z-index:2;right:8px;bottom:7px;font-size:9.5px;color:var(--dim);background:rgba(6,12,22,.5);padding:2px 6px;border-radius:5px}
body.light .photocap{background:rgba(255,255,255,.82)}
.cardbody{padding:11px 13px 12px} .cauthor{display:inline-block;margin-top:7px;font-size:11px;color:var(--accent);text-decoration:none;opacity:.85} .cauthor:hover{opacity:1;text-decoration:underline}
.cardhead{display:flex;justify-content:space-between;gap:8px;align-items:flex-start}
.cardtitle{font-size:14px;font-weight:700;line-height:1.35;color:var(--fg)}
.cardmeta{font-size:11px;color:var(--muted);white-space:nowrap}
.cardchips{display:flex;flex-wrap:wrap;gap:4px;margin:9px 0 7px;min-height:21px}
.cardfoot{display:flex;justify-content:space-between;gap:8px;border-top:1px solid var(--line);padding-top:8px;font-size:11px;color:var(--muted)}
.cardfoot b{color:var(--kern);font-weight:600}
.tw{overflow:auto;border:1px solid var(--line);border-radius:var(--radius);max-height:76vh;background:var(--panel-solid);box-shadow:var(--shadow)}
table{border-collapse:collapse;width:100%;font-size:13px}
th,td{padding:9px 11px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
th{position:sticky;top:0;background:var(--panel2);color:var(--dim);font-weight:600;white-space:nowrap;z-index:2}
tr:hover td{background:rgba(91,208,255,.055)}
tr.bhead td{background:rgba(196,166,255,.09);color:var(--brand);font-weight:700;font-size:12.5px;letter-spacing:.4px;position:sticky;top:38px;z-index:1}
td.dev,td.tools-cell{max-width:300px;min-width:150px}
td.kern{max-width:260px;font-family:ui-monospace,Consolas,monospace;font-size:12px;color:var(--kern);overflow-wrap:anywhere}
td.link{max-width:320px;overflow-wrap:anywhere}
td.note{max-width:300px;color:var(--dim);font-size:12.5px}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
.hit{cursor:pointer;border:0;background:none;color:var(--accent);padding:0;font:inherit;text-align:left}
.hit:hover{text-decoration:underline}
.tag{display:inline-block;padding:1px 6px;border-radius:5px;font-size:11px;margin:1px 3px 1px 0;white-space:nowrap;background:rgba(130,165,215,.1);color:var(--dim)}
.t-cve{background:rgba(255,158,122,.14);color:var(--cve)}
.t-kf{background:rgba(119,224,168,.12);color:var(--kern)}
.t-kind{background:rgba(130,165,215,.12);color:var(--dim)}
.t-tool{background:rgba(91,208,255,.12);color:var(--accent)}
.t-tool:hover{background:rgba(91,208,255,.25)}
.t-brand{background:rgba(196,166,255,.14);color:var(--brand)}
.t-nodirect{background:rgba(255,158,122,.18);color:var(--warn);border:1px solid rgba(255,158,122,.35)}
mark{background:rgba(91,208,255,.28);color:inherit;border-radius:2px}
.empty{padding:44px;text-align:center;color:var(--dim);background:var(--panel-solid);border:1px dashed var(--line2);border-radius:var(--radius)}
kbd{background:var(--panel2);border:1px solid var(--line);border-radius:4px;padding:1px 5px;color:var(--dim);font-size:11px}
.mask{display:none;position:fixed;inset:0;background:rgba(2,7,16,.62);z-index:8}
.drawer{position:fixed;top:0;right:0;bottom:0;width:min(740px,95vw);background:var(--panel-solid);border-left:1px solid var(--line);z-index:9;transform:translateX(102%);transition:transform .2s ease;overflow:auto;box-shadow:-16px 0 42px rgba(0,0,0,.35)}
.drawer.open{transform:none}
.dhead{position:sticky;top:0;background:var(--panel2);border-bottom:1px solid var(--line);padding:16px 20px;z-index:2}
.dhead h2{margin:0;font-size:18px}
.dhead .close{position:absolute;right:14px;top:12px;font-size:20px;padding:2px 9px}
.dbody{padding:16px 20px 50px}
.dsec{margin:0 0 20px}
.dsec h3{font-size:13px;color:var(--dim);margin:0 0 8px;border-bottom:1px solid var(--line);padding-bottom:5px}
.dsec table{font-size:12.5px}
.dsec th{position:static;top:auto}
.dsec td{padding:7px 8px}
.krow{font-family:ui-monospace,Consolas,monospace;font-size:12px;color:var(--kern);overflow-wrap:anywhere}
.devchip{display:inline-block;margin:2px 4px 2px 0;padding:3px 8px;border:1px solid var(--line);border-radius:7px;background:var(--panel2);cursor:pointer;font-size:12.5px}
.devchip:hover{border-color:var(--accent);color:var(--accent)}
.hero{display:flex;gap:14px;align-items:center;margin-bottom:16px;padding:12px;border:1px solid var(--line);border-radius:12px;background:var(--panel2)}
.hero-pic{width:150px;min-height:150px;flex:none;display:grid;place-items:center;border-radius:10px;background:linear-gradient(135deg,rgba(91,208,255,.14),rgba(155,140,255,.14));overflow:hidden}
.hero-pic img{max-width:100%;max-height:200px;object-fit:contain}
.hero-pic .ph{font-size:26px;font-weight:800;color:var(--muted)}
.hero-info{min-width:0}
.hero-info p{margin:4px 0;color:var(--dim);font-size:12.5px}
.hero-info .cap{font-size:11px;color:var(--muted)}
@media(max-width:640px){.wrap{padding:16px 12px 50px}h1{font-size:19px}.logo{width:44px;height:44px}.logo svg{width:28px;height:28px}#q{min-width:100%;flex-basis:100%}select{max-width:100%;flex:1 1 140px}.cards{grid-template-columns:1fr}.hero{flex-direction:column;align-items:flex-start}.hero-pic{width:100%}}
/* 内嵌 K 线行情面板（跟随主题） */
.kpanel{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);box-shadow:var(--shadow);margin:0 0 16px;backdrop-filter:blur(12px);overflow:hidden}
.khead{display:flex;align-items:center;gap:10px;padding:12px 15px;border-bottom:1px solid var(--line);cursor:pointer;flex-wrap:wrap}
.khead .kick{font-size:10px;letter-spacing:2px;color:var(--accent);font-weight:700}
.khead .kt{font-size:15px;font-weight:700}
.khead .kcode{font-size:11px;color:var(--muted);font-family:ui-monospace,Consolas,monospace}
.khead .ktoggle{margin-left:auto;font-size:11px;color:var(--dim);border:1px solid var(--line);border-radius:8px;padding:5px 11px;background:var(--panel2);cursor:pointer}
.khead .ktoggle:hover{color:var(--fg);border-color:var(--accent)}
.kperiod{display:flex;gap:4px;margin-bottom:9px}
.kperiod button{flex:1;font-size:11px;font-weight:600;color:var(--dim);border:1px solid var(--line);border-radius:7px;padding:5px 0;background:var(--panel2);cursor:pointer;transition:all .15s}
.kperiod button:hover{color:var(--fg);border-color:var(--accent)}
.kperiod button.on{color:#fff;background:var(--cve);border-color:var(--cve);font-weight:700}
.kbody{padding:12px 15px 14px}
.kpanel.collapsed .kbody{display:none}
.kinfo{display:flex;gap:14px;flex-wrap:wrap;align-items:center;background:var(--panel2);border:1px solid var(--line);border-radius:9px;padding:8px 12px;font-size:12px;color:var(--dim);margin-bottom:9px}
.kinfo b{font-weight:700}
.kup{color:var(--cve)} .kdn{color:var(--kern)} .kmu{color:var(--muted)}
.kwrap{position:relative;background:var(--panel2);border:1px solid var(--line);border-radius:9px;overflow:hidden;cursor:crosshair}
#ksvg{display:block;width:100%;height:430px;user-select:none}
.khint{font-size:10.5px;color:var(--muted);margin-top:7px;text-align:center}
#ktip{position:fixed;pointer-events:none;background:var(--panel-solid);border:1px solid var(--cve);border-radius:8px;padding:9px 11px;font-size:11px;max-width:320px;max-height:260px;overflow-y:auto;display:none;z-index:100;box-shadow:var(--shadow);color:var(--fg);font-family:"Segoe UI",monospace}
#ktip .d{font-weight:700;color:var(--cve);margin-bottom:5px;font-size:12px}
#ktip ul{margin:0;padding-left:15px}
#ktip li{margin-bottom:3px;color:var(--dim)}
#ktip .t{color:var(--muted);font-size:10px}
</style></head><body>
<div class="wrap">
<div class="topbar">
  <div class="logo" aria-hidden="true"><svg viewBox="0 0 48 48" fill="none"><rect x="9" y="7" width="30" height="34" rx="6" fill="#08111f" fill-opacity=".82" stroke="white" stroke-opacity=".9" stroke-width="2"/><path d="M17 15h14M17 21h14M17 27h9" stroke="#5bd0ff" stroke-width="2.3" stroke-linecap="round"/><circle cx="30" cy="31" r="5.2" stroke="#fff" stroke-width="2"/><path d="M30 28.2v5.6M27.4 31h5.2" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></svg></div>
  <div class="brandtxt"><div class="eyebrow">Temp Root Index</div><h1>临时 root 机型 · 内核 · 工具速查表</h1><div class="sub">点机型看漏洞 / 内核 / 工具，点工具看全部机型；支持厂家、内核、CVE、来源联动筛选。按 <kbd>/</kbd> 聚焦搜索。</div></div>
</div>
<div class="kpanel" id="kpanel">
<div class="khead" id="khead">
  <span class="kick">行情 · 编年史</span>
  <span class="kt">可 Root 机型累积 K 线</span>
  <span class="kcode" id="kcode">—</span>
  <span class="kperiod" id="kperiod">
    <button type="button" data-p="day" class="on">日</button>
    <button type="button" data-p="week">周</button>
    <button type="button" data-p="month">月</button>
  </span>
  <span class="kver" id="kver"></span>
  <button class="ktoggle" id="ktoggle" type="button">收起 ▾</button>
</div>
<div class="kbody">
  <div class="kinfo" id="kinfo"></div>
  <div class="kwrap" id="kwrap"><svg id="ksvg" viewBox="0 0 1160 470" preserveAspectRatio="xMidYMid meet"></svg></div>
  <div class="khint" id="krange"></div>
  <div class="khint">拖动平移 · 滚轮缩放 · 悬停看当天新增机型 · 量=当天新增台数 · 累积=机型总数</div>
</div>
</div>
<div id="ktip"></div>
<div class="stats">
  <div class="stat" title="仅统计具体机型，不含泛称/范围标签"><b id="sDev">—</b>机型</div><div class="stat" title="vivo全系/欧加系/内核系等范围标签，不计入机型数"><b id="sRange">—</b>范围标签</div><div class="stat"><b id="sTool">—</b>工具</div><div class="stat"><b id="sRec">—</b>条记录</div><div class="stat"><b id="sCve">—</b>个 CVE</div><div class="stat"><b id="sLink">—</b>条带链接</div><div class="stat stat-hit" id="statHit" style="display:none">👁 <b id="sHits">—</b>次访问</div>
</div>
<div class="notice">📌 <b>来源说明</b>：本表整理自酷安公开动态。标注「<b>原帖无公开直链</b>」的工具，原作者只在 <b>QQ 群 / 评论区 / 私信</b> 分发，本站链接为社区备份包，<b>并非作者官方发布</b>。下载请自行核验安全性与版本匹配，风险自负；版权归各原作者所有，若有不妥还请原作者莫怪、联系删除。机型图片来自 Wikimedia Commons / Openverse 等开放图源，以及中关村在线（ZOL）产品资料页；「图源 ZOL」的图片版权归厂商/中关村在线所有，仅作机型识别参考，如涉侵权请联系删除。其余图片版权归各摄影者，图源见卡片角标与详情；未找到合适真机图的机型显示占位图。原帖均在酷安话题 <b>#临时root免解BL锁#</b> 下可搜到。</div>
<div class="about">
<div class="about-col"><h3>🎯 为什么做这个站</h3><p>临时 root 的玩法散落在酷安话题的几百条帖子里：机型、内核版本、漏洞编号、工具、下载链接混在评论区各楼层。想确认「我的机型有没有解」，往往要翻几十层楼、拼凑好几个帖子，还要自己判断内核版本对不对。本站把这些碎片信息汇总成一张可搜索、可筛选的表，并跟随话题持续更新。</p></div>
<div class="about-col"><h3>🧰 能帮你做什么</h3><ul>
<li><b>30 秒定位</b>：搜索你的机型或内核版本号，直接看有没有可用的漏洞和工具</li>
<li><b>一键筛选</b>：按厂家 / 机型 / 内核 / CVE / 来源过滤，点工具反查全部支持机型，点机型看可用方案</li>
<li><b>直达下载</b>：每条记录附下载链接；无公开直链的工具已标注获取渠道（QQ 群 / 评论区）</li>
<li><b>真机识别</b>：30 款热门机型带真机图，避免型号混淆（K70 和 K70 至尊版可不是一回事）</li>
<li><b>持续更新</b>：数据来自酷安话题公开动态，新工具新机型定期跟进</li>
</ul></div>
</div>
<div class="toolbar"><div class="controls">
<button type="button" class="vbtn on" data-v="device">机型卡片</button>
<button type="button" class="vbtn" data-v="tool">按工具</button>
<button type="button" class="vbtn" data-v="row">按记录</button>
<button type="button" class="icon" id="compact" title="机型视图切换紧凑表格">▤ 表格</button>
<button type="button" class="icon" id="theme" title="切换深浅色">◐ 主题</button>
<input id="q" placeholder="例：一加 13 6.1.157 98260   /   手雷 6.12.69   /   Find X8 Ultra">
<select id="fbrand"><option value="">全部厂家</option></select>
<select id="fdev"><option value="">全部机型</option></select>
<select id="ftool"><option value="">全部工具</option></select>
<select id="fkind"><option value="">全部类型</option></select>
<select id="fkf"><option value="">全部内核</option></select>
<select id="fcve"><option value="">全部漏洞</option></select>
<select id="fsrc"><option value="">全部来源</option></select>
<label class="chk"><input type="checkbox" id="flink"> 只看有下载链接</label>
<button id="reset" type="button">清空</button>
</div></div>
<div class="count" id="count"></div>
<div id="cards" class="cards"></div>
<div class="tw" id="tableWrap"><table><thead id="thead"></thead><tbody id="tb"></tbody></table></div>
<div class="empty" id="empty" style="display:none">没有匹配的记录，换个关键词试试。</div>
<div class="footer">
<span>本站是酷安话题 <a href="https://www.coolapk.com" target="_blank" rel="noopener">#临时root免解BL锁#</a> 的社区整理项目</span>
<span>发现链接有误？私信酷安 <a href="https://www.coolapk.com/u/1210295" target="_blank" rel="noopener">@锤兄</a>，会及时更正</span>
<span>数据随话题动态更新 · 欢迎评论区补充</span>
<span>☁️ 云盘下载：<a href="https://www.guangyapan.com/s/1974187503949664287_awwI2NyhnxiEXkqp" target="_blank" rel="noopener">官方 Release 安装包</a>（提取码 sovl）· <a href="https://www.guangyapan.com/s/1974181622893740118_awwI2NyhnxiEXkqp" target="_blank" rel="noopener">开源链接清单</a>（提取码 b9fb）</span>
<span>👤 平台主页 · 关注 <b>「临时root编年史」</b>：<a href="https://space.bilibili.com/384087082" target="_blank" rel="noopener">B 站 space.bilibili.com/384087082</a> · <a href="https://www.coolapk.com/u/1210295" target="_blank" rel="noopener">酷安 coolapk.com/u/1210295</a> · <a href="https://v.douyin.com/RM_BtBg3Qps/" target="_blank" rel="noopener">抖音（作品页）</a>（B站/抖音/快手/微博/酷安 同名「临时root编年史」，头像为编年史书）</span>
<span id="hits">👁 访问 <b>…</b> 次</span>
</div>
</div>
<div class="mask" id="mask"></div>
<aside class="drawer" id="drawer"><div class="dhead"><h2 id="dtitle"></h2><button class="close" id="dclose" type="button">×</button></div><div class="dbody" id="dbody"></div></aside>
<script>
var DATA=__DATA__;
var PHOTOS=__PHOTOS__;
var PHOTO_RULES=__PHOTO_RULES__;
var $=function(s){return document.querySelector(s)};
var q=$('#q'),fbrand=$('#fbrand'),fdev=$('#fdev'),ftool=$('#ftool'),fkind=$('#fkind'),fkf=$('#fkf'),fcve=$('#fcve'),fsrc=$('#fsrc'),flink=$('#flink'),tb=$('#tb');
var view='device',compact=false;
/* 下载链接密码表：从各记录 note 里解析「提取码/密码 XX」，按 URL 建映射，
   让下载链接在任意视图都直接显示对应密码（只对网盘类直链标注，避免误标备份包） */
var PWD={};
(function(){
  var reP=/(?:提取码|密码|passwd|pwd)[:：\s]*([A-Za-z0-9]{2,8})/gi;
  var isDrive=function(u){return /lanzou|lanxun|quark|pan\.baidu|baidu|pan\.xunlei|xunlei|uc\.cn|115|aliyuncs|aliyun|pan\.360|yun1k|189\.cn|wps\.cn|netdisk/i.test(u)};
  DATA.forEach(function(r){
    var note=String(r.note||'');
    if(!reP.test(note))return;
    var codes=[];reP.lastIndex=0;var m;
    while((m=reP.exec(note))){if(m[1]&&codes.indexOf(m[1])<0)codes.push(m[1])}
    if(!codes.length)return;
    (r.urls||[]).forEach(function(u){
      if(isDrive(u)&&!(u in PWD))PWD[u]=codes.join(' / ');
    });
  });
})();

function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function mark(s,terms){var out=esc(s);terms.forEach(function(t){if(!t)return;var re=new RegExp('('+t.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','ig');out=out.replace(re,'<mark>$1</mark>')});return out}
var BRAND_ALIAS={'红米':'redmi','小米':'xiaomi','一加':'oneplus','真我':'realme','摩托罗拉':'moto','三星':'samsung','苹果':'apple','华为':'huawei','荣耀':'honor','欧珀':'oppo','努比亚':'nubia','红魔':'nubia','拯救者':'legion'};
function norm(s){s=String(s||'').toLowerCase().replace(/[\s·・]/g,'');for(var k in BRAND_ALIAS){if(s.indexOf(k)>=0)s=s.replace(new RegExp(k,'g'),BRAND_ALIAS[k])}return s}
function uniq(a){return a.filter(function(x,i){return x&&a.indexOf(x)===i})}
function arr(v){return v instanceof Array?v:(v?[v]:[])}
function photoOf(g){
  var k=norm(g&&g.name);
  for(var i=0;i<PHOTO_RULES.length;i++){
    try{if(new RegExp(PHOTO_RULES[i][0],'i').test(k))return PHOTOS[PHOTO_RULES[i][1]]||null}catch(e){}
  }
  return null;
}
function phText(g){
  var m=String(g&&g.name||'').match(/[A-Za-z0-9]{2,}/g);
  return (m?m.slice(0,2).join(' '):String(g&&g.name||'').slice(0,4)).toUpperCase();
}
function thumbHTML(g){
  var p=photoOf(g);
  if(!p)return '<div class="thumb"><div class="ph">'+esc(phText(g))+'</div></div>';
  return '<div class="thumb"><img src="'+esc(p.file)+'" alt="'+esc(g.name)+'" loading="lazy" decoding="async" fetchpriority="low" onerror="this.style.display=\'none\'"><div class="ph">'+esc(phText(g))+'</div><span class="photocap">图源 '+esc(p.source||'Commons')+'</span></div>';
}
function heroHTML(g){
  var p=photoOf(g);
  var pic=p?'<div class="hero-pic"><img src="'+esc(p.file)+'" alt="'+esc(g.name)+'" onerror="this.style.display=\'none\'"><div class="ph">'+esc(phText(g))+'</div></div>':'<div class="hero-pic"><div class="ph">'+esc(phText(g))+'</div></div>';
  var cap=p?'<p class="cap">图片：<a href="'+esc(p.page||'')+'" target="_blank" rel="noopener">'+esc(p.source||'Commons')+'</a> · '+esc(p.license||'')+' · '+esc(p.author||'')+'</p><p class="cap" style="color:var(--dim)">'+esc(p.title||'')+'</p>':'<p class="cap">暂无可用的开源机型图，显示占位图。</p>';
  return '<div class="hero">'+pic+'<div class="hero-info"><h3 style="margin:0 0 5px;font-size:16px">'+esc(g.name)+'</h3><p>'+tag(g.brand,'t-brand')+' <span style="color:var(--dim)">'+g.idx.length+' 条记录 · '+g.tools.length+' 个工具 · '+g.kernels.length+' 个内核</span></p>'+cap+'</div></div>';
}

function splitDevices(s){
  var raw=String(s||''),parts=[],buf='',depth=0;
  for(var i=0;i<raw.length;i++){
    var c=raw.charAt(i);
    if(c==='（'||c==='(')depth++;
    if(c==='）'||c===')')depth=Math.max(0,depth-1);
    if(depth===0&&(c==='/'||c==='｜'||c==='|'||c==='、'||c==='，'||c===',')){parts.push(buf);buf=''}
    else buf+=c;
  }
  parts.push(buf);
  var out=[];
  parts.forEach(function(x){
    var p=x.trim().replace(/[（(][^）)]*[）)]/g,'').replace(/^[\s·・]+|[\s·・]+$/g,'').trim();
    if(!p||p.length>45)return;
    if(/^(仅|支持|含)\s/.test(p))p=p.replace(/^(仅|支持|含)\s*/,'');
    if(/^(Android|HyperOS|OriginOS|ColorOS|MagicOS|OS\s?\d|系统|内核|版本|尾号|按|含|多机型|部分|全系|上述|该|此|其|见|原帖|清单|资源|理论上|主内核|[0-9]+\s*系|6\.\d+\s*[；;])/i.test(p))return;
    if(/^[A-Za-z]?[0-9]+([.\d]*)$/.test(p))return;
    if(/\d+\.\d+\.\d+/.test(p)&&!/[A-Za-z\u4e00-\u9fa5]{3,}/.test(p))return;
    if(p==='—'||p==='-'||p.length<3)return;
    out.push(p);
  });
  if(!out.length)return [];
  var m=out[0].match(/^([A-Za-z]+|[\u4e00-\u9fa5]{1,4})\s/),pre=m?m[1]:'';
  var OWN_BRAND=/^(?:OPPO|vivo|iQOO|一加|红米|Redmi|小米|Xiaomi|真我|realme|三星|Galaxy|荣耀|联想|华硕|摩托罗拉|Pixel|魅族|Infinix|GT\s?\d|Neo\s?\d|Ace\s?\d|Reno\d|K\d{2,3}|Find\s|PK\w{4}|PL\w{4}|PD\d{4})/;
  return out.map(function(x,i){
    if(i===0||!pre||x.indexOf(pre)===0)return x;
    if(OWN_BRAND.test(x)||x.indexOf(' ')>=0)return x;  // 自带品牌/型号特征，不继承前缀
    return pre+' '+x;
  });
}
var TOOL_ALIAS=[
  [/PD2338/,'DirtyFrag for PD2338'],
  [/iQOO Neo8/,'iQOO Neo8 DirtyFrag'],
  [/手雷|DFRoot|DirtyFrag/,'手雷 / DFRoot'],
  [/^RootMyVivo/,'RootMyVivo'],
  [/GhostLock|LSPrivilege/,'GhostLock'],
  [/TimerRoot Next/,'TimerRoot Next'],
  [/^TimerRoot$/,'TimerRoot'],
  [/GhostKey/,'GhostKey'],
  [/绿手雷/,'绿手雷提权'],
  [/轮椅/,'轮椅一键聚合工具'],
  [/彗星/,'彗星工作室提权工具'],
  [/根之使魔/,'根之使魔'],
  [/月虹提权助手/,'月虹提权助手'],
  [/荣耀临时/,'荣耀临时 ROOT'],
  [/Help Root/,'Help Root v1.6.33'],
  [/白鹿/,'白鹿提权助手']
];
var JUNK_TOOL=/^(三|固件|密钥库|全量 OTA|机型 × 内核精确匹配清单|98260 profile|98260 完整重推导流程|175 新提权软件|18 移植|临时 KSU LKM 补丁|临时root 全量包 资源总览|28 日新增可临时root机型|28 最新密钥|荣耀 X70 10)$/;
function canonTool(t){
  if(JUNK_TOOL.test(t))return '';
  for(var i=0;i<TOOL_ALIAS.length;i++){if(TOOL_ALIAS[i][0].test(t))return TOOL_ALIAS[i][1]}
  return t;
}
function splitTools(s){
  var raw=String(s||''),parts=[],buf='',depth=0;
  for(var i=0;i<raw.length;i++){
    var c=raw.charAt(i);
    if(c==='（'||c==='(')depth++;
    if(c==='）'||c===')')depth=Math.max(0,depth-1);
    if(depth===0&&(c==='/'||c==='｜'||c==='|'||c==='、'||c==='，'||c===',')){
      parts.push(buf);buf='';
    }else buf+=c;
  }
  parts.push(buf);
  return parts.map(function(x){
    var t=x.replace(/^\s*\d+\.\s*/,'').replace(/★.*$/,'').trim();
    t=t.replace(/[（(]\s*$/,'').trim();
    t=t.replace(/（[^）]*）/g,'').replace(/\([^)]*\)/g,'').trim();
    t=t.replace(/^[\s·・]+|[\s·・]+$/g,'');
    return canonTool(t);
  }).filter(Boolean);
}
var BRANDS=[
  ['iQOO','iQOO'],['红米|Redmi|POCO|K(?!15)\\d{2,3}|K\\s?Pad|Note\\d+\\s*Pro','红米 / Redmi'],['小米|Xiaomi','小米'],
  ['一加|OnePlus|Ace\\s*\\d','一加'],
  ['Find\\s*[XNX]\\d|Reno\\d|OPPO|欧珀','OPPO'],
  ['realme|真我|Neo\\s*\\d|GT\\s*\\d','真我 / realme'],
  ['vivo|V\\d{4}|X\\d{2,3}[A-Za-z]?(?:\\s|$)','vivo'],
  ['三星|Samsung|Galaxy','三星'],['荣耀|Honor','荣耀'],['华为|HUAWEI','华为'],
  ['Pixel|Google','Pixel'],['摩托罗拉|Motorola|Moto\\s|Razr','摩托罗拉'],
  ['联想|拯救者|Legion','联想'],['华硕|ROG|Zenfone','华硕'],['魅族','魅族'],['中兴|努比亚|nubia|红魔','中兴 / 努比亚'],
  ['Infinix','Infinix'],['nothing\\s*phone','Nothing'],['苹果|iPhone|iPad','苹果'],
  ['手表|Watch','智能手表'],['平板|Pad','平板（未标品牌）']
];
function brandOf(d){
  /* 先匹配显式brand前缀（OPPO K12s 归 OPPO，Find GT7 归 OPPO），再匹配型号特征 */
  var EXPLICIT=[
    [/OPPO|欧珀|Find\s|Reno\d/i,'OPPO'],[/一加|OnePlus/i,'一加'],[/红米|Redmi/i,'红米 / Redmi'],
    [/iQOO/i,'iQOO'],[/vivo/i,'vivo'],[/小米|Xiaomi/i,'小米'],[/真我|realme/i,'真我 / realme'],
    [/三星|Samsung|Galaxy/i,'三星'],[/荣耀|Honor/i,'荣耀'],[/联想|拯救者|Legion/i,'联想'],
    [/华硕|ROG|Zenfone/i,'华硕'],[/摩托罗拉|Motorola|Moto\s|Razr/i,'摩托罗拉'],
    [/Pixel|Google/i,'Pixel'],[/魅族/i,'魅族'],[/中兴|努比亚|nubia|红魔/i,'中兴 / 努比亚'],
    [/^(PD\d{4}|PK[A-Z]\d{3}|PL[A-Z]\d{3}|OPlus$|欧加系)/i,'vivo / iQOO 代号'],
    [/^X200PM$/i,'vivo'],[/^Z\s?Fold/i,'三星'],[/^K15/i,'OPPO']
  ];
  for(var i=0;i<EXPLICIT.length;i++){if(EXPLICIT[i][0].test(d))return EXPLICIT[i][1]}
  for(var i=0;i<BRANDS.length;i++){if(new RegExp(BRANDS[i][0],'i').test(d))return BRANDS[i][1]}
  return '其他 / 未标品牌';
}
/* 由记录上下文补全无前缀机型：Find X9 / X9 Pro → X9 Pro 归 OPPO；红米 K90 / K90 Pro Max 同理 */
var CTX_RE=[
  [/^Find\s*[XNX]\d/i,'OPPO'],[/^OPPO\s/,'OPPO'],[/^Reno\d/i,'OPPO'],
  [/^红米\s|^Redmi\s/i,'红米 / Redmi'],[/^一加\s|^OnePlus\s/i,'一加'],
  [/^iQOO\s/i,'iQOO'],[/^vivo\s/i,'vivo'],[/^真我\s|^realme\s/i,'真我 / realme'],
  [/^Galaxy\s|^三星\s/i,'三星'],[/^小米\s|^Xiaomi\s/i,'小米']
];
function deviceBrand(d,i){
  var b=brandOf(d);if(b!=='其他 / 未标品牌')return b;
  var r=DATA[i]||{},raw=String(r.device||''),parts=raw.split(/\s*\/\s*/);
  for(var j=parts.length-1;j>=0;j--){
    var p=parts[j].replace(/[（(][^）)]*[）)]/g,'').trim();
    if(norm(p)===norm(d))continue;
    for(var k=0;k<CTX_RE.length;k++){if(CTX_RE[k][0].test(p))return CTX_RE[k][1]}
  }
  return b;
}
function brandRank(b){for(var i=0;i<BRANDS.length;i++){if(BRANDS[i][1]===b)return i}return BRANDS.length}

/* 机型索引 */
var DEV={};
DATA.forEach(function(r,i){
  splitDevices(r.device).forEach(function(d){
    var k=norm(d)||'(未标机型)';
    if(!DEV[k])DEV[k]={key:k,name:d,brand:deviceBrand(d,i),idx:[],kernels:[],kf:[],cves:[],tools:[],urls:[],sources:[],notes:[],kinds:[],models:[],systems:[],authorMap:{}};
    var g=DEV[k];g.idx.push(i);
    String(r.kernel||'').split(/\s*\/\s*/).forEach(function(x){x=x.trim();if(x&&g.kernels.indexOf(x)<0)g.kernels.push(x)});
    arr(r.kf).forEach(function(x){if(g.kf.indexOf(x)<0)g.kf.push(x)});
    arr(r.cve).forEach(function(x){if(g.cves.indexOf(x)<0)g.cves.push(x)});
    splitTools(r.tool).forEach(function(x){if(g.tools.indexOf(x)<0)g.tools.push(x)});
    arr(r.urls).forEach(function(x){if(g.urls.indexOf(x)<0)g.urls.push(x)});
    [['sources',r.source],['notes',r.note],['kinds',r.kind],['models',r.model],['systems',r.system]].forEach(function(p){
      if(p[1]&&g[p[0]].indexOf(String(p[1]))<0)g[p[0]].push(String(p[1]));
    });
    if(r.authorUrl){var an=r.author||r.source;g.authorMap[an]=r.authorUrl;if(g.sources.indexOf(an)<0)g.sources.push(an)};
  });
});
/* 工具索引 */
var TOOL={};
DATA.forEach(function(r,i){
  var devs=[];splitDevices(r.device).forEach(function(d){if(devs.indexOf(d)<0)devs.push(d)});
  var toolNames=splitTools(r.tool);
  if(!toolNames.length)toolNames=['未标注工具（见记录）'];
  toolNames.forEach(function(t){
    var k=norm(t);
    if(!TOOL[k])TOOL[k]={key:k,name:t,idx:[],devices:[],kernels:[],cves:[],urls:[],sources:[],kinds:[]};
    var g=TOOL[k];if(g.idx.indexOf(i)<0)g.idx.push(i);
    devs.forEach(function(d){if(g.devices.indexOf(d)<0)g.devices.push(d)});
    String(r.kernel||'').split(/\s*\/\s*/).forEach(function(x){x=x.trim();if(x&&g.kernels.indexOf(x)<0)g.kernels.push(x)});
    arr(r.cve).forEach(function(x){if(g.cves.indexOf(x)<0)g.cves.push(x)});
    arr(r.urls).forEach(function(x){if(g.urls.indexOf(x)<0)g.urls.push(x)});
    [['sources',r.source],['kinds',r.kind]].forEach(function(p){if(p[1]&&g[p[0]].indexOf(String(p[1]))<0)g[p[0]].push(String(p[1]))});
  });
});
var DEVS=Object.keys(DEV).map(function(k){return DEV[k]}).sort(function(a,b){return brandRank(a.brand)-brandRank(b.brand)||a.name.localeCompare(b.name,'zh')});
/* 泛称/范围标签判定（与K线口径一致：不计入具体机型数，但仍保留在卡片中可查） */
function isRangeDev(n){return /多机型|全系|通用|等$|范围|系$|系列$|内核|系统|版本|官方|理论上|按|欧加系|占位|未列|未测|候选|见包|内置/i.test(n)}
var DEVS_REAL=DEVS.filter(function(g){return !isRangeDev(g.name)});
var DEVS_RANGE=DEVS.filter(function(g){return isRangeDev(g.name)});
var TOOLS=Object.keys(TOOL).map(function(k){return TOOL[k]});
/* 有真实机型时隐藏「多机型」占位设备 */
TOOLS.forEach(function(g){
  var real=g.devices.filter(function(d){return d.indexOf('多机型')<0});
  if(real.length)g.devices=real;
});
/* 按支持机型数量降序排列；非工具条目排末尾 */
function pseudoTool(n){return /^(未标注工具|同上|11月28日新增机型清单|\|)/.test(n)?1:0}
TOOLS.sort(function(a,b){
  return pseudoTool(a.name)-pseudoTool(b.name)||b.devices.length-a.devices.length||a.name.localeCompare(b.name,'zh');
});
$('#sDev').textContent=DEVS_REAL.length;
$('#sRange').textContent=DEVS_RANGE.length;
$('#sTool').textContent=TOOLS.length;
$('#sRec').textContent=DATA.length;
$('#sCve').textContent=uniq(DATA.reduce(function(a,r){return a.concat(arr(r.cve))},[])).length;
$('#sLink').textContent=DATA.filter(function(r){return arr(r.urls).length}).length;

function fill(el,vals){uniq(vals).sort(function(a,b){return String(a).localeCompare(String(b),'zh')}).forEach(function(v){var o=document.createElement('option');o.value=v;o.textContent=v;el.appendChild(o)})}
/* 只从有有效 device 的记录中提取筛选选项，避免选中后无结果 */
var VALID=DATA.filter(function(r){return splitDevices(r.device).length>0});
fill(fbrand,DEVS.map(function(g){return g.brand}));
fill(fdev,DEVS.map(function(g){return g.name}));
fill(ftool,TOOLS.filter(function(g){return g.idx.some(function(i){return splitDevices(DATA[i].device).length>0})}).map(function(g){return g.name}));
fill(fkind,VALID.map(function(r){return r.kind}));
fill(fkf,VALID.reduce(function(a,r){return a.concat(arr(r.kf))},[]));
fill(fcve,VALID.reduce(function(a,r){return a.concat(arr(r.cve))},[]));
fill(fsrc,VALID.map(function(r){return r.source}));

function match(r,terms){
  if(fkind.value&&r.kind!==fkind.value)return false;
  if(fkf.value&&arr(r.kf).indexOf(fkf.value)<0)return false;
  if(fcve.value&&arr(r.cve).indexOf(fcve.value)<0)return false;
  if(fdev.value){
    var ds=splitDevices(r.device).map(norm);
    if(ds.indexOf(norm(fdev.value))<0)return false;
  }
  if(ftool.value){
    if(ftool.value==='未标注工具（见记录）'){
      if(splitTools(r.tool).length>0)return false;
    }else{
      var ts=splitTools(r.tool).map(norm);
      if(ts.indexOf(norm(ftool.value))<0)return false;
    }
  }
  if(fsrc.value&&r.source!==fsrc.value)return false;
  if(flink.checked&&!arr(r.urls).length)return false;
  if(fbrand.value){
    var ds=splitDevices(r.device).map(brandOf);
    if(ds.indexOf(fbrand.value)<0)return false;
  }
  if(!terms.length)return true;
  var hay=norm([r.device,r.model,r.system,r.kernel,r.tool,r.link,r.note,r.source,r.author||'',r.kind,arr(r.cve).join(' '),arr(r.kf).join(' ')].join(' '));
  return terms.every(function(t){return hay.indexOf(t)>=0});
}
function tag(s,cls,terms){return '<span class="tag '+cls+'">'+mark(s,terms||[])+'</span>'}
function noteCell(r,terms){
  var t=String(r.note||''),flag='';
  var m=t.match(/^(⚠️ 原帖无公开直链（[^）]*获取）)/);
  if(m){flag=tag(m[1],'t-nodirect',terms);t=t.slice(m[0].length).replace(/^\s*·\s*/,'')}
  var src;
  if(r.authorUrl){src='<a href="'+esc(r.authorUrl)+'" target="_blank" rel="noopener" title="作者主页">'+mark(r.author||r.source,terms)+'↗</a>'}
  else{src=r.source?mark(r.source,terms):''}
  return flag+(src?src+' · ':'')+mark(t,terms);
}
function sourceCell(g,terms){
  var ss=uniq(g.sources),am=g.authorMap||{};
  var linked=ss.filter(function(s){return !!am[s]});
  var plain=ss.filter(function(s){return !am[s]});
  var pick=linked.concat(plain).slice(0,3);
  return pick.map(function(s){return am[s]?'<a href="'+esc(am[s])+'" target="_blank" rel="noopener" title="作者主页">'+mark(s,terms)+'↗</a>':mark(s,terms)}).join('、')||'';
}
function linkCell(urls,terms){
  if(!urls||!urls.length)return '—';
  return urls.slice(0,4).map(function(u){
    var host=u.replace(/^https?:\/\//,'').split('/')[0];
    var code=PWD[u]||((u.indexOf('wwaod.lanzouu.com/ig2OD4hmifgd')>=0)?'424h':'');
    var pwd=code?'<span style="color:var(--warn)">（码 '+esc(code)+'）</span>':'';
    return '<a href="'+esc(u)+'" target="_blank" rel="noopener">'+mark(host,terms)+'</a>'+pwd;
  }).join('<br>')+(urls.length>4?' <span style="color:var(--dim)">+'+(urls.length-4)+'</span>':'');
}
function kernCell(a,terms,n){
  if(!a.length)return '—';
  var s=a.slice(0,n||10).map(function(k){return '<div>'+mark(k,terms)+'</div>'}).join('');
  if(a.length>(n||10))s+='<div style="color:var(--dim)">+'+(a.length-(n||10))+' 条，点机型看全部</div>';
  return s;
}
function detailLinks(urls){return urls.length?'<ul>'+urls.map(function(u){return '<li><a href="'+esc(u)+'" target="_blank" rel="noopener">'+esc(u)+'</a></li>'}).join('')+'</ul>':'<div style="color:var(--dim)">未收录直链</div>'}

function showDevice(key){
  var g=DEV[key];if(!g)return;
  $('#dtitle').textContent=g.name;
  var rows=g.idx.map(function(i){var r=DATA[i];return '<tr><td class="krow">'+esc(r.kernel||'—')+'</td><td>'+esc(r.tool||'—')+'</td><td>'+arr(r.cve).map(function(c){return tag(c,'t-cve')}).join('')+'</td><td>'+linkCell(r.urls,[])+'</td></tr>'}).join('');
  $('#dbody').innerHTML=
    heroHTML(g)+
    '<div class="dsec"><h3>厂家 / 机型</h3><p>'+tag(g.brand,'t-brand')+' <b>'+esc(g.name)+'</b></p></div>'+
    '<div class="dsec"><h3>支持的漏洞</h3><p>'+(g.cves.map(function(c){return tag(c,'t-cve')}).join('')||'<span style="color:var(--dim)">未标注</span>')+'</p><p style="color:var(--dim);font-size:12px">已收录内核族：'+esc(g.kf.join('、')||'—')+'</p></div>'+
    '<div class="dsec"><h3>支持的工具 / 软件</h3><p>'+(g.tools.map(function(t){return tag(t,'t-tool')}).join('')||'—')+'</p></div>'+
    '<div class="dsec"><h3>机型 × 内核 × 漏洞 × 下载（'+g.idx.length+' 条）</h3><div style="overflow:auto"><table><thead><tr><th>内核（uname -r）</th><th>工具</th><th>漏洞</th><th>下载</th></tr></thead><tbody>'+rows+'</tbody></table></div></div>'+
    '<div class="dsec"><h3>全部下载链接</h3>'+detailLinks(g.urls)+'</div>'+
    '<div class="dsec"><h3>来源 / 备注</h3><p style="color:var(--dim)">'+sourceCell(g,[])+'</p><p style="color:var(--dim);font-size:12px">'+esc(uniq(g.notes).slice(0,6).join('；')||'—')+'</p></div>';
  openDrawer();
}
function showTool(key){
  var g=TOOL[key];if(!g)return;
  $('#dtitle').textContent=g.name;
  var byBrand={};
  g.devices.forEach(function(d){var b=DEV[norm(d)]?DEV[norm(d)].brand:brandOf(d);(byBrand[b]=byBrand[b]||[]).push(d)});
  var chips=Object.keys(byBrand).sort(function(a,b){return brandRank(a)-brandRank(b)}).map(function(b){
    return '<div style="margin-bottom:8px"><b style="color:var(--brand);font-size:12px">'+esc(b)+'</b><br>'+
      byBrand[b].map(function(d){return '<span class="devchip" data-type="dev" data-key="'+esc(norm(d))+'">'+esc(d)+'</span>'}).join('')+'</div>';
  }).join('');
  var rows=g.idx.map(function(i){var r=DATA[i];return '<tr><td>'+esc(r.device||'—')+'</td><td class="krow">'+esc(r.kernel||'—')+'</td><td>'+arr(r.cve).map(function(c){return tag(c,'t-cve')}).join('')+'</td><td>'+linkCell(r.urls,[])+'</td><td style="color:var(--dim)">'+esc(r.source||'')+'</td></tr>'}).join('');
  $('#dbody').innerHTML=
    '<div class="dsec"><h3>工具</h3><p><b>'+esc(g.name)+'</b> · 收录 '+g.devices.length+' 个机型 / '+g.idx.length+' 条记录</p></div>'+
    '<div class="dsec"><h3>支持的机型（按厂家排列，点机型可继续查看）</h3>'+(chips||'<span style="color:var(--dim)">未标注机型</span>')+'</div>'+
    '<div class="dsec"><h3>支持的漏洞</h3><p>'+(g.cves.map(function(c){return tag(c,'t-cve')}).join('')||'<span style="color:var(--dim)">未标注</span>')+'</p></div>'+
    '<div class="dsec"><h3>机型 × 内核 × 下载（'+g.idx.length+' 条）</h3><div style="overflow:auto"><table><thead><tr><th>机型</th><th>内核（uname -r）</th><th>漏洞</th><th>下载</th><th>来源</th></tr></thead><tbody>'+rows+'</tbody></table></div></div>'+
    '<div class="dsec"><h3>全部下载链接</h3>'+detailLinks(g.urls)+'</div>';
  openDrawer();
}
function openDrawer(){$('#drawer').classList.add('open');$('#mask').style.display='block'}
function closeDrawer(){$('#drawer').classList.remove('open');$('#mask').style.display='none'}
$('#dclose').addEventListener('click',closeDrawer);
$('#mask').addEventListener('click',closeDrawer);
document.addEventListener('keydown',function(e){if(e.key==='Escape')closeDrawer();if(e.key==='/'&&document.activeElement!==q){e.preventDefault();q.focus()}});
document.addEventListener('click',function(e){
  var el=e.target.closest('[data-type]');if(!el)return;
  var k=el.getAttribute('data-key');
  if(el.getAttribute('data-type')==='dev')showDevice(k);else showTool(k);
});

var HEAD={
  device:'<tr><th>厂家 / 机型（点机型→看漏洞）</th><th>支持的内核版本</th><th>漏洞</th><th>支持的工具（点工具→看该工具全部机型）</th><th>下载链接</th><th>来源 / 备注</th></tr>',
  tool:'<tr><th>工具（点工具→看全部机型）</th><th>支持的机型（点机型→看漏洞）</th><th>机型数</th><th>内核数</th><th>漏洞</th><th>下载链接</th><th>来源</th></tr>',
  row:'<tr><th>机型 / 设备</th><th>型号</th><th>内核版本</th><th>漏洞</th><th>工具 / 软件</th><th>下载链接</th><th>来源 / 备注</th><th>类型</th></tr>'
};
function cardHTML(g,terms){
  var cves=g.cves.slice(0,3).map(function(c){return tag(c,'t-cve',terms)}).join('')||'<span style="color:var(--muted);font-size:11px">未标漏洞</span>';
  var tools=g.tools.slice(0,3).map(function(t){return '<span class="tag t-tool">'+mark(t,terms)+'</span>'}).join('')||'<span style="color:var(--muted);font-size:11px">见记录</span>';
  var am=g.authorMap||{},aks=Object.keys(am);
  var au=aks.length?'<a class="cauthor" href="'+esc(am[aks[0]])+'" target="_blank" rel="noopener" title="作者主页：'+esc(aks[0])+'">👤 '+esc(aks[0])+'↗</a>':'';
  return '<article class="devcard" data-type="dev" data-key="'+esc(g.key)+'">'+thumbHTML(g)+
    '<div class="cardbody"><div class="cardhead"><div class="cardtitle">'+mark(g.name,terms)+'</div><div class="cardmeta">'+esc(g.brand)+'</div></div>'+
    '<div class="cardchips">'+cves+tools+'</div>'+
    '<div class="cardfoot"><span>内核 <b>'+g.kernels.length+'</b></span><span>工具 <b>'+g.tools.length+'</b></span><span>链接 <b>'+g.urls.length+'</b></span></div>'+au+'</div></article>';
}
function apply(){
  var terms=[norm(q.value)].concat(q.value.trim().toLowerCase().split(/\s+/).map(norm)).filter(Boolean);
  var src,rows;
  if(view==='device'){
    /* 机型视图按机型自身属性过滤品牌/机型，避免多机型记录把同记录的其他机型一起带出来 */
    src=DEVS;rows=DEVS.filter(function(g){
      if(fbrand.value&&g.brand!==fbrand.value)return false;
      if(fdev.value&&norm(g.name)!==norm(fdev.value))return false;
      return g.idx.some(function(i){return match(DATA[i],terms)});
    });
  }else if(view==='tool'){
    src=TOOLS;rows=TOOLS.filter(function(g){return g.idx.some(function(i){return match(DATA[i],terms)})});
  }else{src=DATA;rows=DATA.filter(function(r){return match(r,terms)})}
  var cardMode=(view==='device'&&!compact);
  $('#cards').style.display=cardMode?'grid':'none';
  $('#tableWrap').style.display=cardMode?'none':'block';
  $('#compact').style.display=view==='device'?'inline-block':'none';
  $('#compact').textContent=compact?'▦ 卡片':'▤ 表格';
  $('#thead').innerHTML=HEAD[view];
  var cntLabel=view==='device'?'具体机型':view==='tool'?'工具':'记录';
  var cntExtra=(view==='device'&&DEVS_RANGE.length)?' · 另 '+DEVS_RANGE.length+' 个范围标签（vivo全系/欧加系/内核系等，不计入机型）':'';
  $('#count').innerHTML='显示 <b>'+rows.length+'</b> / '+(view==='device'?DEVS_REAL.length:src.length)+' 个'+cntLabel+' · 共 '+DATA.length+' 条原始记录'+cntExtra;
  $('#empty').style.display=rows.length?'none':'block';
  if(cardMode){
    $('#cards').innerHTML=rows.map(function(g){return cardHTML(g,terms)}).join('');
  }else if(view==='device'){
    var last='',out='';
    rows.forEach(function(g){
      if(g.brand!==last){last=g.brand;out+='<tr class="bhead"><td colspan="6">'+esc(g.brand)+' · '+rows.filter(function(x){return x.brand===g.brand}).length+' 个机型</td></tr>'}
      out+='<tr><td class="dev"><button class="hit" data-type="dev" data-key="'+esc(g.key)+'">'+mark(g.name,terms)+'</button></td>'+
        '<td class="kern">'+kernCell(g.kernels,terms,10)+'</td><td>'+(g.cves.map(function(c){return tag(c,'t-cve',terms)}).join('')||'—')+'</td>'+
        '<td class="tools-cell">'+(g.tools.map(function(t){return '<button class="tag t-tool hit" data-type="tool" data-key="'+esc(norm(t))+'">'+mark(t,terms)+'</button>'}).join('')||'—')+'</td>'+
        '<td class="link">'+linkCell(g.urls,terms)+'</td><td class="note">'+sourceCell(g,terms)+'</td></tr>';
    });
    tb.innerHTML=out;
  }else if(view==='tool'){
    tb.innerHTML=rows.map(function(g){
      var byBrand={};g.devices.forEach(function(d){var b=DEV[norm(d)]?DEV[norm(d)].brand:brandOf(d);(byBrand[b]=byBrand[b]||[]).push(d)});
      var prev='<div style="max-height:150px;overflow:auto">'+Object.keys(byBrand).sort(function(a,b){return brandRank(a)-brandRank(b)}).map(function(b){
        return '<div style="margin-bottom:4px"><b style="color:var(--brand);font-size:11px">'+esc(b)+'（'+byBrand[b].length+'）</b><br>'+
          byBrand[b].map(function(d){return '<span class="devchip" data-type="dev" data-key="'+esc(norm(d))+'">'+esc(d)+'</span>'}).join('')+'</div>';
      }).join('')+'</div>';
      return '<tr><td class="tools-cell"><button class="hit" data-type="tool" data-key="'+esc(g.key)+'">'+mark(g.name,terms)+'</button></td>'+
        '<td class="dev">'+prev+'</td><td><b>'+g.devices.length+'</b></td><td>'+g.kernels.length+'</td><td>'+(g.cves.map(function(c){return tag(c,'t-cve',terms)}).join('')||'—')+'</td>'+
        '<td class="link">'+linkCell(g.urls,terms)+'</td><td class="note">'+sourceCell(g,terms)+'</td></tr>';
    }).join('');
  }else{
    tb.innerHTML=rows.map(function(r){
      return '<tr><td class="dev">'+mark(r.device,terms)+'</td><td>'+mark(r.model,terms)+'</td><td class="kern">'+mark(r.kernel,terms)+'</td>'+
        '<td>'+(arr(r.cve).map(function(c){return tag(c,'t-cve',terms)}).join('')||'—')+'</td><td class="tool">'+mark(r.tool,terms)+'</td>'+
        '<td class="link">'+linkCell(r.urls,terms)+'</td><td class="note">'+noteCell(r,terms)+'</td>'+
        '<td>'+tag(r.kind,'t-kind',terms)+'</td></tr>';
    }).join('');
  }
}
[q,fbrand,fdev,ftool,fkind,fkf,fcve,fsrc,flink].forEach(function(el){el.addEventListener('input',apply);el.addEventListener('change',apply)});
$('#reset').addEventListener('click',function(){q.value='';fbrand.value='';fdev.value='';ftool.value='';fkind.value='';fkf.value='';fcve.value='';fsrc.value='';flink.checked=false;apply()});
document.querySelectorAll('.vbtn').forEach(function(b){b.addEventListener('click',function(){view=b.getAttribute('data-v');document.querySelectorAll('.vbtn').forEach(function(x){x.classList.toggle('on',x===b)});apply()})});
$('#compact').addEventListener('click',function(){compact=!compact;apply()});
try{if(localStorage.getItem('temproot-theme')==='light')document.body.classList.add('light')}catch(e){}
$('#theme').addEventListener('click',function(){document.body.classList.toggle('light');try{localStorage.setItem('temproot-theme',document.body.classList.contains('light')?'light':'dark')}catch(e){}});
apply();

/* 访问计数：Cloudflare Worker + KV，顶部统计条 + 页脚同步显示，失败静默不打扰 */
(function(){
  try{fetch('https://temproot-counter.903241935.workers.dev/hit',{cache:'no-store'})
    .then(function(r){return r.json()})
    .then(function(d){
      if(!(d&&d.count>=0))return;
      var n=d.count;
      var bar=$('#statHit'),sb=$('#sHits');
      if(bar&&sb){bar.style.display='';sb.textContent=n.toLocaleString('en-US')}
      var foot=$('#hits');if(foot)foot.innerHTML='👁 访问 <b>'+n.toLocaleString('en-US')+'</b> 次';
    }).catch(function(){})}catch(e){}
})();

/* ===== 内嵌 K 线行情面板（可 Root 机型累积，编年史收官版）===== */
(function(){
  var KL=__KL__;
  var RAW=KL.candles||[],TOTAL=KL.total||0;
  var svg=document.getElementById('ksvg');if(!svg)return;
  if(!RAW.length){document.getElementById('kcode').textContent='暂无数据';document.getElementById('kinfo').innerHTML='';return;}
  var NS='http://www.w3.org/2000/svg';
  function el(t,a){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);return e;}
  function add(t,a){var e=el(t,a);svg.appendChild(e);return e;}
  /* 分期聚合：累计值 o→末 c、区间新增合计 v、新增机型 l 拼接 */
  function weekKey(s){var d=new Date(s+'T00:00:00Z'),day=d.getUTCDay()||7;d.setUTCDate(d.getUTCDate()+4-day);var t0=new Date(Date.UTC(d.getUTCFullYear(),0,1));return d.getUTCFullYear()+'-W'+(Math.round((d-t0)/(7*86400000))+1);}
  function monthKey(s){return s.slice(0,7);}
  function agg(rows,label,mode){
    var o=rows[0].o,c=rows[rows.length-1].c,v=0,L=[];
    rows.forEach(function(r){v+=r.v;(r.l||[]).forEach(function(x){L.push(x);});});
    var last=rows[rows.length-1];
    return {o:o,c:c,v:v,full:last.full,d:mode==='month'?label:last.d,l:L,pct:0};
  }
  function byKey(keyFn,mode){
    var out=[],cur=null,lc=null;
    RAW.forEach(function(r){var k=keyFn(r.full);
      if(k!==lc){cur={rows:[],k:k};out.push(cur);lc=k;}cur.rows.push(r);});
    return out.map(function(g){return agg(g.rows,g.k,mode);});
  }
  var SERIES={
    day:RAW.slice(),
    week:byKey(weekKey,'week'),
    month:byKey(monthKey,'month')
  };
  var PERIOD='day',C=SERIES.day,N=C.length,i0=0,span=N;
  var closes,MA,vols,VMA,vMax,vSqrt,yTop,STEP;
  var W0=1160,H0=470,m={l:8,r:56,t:54,b:64};
  var PLOTW=W0-m.l-m.r,PLOTH=H0-m.t-m.b,VOLH=PLOTH*0.18,PRICEH=PLOTH-VOLH-10;
  function tickStep(t){while(t*2<yTop)t*=2;while(t/2>=1&&t/2>=yTop/5)t/=2;return t;}
  function slot(){return PLOTW/span}
  function xAt(i){return m.l+((i-i0)+0.5)*slot()}
  function yP(c){return m.t+PRICEH-(PRICEH*(c/yTop))}
  function yV(v){return H0-m.b-(VOLH*(Math.sqrt(v)/vSqrt)*0.9)}
  var MA20COL='#a78bfa';
  var PERIODCFG={
    day:{ma:[5,10,20],vlabel:'当天新增',hint:'当天新增'},
    week:{ma:[3,5,10],vlabel:'当周新增',hint:'当周新增'},
    month:{ma:[2,3],vlabel:'当月新增',hint:'当月新增'}
  };
  var MACOL={2:'#22d3ee',3:'#fbbf24',5:'#eaf1ff',10:'#f472b6',20:'#a78bfa'};
  function recompute(){
    C=SERIES[PERIOD];N=C.length;i0=0;span=N;
    closes=C.map(function(x){return x.c});
    vols=C.map(function(x){return x.v});
    C.forEach(function(x,i){var prev=i>0?C[i-1].c:x.o;x.pct=prev?((x.c-prev)/prev*100):0;});
    var ma=function(n){return closes.map(function(_,i){return i<n-1?null:closes.slice(i-n+1,i+1).reduce(function(a,b){return a+b},0)/n})};
    var MAALL={2:ma(2),3:ma(3),5:ma(5),10:ma(10),20:ma(20),60:ma(60)};
    MA={};PERIODCFG[PERIOD].ma.forEach(function(n){MA[n]=MAALL[n];});
    var vma=function(n){return vols.map(function(_,i){return i<n-1?null:vols.slice(i-n+1,i+1).reduce(function(a,b){return a+b},0)/n})};
    VMA={5:vma(5),10:vma(10)};
    yTop=Math.ceil((TOTAL||Math.max.apply(null,closes))/50)*50;
    STEP=tickStep(50);
    vMax=Math.max.apply(null,vols.concat(1)),vSqrt=Math.sqrt(vMax);
  }
  function draw(){
    svg.innerHTML='';
    var sw=slot();
    for(var tv=0;tv<=yTop+0.5;tv+=STEP){var y=yP(tv);
      add('line',{x1:m.l,x2:W0-m.r,y1:y,y2:y,stroke:'rgba(130,165,215,.14)','stroke-width':1});
      add('text',{x:W0-m.r+6,y:y+4,fill:'#7689a6','font-size':10}).textContent=tv;}
    var lblEvery=Math.max(1,Math.ceil(span/8)),st=Math.max(0,Math.floor(i0)),en=Math.min(N,i0+span+1);
    for(var i=st;i<en;i++){if(i%lblEvery===0){var x=xAt(i);add('line',{x1:x,x2:x,y1:m.t,y2:H0-m.b,stroke:'rgba(130,165,215,.07)','stroke-width':1});}}
    var vy=H0-m.b-VOLH;
    add('line',{x1:m.l,x2:W0-m.r,y1:vy,y2:vy,stroke:'rgba(130,165,215,.28)'});
    add('text',{x:m.l+4,y:vy-4,fill:'#7689a6','font-size':9}).textContent=PERIODCFG[PERIOD].vlabel+' · √刻度';
    var lastC=C[N-1].c,ly=yP(lastC);
    add('line',{x1:m.l,x2:W0-m.r,y1:ly,y2:ly,stroke:'#ff9e7a','stroke-width':1,'stroke-dasharray':'4 3',opacity:0.8});
    add('rect',{x:W0-m.r+2,y:ly-9,width:m.r-4,height:16,fill:'#ff9e7a'});
    add('text',{x:W0-m.r+m.r/2-2,y:ly+3,fill:'#fff','font-size':10,'text-anchor':'middle','font-weight':700}).textContent=lastC;
    var maList=PERIODCFG[PERIOD].ma.slice().sort(function(a,b){return a-b;});
    maList.forEach(function(nn){var arr=MA[nn],col=MACOL[nn]||'#a78bfa',d='',pen=false;
      for(var i=st;i<en;i++){if(arr[i]==null){pen=false;continue;}d+=(pen?' L ':' M ')+xAt(i)+' '+yP(arr[i]);pen=true;}
      if(d)add('path',{d:d,fill:'none',stroke:col,'stroke-width':nn>=20?1.6:1.2,opacity:nn>=20?0.95:0.85});});
    var bw=Math.max(1,Math.min(56,sw*0.62));
    for(var i=st;i<en;i++){var c=C[i],x=xAt(i),up=c.c>=c.o,col=up?'#ff9e7a':'#77e0a8';
      add('line',{x1:x,x2:x,y1:yP(c.o),y2:yP(c.c),stroke:col,'stroke-width':1});
      var vTop=yV(c.v),vBot=H0-m.b;
      add('rect',{x:x-bw/2,y:vTop,width:bw,height:Math.max(0,vBot-vTop),fill:col,opacity:0.7});
      var bt=Math.min(yP(c.o),yP(c.c)),bh=Math.max(1.5,Math.abs(yP(c.c)-yP(c.o)));
      add('rect',{x:x-bw/2,y:bt,width:bw,height:bh,fill:col});
      if(sw>44&&c.v>0){add('text',{x:x,y:bt-5,fill:'#eaf1ff','font-size':8,'text-anchor':'middle','font-weight':700}).textContent='+'+c.v;}}
    for(var i=st;i<en;i++){if(i%lblEvery===0){var tx=xAt(i);
      add('text',{x:tx,y:H0-m.b+16,fill:'#7689a6','font-size':9,'text-anchor':'end',transform:'rotate(-45 '+tx+' '+(H0-m.b+16)+')'}).textContent=C[i].d;}}
    var lx=m.l+8,gly=20,pg=PERIODCFG[PERIOD];
    maList.forEach(function(nn){add('text',{x:lx,y:gly,fill:MACOL[nn]||'#a78bfa','font-size':10,'font-weight':700}).textContent='MA'+nn;lx+=42;});
    add('text',{x:lx+4,y:gly,fill:'#7689a6','font-size':10}).textContent='累积=机型总数 · 量='+pg.hint+' · 虚线=最新';
    drawInfo(N-1);
    var unit=PERIOD==='day'?'天':PERIOD==='week'?'周':'月';
    document.getElementById('krange').textContent='日/周/月可切换 · 拖动平移 · 滚轮缩放 · 悬看新增机型（当前'+PERIODCFG[PERIOD].hint+'，可视 '+C[Math.max(0,Math.floor(i0))].full+' ~ '+C[Math.min(N-1,Math.floor(i0+span))].full+'，'+Math.round(span)+' '+unit+'）';
  }
  function drawInfo(i){
    var c=C[i],up=c.pct>=0,cls=up?'kup':'kdn',sign=up?'+':'';
    document.getElementById('kinfo').innerHTML=
      '<span class="kmu">'+c.full+'</span><span>开 <b class="'+(c.c>=c.o?'kup':'kdn')+'">'+c.o+'</b></span>'+
      '<span>高 <b class="kup">'+Math.max(c.o,c.c)+'</b></span><span>低 <b class="kdn">'+Math.min(c.o,c.c)+'</b></span>'+
      '<span>收 <b class="'+cls+'">'+c.c+'</b></span><span>涨幅 <b class="'+cls+'">'+sign+c.pct.toFixed(1)+'%</b></span>'+
      '<span>新增 <b class="'+cls+'">'+sign+c.v+'台</b></span><span class="kmu">累积 <b>'+c.c+'</b>台</span>';
  }
  recompute();
  document.getElementById('kcode').textContent=TOTAL+'台 · '+(C[0].full||'')+' ~ '+C[N-1].full;
  draw();
  /* 日/周/月 切换 */
  var kperiod=document.getElementById('kperiod');
  function switchPeriod(p){
    if(p===PERIOD)return;PERIOD=p;
    if(kperiod)[].forEach.call(kperiod.querySelectorAll('button'),function(b){b.classList.toggle('on',b.dataset.p===p);});
    recompute();
    document.getElementById('kcode').textContent=TOTAL+'台 · '+(C[0].full||'')+' ~ '+C[N-1].full;
    draw();
  }
  if(kperiod)kperiod.addEventListener('click',function(e){var b=e.target.closest('button');if(b){e.stopPropagation();switchPeriod(b.dataset.p);}});
  var wrap=document.getElementById('kwrap'),drag=null;
  wrap.addEventListener('mousedown',function(e){drag={mx:e.clientX,i0:i0};});
  window.addEventListener('mousemove',function(e){if(!drag)return;var di=-(e.clientX-drag.mx)/slot();i0=Math.max(-span*0.5,Math.min(N-span*0.5,drag.i0+di));draw();});
  window.addEventListener('mouseup',function(){drag=null;});
  wrap.addEventListener('wheel',function(e){e.preventDefault();var rect=wrap.getBoundingClientRect(),px=(e.clientX-rect.left)/rect.width;
    var anchor=i0+span*px,f=e.deltaY>0?1.3:0.77;span=Math.max(5,Math.min(N,span*f));i0=anchor-span*px;draw();},{passive:false});
  var tip=document.getElementById('ktip'),cross=null;
  wrap.addEventListener('mousemove',function(e){
    if(drag){tip.style.display='none';return;}
    var rect=wrap.getBoundingClientRect(),px=(e.clientX-rect.left)/rect.width,i=Math.round(i0+span*px-0.5);
    if(i<0||i>=N){tip.style.display='none';if(cross){cross.remove();cross=null;}drawInfo(N-1);return;}
    drawInfo(i);
    var x=xAt(i);
    if(cross)cross.remove();
    cross=document.createElementNS(NS,'g');
    var cl=el('line',{x1:x,x2:x,y1:m.t,y2:H0-m.b,stroke:'#7689a6','stroke-width':1,'stroke-dasharray':'3 3'});
    cross.appendChild(cl);svg.appendChild(cross);
    var c=C[i];
    if(c.v>0){
      tip.innerHTML='<div class="d">'+c.full+'</div><ul>'+c.l.slice(0,40).map(function(x){return '<li>'+x.n+'<br><span class="t">'+x.a+' · '+x.t+'</span></li>'}).join('')
        +(c.l.length>40?'<li style="color:#7689a6">…+'+(c.l.length-40)+'台</li>':'')+'</ul>';
      tip.style.display='block';tip.style.left=(e.clientX+16)+'px';tip.style.top=(e.clientY+16)+'px';
    }else{tip.style.display='none';}
  });
  wrap.addEventListener('mouseleave',function(){if(cross){cross.remove();cross=null;}tip.style.display='none';drawInfo(N-1);});
  var panel=document.getElementById('kpanel'),tg=document.getElementById('ktoggle');
  function toggle(){var col=panel.classList.toggle('collapsed');tg.textContent=col?'展开 ▸':'收起 ▾';}
  tg.addEventListener('click',function(e){e.stopPropagation();toggle();});
  document.getElementById('khead').addEventListener('click',function(e){if(e.target!==tg)toggle();});
})();
</script></body></html>'''

# 机型图片索引（由 fetch_device_images.py 生成；缺失时页面自动用占位图）
IMG_JSON = D + 'device_images.json'
photos, photo_rules = {}, []
if os.path.exists(IMG_JSON):
    try:
        for slug, meta in json.load(open(IMG_JSON, encoding='utf-8')).items():
            photos[slug] = {
                'file': 'photos/' + meta.get('file', slug + '.jpg'),
                'title': meta.get('title', ''),
                'page': meta.get('page', ''),
                'license': meta.get('license', ''),
                'author': meta.get('author', ''),
                'source': meta.get('source', 'Commons'),
            }
            for pat in meta.get('aliases', []):
                photo_rules.append([pat, slug])
    except Exception as e:
        print('device_images.json load error', e)
photos_json = json.dumps(photos, ensure_ascii=False, separators=(',', ':'))
rules_json = json.dumps(photo_rules, ensure_ascii=False, separators=(',', ':'))
html_out = (tpl.replace('__DATA__', data_json)
              .replace('__PHOTOS__', photos_json)
              .replace('__PHOTO_RULES__', rules_json)
              .replace('__KL__', kline_json))
open(OUT, 'w', encoding='utf-8').write(html_out)
df_rows = sum(1 for r in records if '忍者_神龟' in r['source'] and 'DirtyFrag v1.17' in r['tool'])
print('records', len(records), 'with urls', sum(1 for r in records if r['urls']))
print('DF v1.17 rows', df_rows, 'with urls', sum(1 for r in records if '忍者_神龟' in r['source'] and 'DirtyFrag v1.17' in r['tool'] and r['urls']))
print('DF links', DF_LINKS)
print('size', len(html_out), '->', OUT)
