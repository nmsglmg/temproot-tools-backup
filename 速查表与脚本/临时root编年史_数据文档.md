# 临时 root 编年史 · 数据文档

## 用途

视频制作直接素材。两条主线：**工具首发时间线**（开源走 GitHub 最早提交，酷安专属待核最早发帖）+ **可临时 root 机型数量累积曲线**。

## 一、可临时 root 机型数量累积

| 月份 | 新增机型 | 累积 | 关键事件 |
|---|---|---|---|
| 2026-07 | +20 | **20** | GhostLock 首发 |
| 2026-08 | +11 | **31** | KSuRoot/RootMyS24/RootMyVivo 框架成型 |
| 2026-09 | +89 | **120** | DFRoot/DirtyFrag 爆发 +89 |
| 2026-10 | +60 | **180** | TimerRoot/Aisupass/HOneClick 持续高位 |
| 2026-11 | +74 | **254** | uhidroot/ExtractKit 收官 |

**总计 254 个机型**（约 15% 依赖酷安专属工具占位时间；已按机型名归一化去重，8台被不同工具重复覆盖取最早日期）

## 二、工具首发时间线（开源 · GitHub 可核实）

| 首发 | 工具 | 作者 | 漏洞/说明 | 备注 |
|---|---|---|---|---|
| 2026-07-29 | **GhostLock / GhostKey App** | YuKongA | CVE-2026-98260 系 | 3.3k★，最早开源，生态蓝本 |
| 2026-08-14 | **KSuRoot** | hmascs | KernelSU 临时 root 封装 | 框架级 |
| 2026-08-16 | **RootMyS24** | NanoTurtle1145 | 三星 S24 提权 | 设备专用 |
| 2026-08-25 | **RootMyVivo** | zenyxx-xd | vivo 系提权套件 | 品牌专用 |
| 2026-09-25 | **DFRoot** | diabl0w | CVE-2026-43284 | 通用，9月爆发主因 |
| 2026-09-25 | **DirtyFrag** | mitschud(DFRoot 同源) | CVE-2026-43284 | v1.17 活跃 |
| 2026-10-20 | **OnePlus16-Jailbreak / Shark** | CrackerCat / Yunnijian | 一加16 CVE-98260 | 设备专用 |
| 2026-10-21 | **HOneClick** | superboyyy / Aiden | 一键提权 |  |
| 2026-10-24 | **Aisupass** | dugongzi / 挽风 | AI 辅助提权框架 | 三条漏洞链 |
| 2026-10-29 | **TimerRoot / TimerRoot-Next** | kpgc10kai | 原仓库已迁移 | 活跃 |
| 2026-11-28 | **ExtractKit-53361** | ExtractKit | 荣耀 CVE-2026-53316 |  |
| 2026-11-28 | **BakaSU_DFRoot** | BrotherFPV / BakaSU Wear | 手表 DirtyFrag | 设备专用 |
| 2026-11-29 | **uhidroot** | aapplle | CVE-2026-99491/98499 欧加真全系 | 成功率95% |
| 2026-11-29 | **DashRoot** | Eternal-Dash | Y700 持久 KSU | 两阶段图形化 |

## 三、酷安专属工具（待核最早发帖时间）

| 工具 | 作者 | 机型/说明 |
|---|---|---|
| **绿手雷** | 酷安作者 | vivo / iQOO Pad5 Pro 橘子7 |
| **PowerKit / GloryAndVictory** | 一樽 | 荣耀 X70i / Magic8/7 |
| **4系免解bl (temproot)** | 酷安作者 | 小米10 Ultra CVE-2026-43499 |
| **AAA-临时ROOT** | 酷安作者 | 多内核尾号收录 |
| **山茶yu 提权** | 山茶yu | X200 系列白名单制 |
| **lhasa31** | 酷安作者 | 小米18 Fold / 平板9 Pro Max |
| **rift** | 酷安作者 | 三星 Fold6，配 BakaSU |

## 四、设备专用移植版（脚注，不算主线首发）

| 时间 | 移植版 | 作者 |
|---|---|---|
| 2026-10-23 | quyicheng03-boop/CVE-2026-98260-popsicle-android | quyicheng03-boop |
| 2026-10-29 | TheRhodes/CVE-2026-98260-GhostKey-03152026 | Again1996 |
| 2026-11-05 | Gr1ffend0r/CVE-2026-98260-Xiaomi-17-Pro-Max | Starriv |
| 2026-11-17 | aoxzh/cve-2026-98260-tb710fu | aoxzh |
| 2026-11-21 | CrackerCat/CVE-2026-99491 | woshigenm |
| 2026-11-21 | woshigenm/CVE-2026-99491 | woshigenm |
| 2026-11-21 | Yunnijian/CVE-2026-99491 | Yunnijian |
| 2026-11-24 | ChaYeWuu/XRING-CVE-2026-99491 | ChaYeWuu |
| 2026-11-28 | cwlcwx123/sukisu-rmx3361-lkm | cwlcwx123 |

## 五、数据来源与局限

- **开源工具首发时间**：GitHub 仓库最早提交（git log --reverse），可核实
- **机型首次可root时间**：速查表 374 条记录 → 拆分 device → 同机型取最早工具时间累积，共 254 个
- **局限**：酷安专属 7 个工具无 GitHub，首发时间是占位值（标"待核"），精确版需拉酷安查作者最早发帖；约 15% 机型累积依赖这些占位时间
- 生成：2026-11-30
