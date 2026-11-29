# 酷安临时 root 案例与工具汇总

> 采集方式：
> 1. 首次采集（2026-11-27）：用桌面控制技能操作「酷安电脑版客户端」实读（酷安网页读不到，必须走客户端）。
> 2. 补充采集（2026-11-28 14:02）：用酷安桌面客户端本地 REST 接口（`http://127.0.0.1:51168`，规范见客户端内置接口说明，token 与账号见接口提供方）采集最近一个月（2026-11-08 至今）动态，按 `dateline` 时间筛选，剔除纯求助、聊天卖包、骗子警告类，仅保留成功案例、工具/资源汇总、特定机型支持且带下载链接/源码链接的案例。
> 采集日期：2026-11-27 首次采集，2026-11-28 补充更新，2026-11-29 再次补充（持续更新中）。
> 3. 第三次补充（2026-11-29 13:20）：新增 12 个工具/专用适配，并新增「机型 × 内核精确匹配清单」章节；采纳酷安 @忍者_神龟 发布的 DirtyFrag v1.17 按内核版本机型支持列表；@爱玩机的大峰 的机型清单因有人反馈为骗子，未采纳。
> 说明：酷安帖子无公开直链，定位方式为「搜索关键词 / 话题标签 + 作者名」；能拿到分享链接的会标注。动态未标注的字段如实标注为"未在动态标注"，不臆造；所有下载链接均为动态正文/官方提供的原始链接，使用时注意核对有效性。

---

## 一、酷安宝藏话题入口（聚合页，按此定位）

在酷安搜索「临时root」，顶部会浮出这些话题标签，每个都是案例聚合入口：

| 话题标签 | 案例数 | 备注 |
|---|---|---|
| `#临时root` | 2 条 | 总入口 |
| `#临时root免刷BL锁` | 5 条 | **最活跃**，含 vivo/iQOO 43499 案例 |
| `#天玑骁龙root` | 9 条 | 联发科 + 高通双平台 |
| `#三星国际版ROOT` | 3 条 | 三星专章 |
| 相关搜索建议 | — | `临时root`、`临时root免刷BL锁`、`许茜钰成2的0的root`、`一加root经验分享`、`天玑骁龙root`、`三星国际版ROOT` |

---

## 二、成品工具

### 工具 × 内核版本速查表（31 个工具）

> 内核版本取自动态正文 / 项目 README 的明确标注；「不适用」表示 root 后配套工具而非提权漏洞本身；「不绑定」表示取决于导入的 profile / 诊断包，不写死具体内核。

| # | 工具 | 支持内核版本 | 关键说明 |
|---|---|---|---|
| 1 | RootMyVivo | 6.1（<6.1.145）、6.6（<6.6.140）、6.12.87（实测） | 43499，vivo / iQOO 骁龙 |
| 2 | HOneClick 2.0 | 6.18.21（build 109 / 115 / 117） | 98260 主 + 99491 副（熠寻 2.0 版） |
| 3 | woshigenm 99491 系列 | 5.15.178 / 6.18.21 / 6.12.69 | 无 6.1 内核 |
| 4 | DRRoot / DFRoot（手雷） | Android 12-5.10 → Android 17-6.18（KMI） | 43284 DirtyFrag，arm64 |
| 5 | RootMyVivo 已验证机型 | 6.12.87 / 6.1.112 / 6.6.89 / 6.6.127 | iQOO Neo10 / Neo 11 实测 |
| 6 | 月虹一键隐藏 | 不适用（root 后隐藏，全机型） | 检测绕过 |
| 7 | HyperOS4 官改 ROM | 未标注（4.0.8.0 是 ROM 版本） | K90PM / K100PM |
| 8 | GhostLock / LSPrivilege | 6.1 / 6.6 / 6.12（须精确匹配） | 43499，v1.2（604） |
| 9 | KSuRoot | 6.1 / 6.6 / 6.12（+ 50 档上游） | 43499，122 条载荷 |
| 10 | RootMyS24 | 6.1.162 / 6.1.145 及更早 | 三星 S24，不熔断 KNOX |
| 11 | TimerRoot | 6.1.162 / 6.1.172 | 98260，Pixel 6→10a |
| 12 | Root-My-Pixel | 未标注（43499 门槛参考 6.1<6.1.145 / 6.6<6.6.140） | Pixel |
| 13 | GhostKey | 5.15 / 6.1 / 6.6 / 6.12 / 6.18 | 98260，`uname -r` 精确匹配 |
| 14 | 根之使魔 | 不绑定（取决于诊断包） | 需 Shizuku + 导入包 |
| 15 | Aisupass | 不绑定（取决于导入 profile） | 三链：43499 / 43284 / 98260 |
| 16 | 荣耀临时 ROOT 2.0.0 | 6.12.38（界面示例） | 四链框架，载荷自备 |
| 17 | 4系临时root工具 | 4.19.157 | 小米10 ultra，仅 KSU |
| 18 | Shark | 6.18.21 / 6.12（98260）；99491 在 X Fold3 Pro 更稳 | 一加16 PYB110 通用化 |
| 19 | 轮椅聚合器 | 取决于内嵌工具（4.19 除外） | 聚合器，自动推荐 |
| 20 | AAA-临时ROOT | 98260：6.6.127(3666/7879/7946)/6.6.118(9655/3337/7473)/6.12.23/38/58/69/6.18.21(5构建)；43284兜底：5.10~6.18 KMI | 按 `uname -r` 尾号精确收录，多管理器 |
| 21 | 绿手雷提权 | 未标注（vivo/iQOO Pad5 Pro，橘子7） | 需 Shizuku |
| 22 | 山茶yu 新版提权工具 | 6.6.127（尾号3666；2.9版7879） | X200s/X200/X200PM，白名单制 |
| 23 | lhasa31 1.37 | 未标注（仅小米18 Fold / 平板9 Pro Max） | 3秒提权，多管理器 |
| 24 | TimerRoot Next | 98260（OPPO K12s） | 开源，原作者@Lefteris |
| 25 | ExtractKit-53361 | CVE-2026-53316（荣耀 MagicOS10，需提供 boot 适配） | 漏洞号与仓库名数字颠倒，待核实 |
| 26 | 彗星工作室提权工具 | 未标注（小米/红米 HyperOS3.0→4.0） | 免费闭源，官网唯一渠道 |
| 27 | BakaSU_DFRoot_grass | 43284（小米手表5/Watch2Pro，OS3.0.202） | armabi-v7a，成功率约70% |
| 28 | 月虹提权助手 | 5/6系内核（Stellar/DirtyFrag/GhostLock/GhostKey） | 非月虹一键隐藏，多方案聚合 |
| 29 | Help Root v1.6.33 | 6.1/6.6/6.12（GhostKey计时）+ 6.1.141/157/6.6.118/6.12.69（TimerRoot计时）+ 三星S24 | 三计时模式，多机型 |
| 30 | iQOO Neo8 DirtyFrag v1.0.19 | 5.10.246-gki-g8c3d0d7851ff（逐字节一致） | 仅 iQOO Neo8 V2301A |
| 31 | DirtyFrag for PD2338 | 5.15.137 / 5.15.178（PD2338，OriginOS4/5） | 开源适配，单机型 |

**按内核族速览**：4.19（工具17）｜5.4/5.10（工具4/20/30）｜5.15（工具3/13/20/31）｜6.1（工具1/8/9/10/11/13/20/29）｜6.6（工具1/8/9/13/20/22/29）｜6.12（工具1/3/8/9/13/16/18/20/28/29）｜6.18（工具2/3/13/18/20/28）｜非特定内核（工具4/6/14/15/19/21/23/24/25/26/27）

### 1. RootMyVivo（vivo / iQOO 骁龙一键 root）
- **基于漏洞**：CVE-2026-43499
- **目标**：vivo / iQOO 骁龙机型
- **方式**：通过 **EDL Kernel Payload** 实现即时 Root（开关式一键）
- **管理器**：KernelSU
- **酷安条目描述**：「一步基于 CVE-2026-43499 的 vivo / iQOO 骁龙 BL root 工具，通过 EDL Kernel Payload 实现即时 Root，开关式一键 KernelSU」，19 讨论
- **价值**：**这是 CVE-2026-43499 的成品工具**——之前 GitHub 清点里 43499「无实现」，酷安这里补上了
- **下载链接**：
  - 主仓库（APK + README）：https://github.com/zenyxx-xd/RootMyVivo
  - 中文说明：https://github.com/zenyxx-xd/RootMyVivo/blob/main/README.zh.md
  - Payload 目录（设备/内核清单）：https://github.com/zenyxx-xd/RootMyVivo-Payloads
  - Exploit 源码：https://github.com/zenyxx-xd/RootMyVivo-Exploit
  - **下载**：Releases 页 → `https://github.com/zenyxx-xd/RootMyVivo/releases`
- **GitHub 侧已验证机型**（比酷安更细）：iQOO Neo 11（6.6.89/6.6.127，作者自测）、iQOO Z10 Turbo Pro（6.6.89）；待验证移植：iQOO 13 印度版、Neo10 Pro、vivo X200/X200 Pro
- **支持内核**：**6.6 < 6.6.140**、**6.1 < 6.1.145**（未修 43499 即可用）；社区实测另有 6.12.87（iQOO Neo10 Pro）
- 定位：酷安搜索「临时root」→ 应用类目 → RootMyVivo

### 2. HOneClick 2.0（荣耀一键 root，已逆向）
- **作者**：酷安 @熠寻（包名 `com.aiden.honoroneclick`，38MB，sha256 `e6693693...c8c`）
- **双引擎**：CVE-2026-98260（主）+ CVE-2026-99491（副，`exp117`）
- **目标**：3 个荣耀 6.18.21 build（109/115/117），Android 17，4K 页
- **支持内核**：**6.18.21**（109 / 115 / 117 三个 build）；上游 109 走 64560+98260、115/117 走 98260，熠寻 2.0 版另加 99491（exp117）
- **入口**：Shizuku + SukiSU 单变体，按 `uname -r` 自动路由
- 详细字段见 `可用临时root漏洞清单.md` 的 99491 小节
- **下载链接**：
  - ⚠️ **上游作者就是 GitHub 的 `superboyyy`（Aiden）**——包名 `com.aiden.honoroneclick` 的 "aiden" 正对应上游
  - 上游仓库（原版）：https://github.com/superboyyy/HOneClick
  - 上游自述：「荣耀临时 root 工具，目前仅在 Magic9 Pro Max 测试，仅用于个人研究」，2026-11-12 更新
  - 上游已验证内核：A=`...abogki542339678-4k`(64560/98260-109)、B=`...abogki564062290-4k`(98260-115)、C=`...abogki572422516-4k`(98260-117)
  - **下载**：Releases → `https://github.com/superboyyy/HOneClick/releases`
  - ⚠️ 酷安 @熠寻 的 HOneClick-2.0 是**二次打包**（加了 99491 `exp117` 引擎 + 图形界面），**上游 Releases 里没有这个 2.0 版**；2.0 只能在酷安客户端内取
- **上游 vs 熠寻版区别**：上游只带 98260/64560 双引擎（按 uname 选 109/115/117），熠寻版额外加了 99491 引擎

### 3. woshigenm（CVE-2026-99491 原始作者）本人在酷安
- **身份**：`woshigenm/CVE-2026-99491` 作者（Redmi K70 / 5.15.178 原始 PoC），酷安同名账号 @woshigenm
- **支持内核**：**5.15.178**（原始 PoC / FANXIAOCHAO）、**6.18.21**（iQOO / 玄戒 O1 移植）、**6.12.69**（prague / K90 Max）——这批内核没有一个是 6.1
- **动态要点（2026-11-27 实读）**：
  - 99491 方案以 **GPL v2 无偿开源**，供社区自由研究
  - **吐槽有人拿他代码不守 GPL**：未按要求公开对源码、删版权/许可证声明、把生成基本私有化
  - 自称「无意针对个人，不追求利益，只希望使用者遵守开源条款」
  - 帖子标签：**`#临时root免刷BL锁#` `#荣耀WINRT#` `#MagicOS11#`**
- **两个价值**：
  1. 99491 是 **GPL v2 可分发**（对比 GhostKey/98260 fork 无 license、仅研究）——想做集合工具，99491 这条链的授权更干净
  2. 标签 #荣耀WINRT# #MagicOS11# 说明 **99491 已被移植到荣耀 MagicOS 11 / WINRT** 平台，覆盖面在扩大
- 定位：酷安搜索 99491 相关 → @woshigenm 动态
- **99491 全部实现的下载链接**（GitHub，GPL-2.0）：

| 实现 | 仓库 / 下载 | 内核 | 机型 |
|---|---|---|---|
| 原始 PoC（5.15） | https://github.com/CrackerCat/CVE-2026-99491 （原 woshigenm 仓库） | 5.15.178 | Redmi K70 (vermeer) |
| woshigenm 原仓库 | https://github.com/woshigenm/CVE-2026-99491 | 5.15.178 | Redmi K70 |
| FANXIAOCHAO 变体 | https://github.com/woshigenm/CVE-2026-99491-FANXIAOCHAO | 5.15 | — |
| 6.18 移植（iQOO） | https://github.com/Yunnijian/CVE-2026-99491 | 6.18.21 | iQOO（一加16/iQOO15） |
| 6.18 移植（镜像） | https://github.com/CrackerCat/Yunnijian-CVE-2026-99491 | 6.18.21 | OPlus |
| hapt 变体 | https://github.com/FatBrother1/hapt-99491 | — | — |
| 玄戒 O1 版（XRING） | https://github.com/ChaYeWuu/XRING-CVE-2026-99491 | 6.18.21 | 玄戒 O1 |
| K90 Max 版（prague/JANUS-KSU） | https://github.com/ChaYeWuu/prague-CVE-2026-99491 | 6.12.69 | K90 Max / K Pad 2 |
| **下载** | 各仓库 Releases 页 | — | — |

> **说明**：原 `woshigenm/CVE-2026-99491` 现主要由 **CrackerCat** 托管镜像。99491 链常需串 **CVE-2026-98499** 泄漏 KASLR（prague/XRING 版用 kprobe 取 slide，不串 98499）。**这批内核没有一个是 6.1**。

### 4. DRRoot（DirtyFrag 成品工具）★ 重要发现
- **作者**：海鸥（酷安）
- **基于漏洞**：**CVE-2026-43284（DirtyFrag）** —— 用内核 page cache 写入漏洞 + 自定义内核模块实现 root
- **特点**：
  - **无需解锁 Bootloader**（免 BL）
  - **不依赖 Shizuku**
  - 取得权限后交给 **KernelSU / KernelSU-Next / KowSU** 等管理器接管
  - **内置禁用模块和卸载复原**（便于恢复，降低变砖风险）
- **标签**：`#root提取#` `#红米K40游戏增强版root#`
- **价值**：**推翻我之前的判断** —— 之前 GitHub 侧清点认为 DirtyFrag（43284/43500）"Android 无成品、机制性受限"，酷安这里 **DRRoot 是它的成品工具**，且支持红米 K40 游戏增强版
- **下载链接**（GitHub 侧实际项目）：
  - **DFRoot**（上游，海鸥帖里说的就是它）：https://github.com/diabl0w/DFRoot
  - GitCode 镜像（下载方便）：https://gitcode.com/gh_mirrors/df/DFRoot
  - **DirtyFrag**（三星 OneUI 加固分支，mitschud，GPL-2.0，v1.18）：https://github.com/mitschud/dirtyfrag
  - DirtyFrag APK 直下：Releases → `https://github.com/mitschud/dirtyfrag/releases`（约 307 KB，8 个预编译 dfroot 模块）
  - ⚠️ 酷安 @海鸥 帖里叫"DRRoot"，GitHub 上游对应 **DFRoot**；mitschud/dirtyfrag 是其三星分支
- **别名**：**DirtyFrag 手雷提权工具**（全量应用官方介绍即叫"手雷提权工具"，版本 v1.17，286KB）
- **手雷提权下载页**（第三方应用站，可直接下载安装包，非 GitHub）：
  - 手机乐园：https://www.shouji.com.cn/down/1821893.html
  - 3DM 手机频道：https://app.3dmgame.com/android/574162.html
- **支持内核**：KMI 覆盖 **Android 12-5.10 至 Android 17-6.18**（arm64-v8a / Android 12+）；KMI 仅为初步兼容检查，实际看内核配置与导出符号
- **适配机型**：
  - 架构：arm64-v8a；系统：Android 12 及以上
  - 内置 KMI 模块覆盖 Android 12-5.10 到 Android 17-6.18（KMI 仅为初步兼容性检查，实际受内核配置、导出符号、SELinux 行为、设备路径影响）
  - 已知实测机型：iQOO Z95G
- **功能要点**：免 BL、免刷机，基于内核页缓存写入缺陷 + xfrm-ESP/RxRPC 相关漏洞，提权后交给 KernelSU/ReSukiSU 加载模块做 su、系统参数调整、设备伪装、性能调度等；重启即失效，临时 root。
- 定位：酷安搜索「临时root」→ 应用 RootMyVivo 页 → 帖子 海鸥「DRRoot 是一款用内核漏洞 DirtyFrag...」

**DRRoot 实战反馈（话题「红米K40游戏增强版root」，15 讨论）：**
| 用户 | 机型 | 反馈 |
|---|---|---|
| 慕亦 | K40 游戏增强版 | 问"有没有原生内核字符串" |
| 温如初 | — | 转发 DRRoot 完整介绍（DirtyFrag/43284，page cache 写入 + 内核模块，免 BL 不依赖 Shizuku，交给 KSU/KSU-Next/KowSU，内置卸载复原） |
| 云轩阁电玩改装 | — | 求性能模块（#Magisk模块#） |
| **ILoveBeef** | **Redmi K40 游戏增强版** | **"为什么我刷 p 神补丁 boot 显示 `Patch kernel error: 139`？k40g 好像默认就不开 kallsyms 的，没有这个 feature 它修补不了 fp"** ← **关键坑：K40G 默认关闭 kallsyms，导致内核补丁失败** |
| 求带飞K40团团 | Redmi K40 | "求求代做，请喝茶"（需代刷） |
- **注意**：K40G 这类机型 **kallsyms 默认关闭**，会影响依赖符号表的内核补丁/利用链，DRRoot 在这类机器上可能需要额外处理。

### 5. RootMyVivo 已验证机型（带完整内核串）

> **支持内核小结**：社区实测 6.12.87（iQOO Neo10 Pro，混合串）、6.1.112（iQOO Neo10 标准版）；作者自测 6.6.89 / 6.6.127（iQOO Neo 11）。
| 作者 | 机型 | 内核 / 备注 |
|---|---|---|
| att头 | iQOO Neo10 Pro | 6.12.87（`6.12.87-android15-8...android14` 混合串） |
| 小钢5556 | iQOO Neo10 标准版（骁龙8 Gen3, V2425A） | **6.1.112-android14-11-maybe-dirty**；自述"主要是这个内核版本的 `libksu.so`，用 magisk 手动注入 KernelSU" |
| 我上大号root前 | iQOO Neo10 Pro | 未标注内核 |

### 6. 月虹一键隐藏（root 隐藏/检测绕过模块）★ 临时root配套
- **开发者**：**@月虹yh**（酷安）
- **定位**：临时 root 后的 **root 隐藏模块**，用于绕过游戏/App 的 root 检测（不是提权漏洞本身，是 root 后配套）
- **配合工具栈**（帖子截图完整显示）：
  - **Synaptic v7.1.1**（开关模块）
  - **HMA-OS2 zygisk**（Zygisk 模块）
  - **zyisksu-V14+ (d84d7-48f)** zygisksu loaded
  - **Zygisk Next** loaded
- **使用方法**（作者教程原话）：
  1. 第一步开 `su`，用 zygisksu 模块夹入白名单
  2. ksu 权限进入月虹一键隐藏模块，点击权限管理
  3. 打开 fima-oss 点击启用管理确认游戏已开启隐藏
  4. 游戏列表确认后，应用管理里手动加入白名单
- **标签**：`#临时root免刷BL#` `#月虹一键隐藏#`
- **适配机型**：**全机型**——配套戴玛山h「全机型 临时root免刷BL环境搭建 详细教程」，月虹模块在临时 root 全机型环境通用，非单一机型专属。
- **支持内核**：不适用（临时 root 后的隐藏模块，全机型 / 全内核通用）
- **下载**：**蓝奏盘**（作者 @月虹yh 发布；若蓝奏链接未随文给出，需从酷安作者「戴玛山h」的动态里取对应蓝奏盘，或按他全机型教程的蓝奏指引获取）。
- **热度**：点赞 11，评论 20，**1.7 万次浏览**
- **作者帖子**：戴玛山h（Lv6，Redmi Note 12T Pro），标题"全机型 临时root免刷BL环境搭建 详细教程"
- 定位：酷安搜索「root免刷BL」→ 帖子 戴玛山h
- **工具栈配合（提权到 root 后才能用）**：Synaptic v7.1.1、HMA-OS2 zygisk、zyisksu-V14+、Zygisk Next

### 7. HyperOS4 官改 ROM（K90PM / K100PM）
- **作者**：江南西街阿伟（Lv8，Redmi K100 Pro Max）
- **内核版本**（帖中明确列出）：**K90PM 4.0.8.0 / K100PM 4.0.8.0**
- **说明**：4.0.8.0 是 **ROM 版本号**而非 Linux 内核版本；动态未标注具体内核串
- **内容**：澎湃 OS4（HyperOS4）正式版官改，含 K90PM/K100PM 适配
- **注意**：小米官方 BL 解锁现需排队申请，审核通过后 7 天才能解锁——这是大家搞"免刷BL临时root"的背景原因
- 定位：酷安搜索「root免刷BL」→ 帖子 江南西街阿伟

### 8. GhostLock（43499 一键 App，98260 那套的蓝本）★ 高热度
- **基于漏洞**：CVE-2026-43499（futex PI UAF），**正在整合 CVE-2026-43284（DirtyFrag）做双后端**
- **定位**：一个 App 点一下就临时 root + 装 KernelSU/ReSukiSU，免解 BL、免刷机、免清数据
- **热度**：GitHub 2.2k+ star，多次登顶 Trending Kotlin 榜；2026 年 7 月底创建
- **支持内核**：内核 **6.1 / 6.6 / 6.12** 多族（必须精确匹配，版本 / 编译号 / 厂商后缀差一位都硬跑失败）
- **适配机型**：覆盖小米 HyperOS3、vivo/iQOO 联发科、三星 S22 Ultra/Z Fold8、部分 Pixel、部分一加。**适配机型明细见项目 `docs/supported-devices.md`**（设备表为官方适配清单，比只列内核族更准）。
- **profile 来源**：内置偏移提取器，支持 ① 解析 OTA 链接 ② 解析本地 boot.img（联发科还要 xbl_config.img）③ 导入社区 offsets.conf —— **跟你那套 boot 推算思路一致**
- **协议**：Apache-2.0（可分发）
- **下载链接**：
  - App 仓库：https://github.com/YuKongA/ghostlock-app
  - Releases（APK）：https://github.com/YuKongA/ghostlock-app/releases
  - 支持设备表：项目 `docs/supported-devices.md`
  - 命令行版二进制（极客向）：项目内 `make -C src ghostlock` 自编

> **GhostLock v1.2（604）更新（2026-11-28 实读）★ 高热度，已纳入最新版**：
> - **标签**：`#ghostlock#` `#临时root免解BL锁#` `#ColorOS17#`
> - **改名**：仓库与安装包统一改为 **LSPrivilege**，包名 `org.lsposed.lsprivilege`
> - **新增机型配置**：OPPO A78 5G 新 OTA 内核（官方推新 OTA、内核变化，补对应 profile，升级系统后 A78 仍可继续用）；**小米 MIX Fold 3、荣耀 400** 等内核配置
> - **新增管理器**：支持 **APatch**
> - **稳定性改进**：victim 校验管道读取加入 3s 轮询超时，不再卡住
> - **版本**：1.2（604）构建，功能与旧版保持一致
> - **使用前必看**：① 只支持**内核精确匹配**，版本/编译号/厂商后缀差一位都硬跑会失败，别硬跑；② 先备份再操作，无"试试看"余地；③ 需 Shizuku 或受支持 root 管理器环境，权限给全再执行；④ 出问题先看导出日志（高级选项 → 导出 Debug 日志），带日志提问比描述现象有用。
> - **更新后适配机型补充**：OPPO A78 5G、小米 MIX Fold 3、荣耀 400（均新增对应内核配置）

### 9. KSuRoot（43499 一键 KernelSU，多机型动态库内置）
- **基于漏洞**：CVE-2026-43499（GhostLock）
- **定位**：一键 KernelSU 提权，**内置 122 条厂商载荷**（vivo/iQOO、小米、三星、Pixel 等），按机型+内核+commit 三级匹配，离线可用、免 ADB
- **支持内核**：**6.1 / 6.6 / 6.12** 三族，各有专属基线 + 50 档上游内核适配；内置 122 条厂商载荷按「机型+内核+commit」三级匹配
- **亮点**：新增「载荷构建」——用本机 boot.img 解析偏移打出适配本机的载荷（通用 / vivo 专用），跟你 LSPrivilege 思路同源
- **蓝厂提示**：vivo 调度严格，提权前先在开发者选项开「停止限制子进程」，否则子进程被杀
- **协议**：Apache-2.0
- **下载链接**：
  - 主线（huzc）：https://github.com/huzc/KSuRoot
  - Mod 版（hmascs，v4.1.2，带液态玻璃 UI + 载荷构建）：https://github.com/hmascs/KSuRoot
  - 另一 fork：https://github.com/JimmyChen-chem/KSuRoot
  - **下载**：各仓库 Releases 页

### 10. RootMyS24（三星 S24 系列，双引擎）
- **基于漏洞**：**双引擎** —— CVE-2026-98260（One UI 9.0 / 6.1.162）+ CVE-2026-43499（GhostLock，6.1.145 及更早）
- **目标**：三星 Galaxy S24 系列（S9210/S9260/S9280）+ 国行 Z Fold6
- **支持内核**：**6.1.162**（98260 / One UI 9.0）、**6.1.145 及更早**（43499）；美版 S24（SM-S921U 等）构建号不同不支持
- **特点**：免解 BL、**不熔断 KNOX**（e-fuse 不变）、半持久（重启后重跑一次）、支持 Zygisk-Next/LSPosed/KnoxPatch
- **下载链接**：
  - 主仓库：https://github.com/NanoTurtle1145/root-my-s24
  - Releases：https://github.com/nanoturtle1145/root-my-s24/releases
  - ⚠️ **美版 S24（SM-S921U 等）暂不支持**（内核构建号与国行不同）

### 11. TimerRoot（98260 Android 前端，Pixel 系）
- **基于漏洞**：CVE-2026-98260（POSIX CPU timer UAF，跟 64560 同类）
- **定位**：一键 root shell + KernelSU late-load（走 Shizuku），原作 OnePlus，被移植到多数 Pixel
- **支持内核**：`6.1.162-...-ab16261587`（2026-10 补丁）、`6.1.172-...-ab16385437`（2026-11 补丁），Pixel 6→10a
- **实测**：Pixel 7A / 9A 已测，6A / 10 Pro 未测
- **下载链接**：
  - 原版（OnePlus）：https://github.com/kpgc10kai/TimerRoot
  - Pixel 移植版：https://github.com/MVN123123123123123/TimerRoot
  - **下载**：各仓库 Releases 页

### 12. Root-My-Pixel（Pixel 系 43499）
- **基于漏洞**：CVE-2026-43499
- **目标**：Google Pixel 支持 jailbreak 的机型
- **支持内核**：动态未标注（基于 43499，门槛可参考同漏洞工具 6.1 < 6.1.145 / 6.6 < 6.6.140）
- **热度**：519 star
- **下载链接**：GitHub 搜 `Root-My-Pixel`（同作者 NanoTurtle1145 系列风格）

### 13. GhostKey（CVE-2026-98260 一键提权，Shizuku+NDK Native）
- **基于漏洞**：CVE-2026-98260（POSIX CPU timer UAF，与 64560 同类）
- **定位**：面向已授权安全研究/自用设备的 Android 一键提权工具，手机端点击即提权，无需 PC/命令行；通过 Shizuku 取得 adb shell 上下文作为提权入口，exploit C 源码经 NDK/CMake 编入 `libcve98260.so`。
- **核心能力**：
  - 一键 ROOT：手机点击完成提权
  - 内置内核偏移表：按 `uname -r` 精确匹配多版本 profile，无匹配时引导导入 boot.img 自动解析
  - KASLR slide 精确反解：从 trace call_site + kallsyms 未重定位地址反解，不写死内核锚点
  - OTA boot 镜像解析：内置 BootImageParser/ImgToProfile/KallsymsExtractor，从 boot 镜像反推内核符号与偏移
  - KernelSU 衔接：KsuResolver/KsudStage 负责与 KernelSU 集成
  - 运行日志分档 + 失败诊断（FailureDiagnoser），配实时终端面板
- **支持内核**：内置 profile 覆盖 **5.15 / 6.1 / 6.6 / 6.12 / 6.18** 系列（按 `uname -r` 精确匹配，无匹配时导入 boot.img 自动解析）
- **已验证机型**：OPPO Find X8 Ultra（6.6.118-android15-...）、小米 18 Pro Max（代号 madrid / SM8975 / 6.18.21-android17-...）。机型配置只是加速层。
- **运行须知**：利用链临时把 SELinux 由 Enforcing 改为 Permissive，verify 后保持 Permissive，ksu-takeover 成功后切回 Enforcing，需时可 `adb reboot` 恢复；KernelSU 的 su 由 App 自身 uid 通道探测。
- **下载链接**：
  - 仓库：https://github.com/TheRhodes/CVE-2026-98260-GhostKey-03152026（另一同源 `Feiman55/CVE-2026-98260-GhostKey`）
  - 编译产物命名：`GhostKey--arm64-v8a-release.apk`（约 5.8MB，release 构建，勿用 assembleDebug）
  - ⚠️ **许可证限制**：仅供授权安全研究与自用设备测试，超范围使用不在许可范围内；构建后产物有概率注入阶段重启
- 定位：GitHub 搜 `CVE-2026-98260-GhostKey`

> **补充说明（98260 其它移植，均有 GitHub）**：
> - 小米 yingtian/lhasa（Pad 9 Pro Max / 18 Fold，6.18.21）：https://github.com/dunova/r-r-r
> - 联想 Tab TB710FU（Android 16）：https://github.com/aoxzh/cve-2026-98260-tb710fu
> - 小米 17 Pro Max：https://github.com/Gr1ffend0r/CVE-2026-98260-Xiaomi-17-Pro-Max
> - 小米 popsicle（Android 17）：https://github.com/quyicheng03-boop/CVE-2026-98260-popsicle-android
> - 其他 98260 同源实现（参考）：`yijiacloud/ghostlock-cve-2026-43499-4.19-k40`（Redmi K40/骁龙4.19）、`polygraphene/CyberMeowfia`（Galaxy S26 port of GhostLock）、`combgeng6th/DirtyInit`（三星 uinit:s0 通用 root）

### 14. 根之使魔（ROOT 环境适配/切换 + 诊断拉起临时 su）※ 真实性已核实
- **真实性**：✅ **真实存在**（非骗局）——酷安「临时root免解BL锁」圈近一个月有 **19 条**相关动态（iQOO 15 / iQOO Z11 Turbo 等机型用户），多人求资源/推荐；多家软件站收录，版本 v4.0.0、7.62MB、2026-11-16~18 更新。
- **定位**：⚠️ 它不是独立的漏洞提权 EXP，而是 **ROOT 管理器切换 + 环境检测工具**——依赖 **Shizuku** 授权运行，需**导入机型专属诊断包**后自动匹配内核漏洞、拉起临时 su。软件站宣称"开源透明"，但**未找到官方 GitHub 仓库/作者公开源码**，按"只收录真实可核实来源"原则，此项为**第三方分发**，下载需自行核验安全性。
- **兼容管理器**：KernelSU、FinaSU、SukiSU-Ultra、KernelSU-Next、BakaSU（ReSukiSU）等主流内核级 ROOT 方案一键切换适配。
- **适配机型 / 环境**：arm64-v8a，宣称覆盖 Android 10 至最新；实际能力取决于导入的诊断包是否匹配本机内核——酷安流通机型主要为 **iQOO 15、iQOO Z11 Turbo**。KMI/UAPI 过低时需刷同 UAPI 分支或重新修补 boot/init_boot。
- **支持内核**：不绑定具体内核（取决于导入的机型诊断包）
- **核心功能**：多 ROOT 管理器自由切换、内核环境检测报告、导入诊断包拉起临时 su、操作日志回溯、多 SU 冲突预警、Material3 主题/悬浮底栏等 UI。
- **下载链接**（第三方软件站，非官方开源仓库）：
  - 3DM 手机频道：https://app.3dmgame.com/android/574546.html
  - 3DM 手游（镜像页）：https://shouyou.3dmgame.com/android/574549.html
  - 新绿资源网：https://m.xlhs.com/app/172181.html
  - 289 手游网：https://m.289.com/azrj/611180.html
  - 三八软件园：https://www.38down.com/soft/83297.htm
  - ⚠️ 酷安动态中有人求资源但无人给出直链，未找到作者官方发布页/GitHub；下载请认准上述站点的 v4.0.0 安装包并自行校验。
- 定位：酷安搜索「根之使魔」→ 话题 `#临时root免解BL锁#` 相关动态

### 15. Aisupass（开源 AI 辅助提权框架，内置三条漏洞链）★ 开源可核实
- **性质**：开源免费（**GPL v3.0**），Flutter 写的 AI 辅助 root 工具，内置三条公开漏洞利用链的原生实现，可自行 clone 编译
- **内置漏洞链**：
  - GhostLock — CVE-2026-43499（futex PI UAF）
  - DirtyFrag — CVE-2026-43284（page cache 写入）
  - GhostKey — CVE-2026-98260（POSIX CPU timer UAF）
  - 上游固定版本：`YuKongA/ghostlock-app`@4ebc726（Apache-2.0）、`DONGDERS/DirtyFalg-vr`@d4f5c9f（GPL-2.0）、`Again1996-bit/CVE-2026-98260-GhostKey`@9c216a8（无许可证，见 THIRD_PARTY_NOTICES §11）、`hmascs/KSuRoot`4.1.2 的 127/129 个 payload `.so`
- **功能**：设备信息/ROOT·ADB 状态、kernel profile 从 boot.img/OTA 导入与编辑、四管理器定位、按次诊断日志；新版新增自动搜酷安帖子找 ROM 包、第三方 ROOT 管理器、Stellar 通道、无线 adb 自动连接
- **支持内核**：不绑定具体内核（取决于从 boot.img/OTA 导入的 kernel profile）；三条链分别覆盖 43499（6.1/6.6/6.12）、43284（Android12-5.10~Android17-6.18）、98260（5.15/6.1/6.6/6.12/6.18）
- **适配**：不绑定具体机型；支持 KSU/APatch 等第三方管理器
- **下载链接**：
  - 官网：https://aisupass.org
  - GitHub 仓库：https://github.com/dugongzi/Aisupass
  - GitHub Releases（APK）：https://github.com/dugongzi/Aisupass/releases
- **编译**：Flutter + JDK17 + Android SDK(minSdk30)+ NDK；`flutter pub get && flutter gen-l10n && flutter build apk --debug`
- **定位**：酷安动态 75311057「开源AI临时root提权工具Aisupass新版功能」（作者 挽风的技术教程，一加11），2026-11-28；GitHub 仓库已实测核实

### 16. 荣耀临时 ROOT 2.0.0（一樽，四链框架，载荷需自备）
- **性质**：⚠️ **框架型**——集成 64560 / 98260 / 99491 / 43284 四条公开内核提权链的**路由·投递·判定·接管**，但载荷需自行准备；下一版才把 64560 链载荷内置
- **使用**：依赖 Shizuku 授权 + 导入 exploit 载荷（自动扫描或手动选），「内核适配」行命中才能执行；不写分区、重启恢复，有概率触发内核 panic 自动重启
- **支持内核**：界面示例 **6.12.38**（四链覆盖 64560 / 98260 / 99491 / 43284）；看内核版本而非型号，同型号不同固件方案不同
- **适配机型**：荣耀 Magic3~Magic9、Magic V 全系、数字 50-500、X8-X70、Play、GT、Win
- **版本**：v2.0.0 · 39MB · 2026-11-27
- **下载链接**：123 云盘直链 https://1814259886.share.123pan.cn/123pan/4zGbVv-x09m3
- **定位**：酷安动态 75308442「烧了 1.5 亿 Token，做出一个一键临时 root」（作者 一樽），2026-11-28

### 17. 4系临时root工具（小米10ultra，CVE-2026-43499）
- **漏洞**：CVE-2026-43499，成功率标称接近 99%
- **内核**：仅适配 linux **4.19.157**；仅 KSU 管理器
- **适配机型**：小米 10 ultra（小米10至尊纪念版）；作者称点赞多会适配更多 4 系内核
- **下载**：⚠️ 动态未给直链，只写"工具主页组织获取"，需进酷安作者主页（qkner）取
- **定位**：酷安动态 75309064「4系临时root工具」，2026-11-28，标签 `#临时root免解BL锁#` `#临时root#` `#小米10至尊版#`

### 18. Shark 提权工具（★ 一加16/PYB110 一键越狱通用化成品）
- **身份**：即 **OnePlus 16 (PYB110) 一键越狱工具**的通用化成品，包名 `com.pyb110.onekey`（pyb110 正是一加16型号码），**GitHub 开源项目 `CrackerCat/OnePlus16-Jailbreak`**，酷安作者 **@Smartisan_Apple（Lv.6）**
- **漏洞**：**CVE-2026-98260**（POSIX CPU timer UAF），内置三条独立利用链；一加16 原版 README 走 6.18 / 6.12 两条 98260 分支；有用户反馈 vivo X Fold3 Pro 上 **99491 比 98260 更稳**（15秒、跑5次重启1次）
- **支持内核**：**6.18.21**（一加16 PYB110 原版）、**6.12**（98260 分支）；一加15 C17.201 封堵 64560 后改走 98260
- **使用前提**：需 Shizuku / Stellar / ADB Shell（uid 2000）任一环境，shell 身份驱动设备端 exploit；首次需手动填免责声明、建议先重启
- **兼容管理器**：KernelSU、FinaSU、KernelSU Next、BakaSU、SukiSU Ultra 等主流 LKM 方案，可自由切换无需重刷
- **内核指纹识别**：自动解析 `/proc/version`、dmesg、`/proc/config.gz`，识别内核主版本（6.12/6.18）、厂商补丁集、CONFIG_KALLSYMS/CONFIG_BPF_SYSCALL 等关键配置
- **进阶开关**：禁用系统安全弹窗、软重启保留提权、卸载内核安全防护、SUSFS 隐藏、LKM 动态加载/卸载、SELinux 临时切换
- **适配机型（酷安实测流通）**：一加15 / 15T / Ace7 / Ace7Pro / Ace6T / 一加平板3Pro / OPPO Pad mini（一加15 C17.201 封堵 64560 后改走 98260）、iQOO Pad Pro 8.8英寸（加驱动白名单可刷驱动）、vivo X Fold3 Pro（99491）；原版专为一加16 PYB110（6.18.21 GKI）
- **版本/体积**：各软件站标注 1.42~1.49 不一，约 38.2MB
- **下载链接**：
  - GitHub 源码：https://github.com/CrackerCat/OnePlus16-Jailbreak（⚠️ **无 Releases 预编译包**，需自行编译；仓库内有一加16 专用 LKM/ksud）
  - 酷安：作者 @Smartisan_Apple 组织内免费获取（防倒卖加激活码，声明永久免费）
  - 第三方软件站（需自行校验）：https://m.anfensi.com/down/437218.html 、 https://www.appskong.com/app/7121.html 、 https://www.9k9k.com/app/109823.html 、 https://www.pejdw.com/app/5838.html
  - 一加15 C17.201 教程所需文件（含Shark）：https://pan.quark.cn/s/311467e28852
- **定位**：酷安动态 75122885「一加15 C17.201版本临时root」（含完整Shark教程）、75065867（qkner 聚合工具提到 shark）、75311672（99491+XFold3Pro）

### 19. 轮椅一键聚合工具（qkner，内置近20种提权工具）※ 聚合器
- **性质**：**聚合器**而非单一 EXP——一个 App 内置近 20 种提权工具（含 **shark、ghostkey** 等主流+专用机型工具），自动分析机型/内核推荐最适配工具，提高成功率
- **漏洞**：取决于内嵌工具（含 98260 等）
- **支持内核**：取决于内嵌工具（覆盖 5.15 / 6.1 / 6.6 / 6.12 / 6.18）；⚠️ 4.19 内核暂不适配，走工具17 专用版
- **适配机型**：小米/红米全系、一加全系、真我全系、OPPO全系、vivo/iQOO 全系，华为/荣耀部分系列；不限版本但需有适配工具；⚠️ 4系内核暂不适配（作者已单独开发 4.19.157 工具，见工具17）。2026-11-24 已更新 iQOO 15 系列临时+转永久方案（实测 2-3 分钟）
- **合规声明**：作者称严格遵守 GPL2.0/GPL3.0，源码配套发出，完全免费、不二改倒卖、标明各工具作者
- **下载**：⚠️ 动态未给直链，获取方式为「主页组织获取 / 私信发群 / 加企鹅（QQ群）」；相关「4系临时root工具」同为 qkner 发布（见工具17）
- **收费核查（2026-11-28）**：✅ **非骗钱，倾向免费公益**——①原帖全文明确"完全免费、不收取任何费用、不二改倒卖、源码配套发出"；②原帖评论区 20 条全是"求链接/问机型"，无任何收费/被骗投诉；③作者早期动态 74846140 明确"临时root免费刷做公益……都是免费的"，并有"主页加企鹅"引流到 QQ 群（国内临时root圈常见分发方式）；④他人转载帖（兴趣是搞机罢了 Lv2、Root_Ai Lv4）内容基本原文复制，无收费、无链接。**未见任何激活码/付费/转账/卖包证据**，与已剔除的"包教包会/来找我搞"卖包类不同。⚠️ 但分发走 QQ 群/私信、无公开直链，下载来源需自行核验，警惕二次分发者夹带私货
- **作者**：酷安 @qkner（uid 44207530，Lv.3，563 粉丝）
- **定位**：酷安动态 75065867「史上最轮椅的一键临时root工具」，2026-11-14；转载/更新帖 75000929、75242496（11-24 更新）、75180303


### 20. AAA-临时ROOT（多内核尾号精确收录 + 双链路）★ 新
- **发布**：酷安 @不知名的哒（动态 75328799，2026-11-29）；整合 @山茶yu、@Smartisan_Apple 两位大佬的方案
- **定位**：Android 13+ 一键临时 root，免 BL、免刷镜像、免重启；Shizuku 取 shell 后把 KernelSU 系模块 late-load 进内核，重启即还原
- **漏洞**：**CVE-2026-98260 主链路**（按 `uname -r` 内核版本 + 构建尾号精确收录）+ **CVE-2026-43284 兜底链路**（按内核 KMI 匹配，覆盖更广）
- **支持内核 / 精确尾号 / 适配机型**（帖中明确列出，应用内自动识别无需手选）：
  - 6.6.127 / Android 15：尾号 **3666、7879、7946** → vivo X200 Ultra（PD2454）、vivo V2405A（PD2405）、构建 abogki573773666 对应机型
  - 6.6.118 / Android 15：尾号 **9655、3337、7473** → PKJ110、PKH110、一加平板系列
  - 6.12.23 / Android 16：尾号 **8634** → vivo V2505A
  - 6.12.38 / Android 16：尾号 **2068** → PLR110
  - 6.12.58 / Android 16：尾号 **3644、7229、7742、9896** → PLZ110、vivo V2505A（OS6 与 OS7 两批均覆盖）
  - 6.12.69 / Android 16：尾号 **5446、2235、9445** → 欧加系 6.12.69 机型
  - 6.18.21 / Android 17：尾号 **8958、3930、5092、6176、3812** → 欧加系（OPPO / 一加 / realme）
  - 43284 兜底 KMI：android13-5.10 / android13-5.15 / android14-5.15 / android14-6.1 / android15-6.6 / android16-6.12 / android17-6.18
- **管理器**：KernelSU、KernelSU Next、FinaSU、BakaSU、SukiSU Ultra、YukiSU、SukiSU Nova + 热切换（Dynamic Switching）
- **下载链接**：
  - 夸克：https://pan.quark.cn/s/5eebda9dabdf （提取码 `arz6`）
  - 百度：https://pan.baidu.com/s/1hFX2e0XdIodop51KvJfDBA
- **失败排查**：先看日志最后一级退出码——绝大多数失败是「内核版本或构建尾号不在支持列表内」或「Shizuku 未授权」

### 21. 绿手雷提权（vivo / iQOO Pad5 Pro，橘子7）★ 新
- **发布**：酷安 @咎绪（动态 75329513，2026-11-29）
- **适配机型**：**vivo / iQOO Pad5 Pro**，支持橘子七（OriginOS 7）最新版本；帖中称临时 root 后可用联网修复等功能
- **漏洞 / 内核**：动态未标注；支持内核待实测
- **前提**：需搭配 **Shizuku** 使用
- **下载链接**：123 云盘 https://1849658992.share.123pan.cn/123pan/CZVkvd-xytQd （需密码，见帖）
- ⚠️ 与「手雷提权 / DFRoot」不是同一个工具，别混淆

### 22. 山茶yu 新版提权工具（X200 系列，白名单制）★ 新
- **发布**：酷安 @山茶yu（动态 75324984，2026-11-28）
- **漏洞 / 内核**：98260；内核 **6.6.127 尾号 3666**（2.9 版尾号 7879 仍在旧链接）
- **适配机型**：作者自机 **vivo X200s**，理论上 **X200 / X200PM** 可用，其他不保证；**必须核对内核尾号 3666**
- **特点**：新版大幅提高成功率（约1分钟），适配 3 个管理器；⚠️ **白名单制**——提权载荷云端存放，App 内生成机器码需私信作者加云端，永久有效；**新版日志会上传云端**，介意者勿下
- **下载链接**：123 云盘 https://1827527620.share.123pan.cn/123pan/6F9Kjv-qGFuA （后续更新可在软件在线更新页直接下载）

### 23. lhasa31 1.37（小米 18 Fold / 平板 9 Pro Max 专用）★ 新
- **发布**：酷安 @汐木泽（动态 75327105，2026-11-29）
- **适配机型**：**仅小米 18 Fold、小米平板 9 Pro Max**（其他机型明确不要问）
- **漏洞 / 内核**：动态未标注；3 秒提权，称非常稳定
- **管理器**：1.37 新增支持 **KernelSU Next、SukiSU Nova、FinaSU**（需使用网盘内对应版本，均为最新稳定版）
- **注意**：作者不适配任何 beta 版管理器；其他第三方管理器需私聊提供安装包和 GitHub 仓库
- **下载**：动态未给直链，在网盘内取

### 24. TimerRoot Next（OPPO K12s，开源）★ 新
- **发布**：酷安 @华为解锁9008授权解账号（动态 75320407，2026-11-29），自称 2 改并已提交上游；原作者 @Lefteris
- **漏洞**：CVE-2026-98260
- **适配机型**：**OPPO K12s**（已实测）；实测步骤：装 KSU → 开 TimerRoot Next → 配对无线调试 → 输入配对码 → 一键 root → KSU 接管 → 观察 SELinux 宽容
- **下载链接**：
  - GitHub（开源）：https://github.com/laobinggunzhao-lab/TimerRoot-Next
  - 蓝奏云：https://wwaod.lanzouu.com/ig2OD4hmifgd

### 25. ExtractKit-53361（CVE-2026-53316，荣耀 MagicOS10）★ 新 · 待核实
- **发布**：酷安 @璃do（动态 75327021，2026-11-29）
- **漏洞**：沿用 @青木信史 发布的 **CVE-2026-53316**；⚠️ **矛盾点**：帖子正文写 `53316`，但 GitHub 仓库名为 `ExtractKit-53361`（数字颠倒），文档现有漏洞清单也没有该编号——来源仅酷安动态，**按「待核实」看待**
- **适配**：荣耀 **MagicOS10**；内核 panic 现象减少，可多次提权（不用失败一次重启才能再试）
- **适配内核**：需提供当前设备的 boot 固件包，可在软件内自行标定或联系作者适配
- **下载链接**：
  - 源码：https://github.com/Subtle-profound/ExtractKit-53361
  - 夸克：https://pan.quark.cn/s/62d4d7ac18dc

### 26. 彗星工作室提权工具（小米/红米 HyperOS，免费闭源）★ 新
- **发布**：酷安 @是小逆吖（动态 75319713，2026-11-28）
- **适配范围**：**小米、红米，澎湃 OS 3.0 → 4.0**（以 4.0 为主，少部分 3.0 机型支持）；其他品牌仅极小概率成功
- **性质**：完全免费闭源，团队迭代维护，**无付费售卖渠道**；官方声明抖音/B站/酷安为唯一发布平台，其余"官方版本/付费授权"均假冒
- **漏洞 / 内核**：动态未标注
- **下载链接**：官网 https://www.cometos.top （唯一官方渠道）

### 27. BakaSU_DFRoot_grass（小米手表 5 / Watch2Pro）★ 新
- **发布**：酷安 @BrotherFPV（动态 75321886，2026-11-28）
- **漏洞**：CVE-2026-43284（DirtyFrag），GPL-2.0
- **适配机型**：**小米手表 5 / 小米 Watch2Pro**（蓝牙/esim 的 **OS3.0.202** 上测试通过）
- **内核 / 架构**：64 位内核 + 32 位用户空间，**仅支持 armabi-v7a 模块**；只有 BakaSU 兼容性和稳定性良好，不建议换其他管理器
- **成功率**：作者自测约 **70%**；失败需重启手表重试
- **下载链接**：https://github.com/BrotherFPV/BakaSU_DFRoot_grass/releases （下载 `BakaSU_merged_m35.apk`，触发器及 ko 已内置）

### 28. 月虹提权助手（多方案聚合）★ 新 · 与工具6区分
- **发布**：酷安 @忍者_神龟（动态 75334343，2026-11-29）
- **定位**：内置多重提权方案的聚合助手——**Stellar、DirtyFrag、GhostLock、GhostKey、vivo/iQOO 有线提权**，适配 **5-6 系内核**
- **缺点**：部分冷门机型未适配（反馈者 vivopad3pro 需另寻工具）
- **注意**：与工具 6「月虹一键隐藏」（root 后隐藏模块）**不是同一个东西**——这个是提权助手
- **下载**：帖中"下载地址"未给出有效链接，需在酷安原帖/评论区取

### 29. Help Root v1.6.33（三计时模式，多机型）★ 新
- **发布**：酷安 @熊稿玩机带练（动态 75331745，2026-11-29）
- **定位**：多链路工具，v1.6.33 新增三个计时模式，用于 GhostLock 没匹配到 / 载荷池没对上 / DirtyFrag 没成的情况
- **三种计时模式**：
  - **GhostKey 计时**（主力）：自动校准再执行，无需自己找配置；**6.1 / 6.6 / 6.12** 内核，vivo、iQOO、小米、红米、一加可先试；需先连无线调试并授权，过程中重启正常，一次没成多试几次
  - **TimerRoot 计时**：按内核构建精确匹配，内置一批构建资产——**6.1.141 / 6.1.157 / 6.6.118 / 6.12.69**，Pixel、小米、红米、一加不少构建命中即可跑
  - **SamTimer 计时**（三星专用）：国行 Galaxy S24 已内置资产可直接试，其他三星陆续适配，其他品牌勿用
  - 老模式保留：GhostLock 按内核完整串精确匹配、载荷池按机型+内核匹配、DirtyFrag VR 兜底
- **安装**：主程序 + SukiSU 管理器两个包，无需装引擎；跑通后管理器接管，重启失效正常
- **下载**：https://api.xionggaoai.online/r/k01-40?c=ca （先保存再下载）

### 30. iQOO Neo8 DirtyFrag v1.0.19（单机型修复版）★ 新
- **发布**：酷安 @盛光华（动态 75325385，2026-11-29）
- **漏洞**：CVE-2026-43284（DirtyFrag 1.15 完整利用链，GPL-2.0）
- **适配机型**：**仅 iQOO Neo8（V2301A）已验证**；Android 16 / OriginOS 6；内核 **5.10.246-gki-g8c3d0d7851ff（必须逐字节一致）**；安全补丁 2026-08-01
- **支持管理器**：实测 **BakaSU v4.2.0-rc3、SukiSU Nova v3.0.0、YukiSU v1.9.0**；同机制支持 KernelSU / KernelSU Next / FinaSU（需自带 libksud.so）；KowSU 选 KernelSU 即可；APatch/Magisk 不支持
- **修复点**：原包 5 个硬伤（native 写死路径、ksud 拷错目录、缺 INTERNET 权限、缺 bootstrap、误判失败）全部修复；不内置第三方 ksud
- **下载**：动态称"看评论区"，未给直链；v1.0.19 约 5.4MB
- ⚠️ 内核对不上不要刷；OTA 更新内核后 vermagic 变化会失效

### 31. DirtyFrag for PD2338（iQOO/vivo PD2338 专用适配）★ 新
- **发布**：酷安 @谷歌服务重度依赖（动态 75327301，2026-11-29），用 AI 逆向适配 DirtyFrag
- **漏洞**：CVE-2026-43284（DirtyFrag），借鉴 @图灵和冯诺依曼老祖保佑我 的 DFRoot-PD2338
- **适配机型 / 内核**（三个版本均软重启正常）：
  - PD2338_A_14.0.17.2.W10.V000L1 → 内核 `5.15.137-gc870e76526d2-dirty`
  - PD2338_A_14.0.17.6.W10.V000L1 → 内核 `5.15.137-g7cb3e06b062c-dirty`
  - PD2338_A_15.1.14.7.W10.V000L1 → 内核 `5.15.178-gaacdc35637c4-dirty`
- **坑点**：蓝厂把内核版本里的 android13 字段抹掉导致 KMI 找不到，需手动指定 KMI；DirtyFrag 检测 /system/bin/su 会误判 KernelSU 未成功
- **下载链接**：
  - 开源（Gitee）：https://gitee.com/upwindtrail/dirty-frag-for-pd2338/
  - 123 云盘：https://1860683061.share.123pan.cn/123pan/904qvd-a2igd

---

## 三、机型 × 内核精确匹配清单（按机型/内核找工具）★ 新增

> 本章把散落在各工具条目里的「内核版本 → 适配机型」抽出来集中列出，方便按机型或内核串定位可用工具。**内核串必须逐字节一致**（`uname -r`），同一机型升级系统后可能失效。
> ⚠️ **未采纳来源**：@爱玩机的大峰 发布的「11.28 新增支持临时Root机型」清单有人反馈其为骗子，**未写入本文档**，请勿参考。

### 3.1 手雷 / DFRoot（DirtyFrag v1.17）按内核版本支持机型 ★ 完整清单

> 来源：酷安 @忍者_神龟（动态 75334282，2026-11-29）。**匹配规则：按内核完整版本号 `uname -r`，不是按机型**；同一台机器升级固件后可能就不匹配。
> DirtyFrag 从 1.10 起不再自带 ksud，必须装一个自带 `libksud.so` 的管理器：三星 → diabl0w 的 KernelSU（必须）；其他 → KernelSU / KernelSU-Next / KowSU / BakaSU 任选。流程：装管理器 → 打开 DirtyFrag → 选 SU Manager → 点 Run exploit。
> **不在名单里的机器不等于不能打**：DirtyFrag 按内核版本走通用模块，只要内核落在 5.10 / 5.15 / 6.1 / 6.6 / 6.12 / 6.18 档位都可试一次，看日志 SUCCESS 还是 patching failed。
> **下载页（本表全部机型通用）**：[DFRoot GitHub](https://github.com/diabl0w/DFRoot) · [GitCode 镜像](https://gitcode.com/gh_mirrors/df/DFRoot) · [DirtyFrag 源码](https://github.com/mitschud/dirtyfrag) · [DirtyFrag APK Releases](https://github.com/mitschud/dirtyfrag/releases) · [手机乐园](https://www.shouji.com.cn/down/1821893.html) · [3DM 手机频道](https://app.3dmgame.com/android/574162.html)。并非只有一加 15 可用。

| 内核族 | 内核串 | 适配机型 | 状态 |
|---|---|---|---|
| 6.18 | 6.18.21-android17-5-g7fcbffcad3e1 | Find X10 Pro Max | ✅ |
| 6.18 | 6.18.21-android17-5-gf957accaf563 | 一加 16 | ✅ |
| 6.12 | 6.12.69-android16-6-g242e1a07f878 | Find X9 / X9 Pro / X9 Pro 卫星通信 / X9s Pro / 一加 15 / 15T / Ace 6T / Ace 6 至尊 / Ace 7 / Ace 7 Pro / 真我 Neo8 / Find X9 Ultra / Find X9 Ultra 卫星 / 一加平板 3 Pro / OPPO Pad5 Pro / 真我 GT8 Pro / Find N6 / Find N6 卫星 | ✅ |
| 6.12 | 6.12.69-android16-6-g5fd39602326e | OPPO Find X10 | ✅ |
| 6.12 | 6.12.58-android16-6-g7704a1ae279b | Find X9 Ultra | ✅ |
| 6.12 | 6.12.58-android16-6-o-g96c5b8ea00fb | Reno11 | ✅ |
| 6.12 | 6.12.38-android16-5-g844001fb8721 | 一加 Ace 6T | ✅ |
| 6.12 | 6.12.23-android16-5-g82efd98459a2 | Find X9 | ✅ |
| 6.12 | 6.12.23-android16-5-gb2a876903b49 | 一加 15 / 真我 GT8 Pro | ✅ |
| 6.12 | 6.12.23-android16-5-g41f4cb1fa7c7 | vivo V2505A | ⚠️ 未验证 |
| 6.6 | 6.6.127-android15-8-g24b70dd1cb81 | iQOO 13 | ✅ |
| 6.6 | 6.6.118-android15-8-g0908354dac1b | 红米 K90 至尊版 | ✅ |
| 6.6 | 6.6.118-android15-8-g2e6b9c3812c5 | Find N5 | ✅ |
| 6.6 | 6.6.118-android15-8-g5c377233d0f1 | Reno16 | ✅ |
| 6.6 | 6.6.118-android15-8-g93e223c276e7 | OPPO K15 Pro / K15 Pro+ / 真我 GT8 / Find X8 Ultra | ✅ |
| 6.6 | 6.6.118-android15-8-g9bc34d5b0c79 | Find X8 Ultra 卫星 / Find X8 Ultra / 真我 GT7 Pro / GT7 / GT8 / Find X8s / X8s+ / 一加 Ace 6 / 13T / Turbo 6 / OPPO Reno14 Pro / Reno15 / Reno15 Pro / 真我 GT7 Pro 竞速版 | ✅ |
| 6.6 | 6.6.118-android15-8-gc4127a25dcf3 | Find X8 / X8 Pro / Find N5 / OPPO Pad4 Pro / Find N5 卫星 | ✅ |
| 6.6 | 6.6.118-android15-8-ge58033dc8ea6 | 真我 Neo7 SE / GT7 | ✅ |
| 6.6 | 6.6.118-android15-8-gebdfad32d749 | Find X8 | ✅ |
| 6.6 | 6.6.30-android15-8-g013ec21bba94 | OPPO Find X8 Ultra | ✅ |
| 6.1 | 6.1.118-android14-11-o-g7c8a9abc533f | 真我 GT6 | ✅ |
| 6.1 | 6.1.157-android14-11-o-g78ff3c4bea38 | OPPO Find X7 Ultra | ✅ |
| 6.1 | 6.1.157-android14-11-o-g2d576b643492 | OPPO Find X7 | ✅ |
| 6.1 | 6.1.157-android14-11-o-ge6e1b4945763 | 一加 12 | ✅ |
| 6.1 | 6.1.157-android14-11-g2b8d37d00a12-mi | Xiaomi 14 Ultra | ✅ |
| 6.1 | 6.1.157-android14-11-o-g00d81d97d759 | **一加 Ace 3 Pro** / 一加 Turbo 6V | ✅ |
| 6.1 | 6.1.157-android14-11-o-g03630fcb5349 | OPPO Reno14 | ✅ |
| 6.1 | 6.1.157-android14-11-o-g7335883bfebb | 真我 Neo7 | ✅ |
| 6.1 | 6.1.157-android14-11-o-g7cdd565ce1ed | 一加 Ace 5 | ✅ |
| 6.1 | 6.1.157-android14-11-o-g80a775ace889 | Pad3 | ✅ |
| 6.1 | 6.1.157-android14-11-o-ga05da223fb30 | 一加 Ace 5 竞速版 | ✅ |
| 6.1 | 6.1.157-android14-11-o-ga43993466696 | 真我 Neo7 | ✅ |
| 6.1 | 6.1.157-android14-11-o-ga55e23467c6c | 一加平板 | ✅ |
| 6.1 | 6.1.157-android14-11-o-ga8ed1c96e9fd | OPPO Find X7 | ✅ |
| 6.1 | 6.1.157-android14-11-o-gb95c4abd149a | OPPO K15 | ✅ |
| 6.1 | 6.1.157-android14-11-o-gc2dad16af736 | Reno13 | ✅ |
| 6.1 | 6.1.157-android14-11-o-gfcd73737b4c7 | 真我 Neo7 Turbo | ✅ |
| 6.1 | 6.1.145-android14-11-maybe-dirty | iQOO 12 Pro | ✅ |
| 6.1 | 6.1.145-android14-11-maybe-dirty | iQOO Neo 10 / Neo10 / Neo 10 Pro | ✅ |
| 6.1 | 6.1.141-android14-11-o-g41d58e50fc53 | 一加 Ace 5 | ✅ |
| 6.1 | 6.1.141-android14-11-o-g5cdab3b518c1 | 一加平板 Pro | ✅ |
| 6.1 | 6.1.141-android14-11-o-g659d588fa0da | 一加 12 | ✅ |
| 6.1 | 6.1.141-android14-11-o-g6ed3e67335d5 | realme GT5 Pro | ✅ |
| 6.1 | 6.1.141-android14-11-o-g7598c3221214 | 一加 Ace 5 | ✅ |
| 6.1 | 6.1.141-android14-11-o-gb6893081c037 | OPPO Find X7 Ultra / 卫星通信版 | ✅ |
| 6.1 | 6.1.128-android14-11-o-g59616d1f5b4b | Find X7 | ✅ |
| 6.1 | 6.1.118-android14-11-o-g06ac81e30674 | 一加 12 | ✅ |
| 6.1 | 6.1.75-android14-11-o-g47c8194d882f | 真我 GT6 | ✅ |
| 5.15 | 5.15.197-android13-8-o-01214-gbee5b6ef6244 | 按内核版本匹配（不绑机型） | ✅ |
| 5.15 | 5.15.197-android13-8-o-g00d4e8e246c3 | 按内核版本匹配（不绑机型） | ✅ |
| 5.15 | 5.15.180-android13-8-o-01179-g408877dae2c9 | Find N3 | ✅ |

**已知坑**：① OPPO / 一加部分内核移除 `oplus_security_guard` 会触发厂商防篡改，跑完黑屏重启；② 内核 6.1 有些机器补丁被移植，会 patching failed；③ 模块 + 开机自启同时开会开机循环，按住音量下进安全模式抢救。

### 3.2 AAA-临时ROOT：内核尾号 → 机型（精确匹配）

| 内核 | 构建尾号 | 适配机型 |
|---|---|---|
| 6.6.127 / Android15 | 3666、7879、7946 | vivo X200 Ultra（PD2454）、vivo V2405A（PD2405） |
| 6.6.118 / Android15 | 9655、3337、7473 | PKJ110、PKH110、一加平板系列 |
| 6.12.23 / Android16 | 8634 | vivo V2505A |
| 6.12.38 / Android16 | 2068 | PLR110 |
| 6.12.58 / Android16 | 3644、7229、7742、9896 | PLZ110、vivo V2505A（OS6/OS7） |
| 6.12.69 / Android16 | 5446、2235、9445 | 欧加系 6.12.69 机型 |
| 6.18.21 / Android17 | 8958、3930、5092、6176、3812 | 欧加系（OPPO / 一加 / realme） |
| 43284 兜底 | KMI 匹配 | android13-5.10 / 5.15、android14-5.15 / 6.1、android15-6.6、android16-6.12、android17-6.18 |

### 3.3 特定机型专用工具速查（按机型找工具）

| 机型 / 设备 | 可用工具 | 内核 / 版本要求 | 下载 |
|---|---|---|---|
| vivo X200s / X200 / X200PM | 山茶yu 新版（工具22） | 6.6.127 尾号 3666 | 123云盘（白名单制） |
| vivo / iQOO Pad5 Pro | 绿手雷（工具21） | 橘子7，需 Shizuku | 123云盘 |
| vivo X200 Ultra / V2405A / V2505A / PLZ110 / PLR110 / 欧加系 | AAA-临时ROOT（工具20） | 按上表尾号精确匹配 | 夸克 + 百度 |
| 小米 18 Fold / 平板 9 Pro Max | lhasa31 1.37（工具23） | 未标注 | 网盘内 |
| 小米 / 红米 HyperOS 3.0→4.0 | 彗星工作室（工具26） | 以 4.0 为主 | cometos.top |
| 小米手表 5 / Watch2Pro | BakaSU_DFRoot_grass（工具27） | 蓝牙/esim OS3.0.202，armabi-v7a | GitHub |
| iQOO Neo8（V2301A） | DirtyFrag v1.0.19（工具30） | 5.10.246-gki-g8c3d0d7851ff 逐字节一致 | 看评论区 |
| PD2338（OriginOS4/5） | DirtyFrag for PD2338（工具31） | 5.15.137 / 5.15.178（三个构建） | Gitee + 123云盘 |
| OPPO K12s | TimerRoot Next（工具24） | 未标注 | GitHub + 蓝奏 |
| 荣耀 MagicOS10 | ExtractKit-53361（工具25） | 需提供 boot 适配 | 夸克 + GitHub |
| Pixel / 小米 / 红米 / 一加（6.1/6.6/6.12） | Help Root 三计时（工具29） | 6.1.141/157、6.6.118、6.12.69 等 | api.xionggaoai.online |
| 国行 Galaxy S24 | Help Root SamTimer（工具29）/ RootMyS24（工具10） | 6.1.162（98260） | 见工具条目 |
| 一加 Ace 3 Pro（6.1.157 尾号 d759） | DirtyFrag v1.17（见 3.1）、GhostLock（工具8） | 6.1.157-android14-11-o-g00d81d97d759 | 见工具条目 |
| 5-6 系内核多机型（冷门机型部分不支持） | 月虹提权助手（工具28） | 5/6 系 | 原帖/评论区 |
| 全机型（按内核选工具） | 轮椅聚合器（工具19） | 取决于内嵌工具，4.19 除外 | 主页组织/QQ群 |

---

## 四、成功案例（机型 / 内核 / 方法）

### 案例 1：iQOO Neo9 Pro — CVE-2026-43499
- **机型**：iQOO Neo9 Pro
- **作者**：王小勘0716
- **内核 / Bootloader**：**6.1.145**，BL **3.1.45**
- **方法**（作者原话要点）：
  - 用 `boot.img` 生成 profile（工具 `img2profile` / `lsprivilege-extract`）
  - 标记含义：**`1` = profile 由 img 生成**；**`4` = 漏洞是 43499**
  - 设备出厂无补丁即成立
- **工具链**：与本项目 LSPrivilege 同一套（`lsprivilege-extract.exe` + profile + 43499 exploit）
- **价值**：**直接印证** 43499 在 6.1.145 上有酷安成品，且用的就是我们那套工具
- 定位：酷安话题 `#临时root免刷BL锁` → 评论 王小勘0716

### 案例 2：iQOO Z11 Turbo / 骁龙多机型 — 43499 教程（酷安最活跃）
- **主要作者 / 答疑人**：**s4h123**（酷安 Lv8，几乎每条评论都回，是这套 43499 教程的主推手）
- **原帖作者**：天烬（iQOO Z11 Turbo），标签 `#临时root免刷BL锁#`
- **工具版本**：**V4.1 Flash**（s4h123 提到「V4.1 Flash，但打还是思考考究」）
- **下载**：**蓝奏盘**（评论区「蓝奏盘送」，发「君君链接」）
- **已验证机型**：
  - iQOO Z11 Turbo（天烬，容器 4.6.2 / KernelSU）
  - iQOO Neo9 Pro（王小勘0716，6.1.145 / BL 3.1.45）
  - 骁龙版多机（s4h123「【实测】骁龙版↑帖子↑成功」）
- **实操细节（评论区实测反馈）**：
  - **耗时 60–80 分钟**跑一次（伟哥7「80分钟太长」→ s4h123 改进后「60-80分钟就跑好」）
  - s4h123：**「体会到 AI 的强大了，dshelp（DeepSeek）从写代码到提取 root 用时 80 分钟，花费不到 1 块钱，在本机 root 桥接环境下做的」** #DeepSeek#
  - **依赖 GitHub 下载会超时**（六月微风「下载安装环境联网卡住」→ s4h123「还是要 github 但超时的话中间断了好几次」）；改进后有离线环境「Token 超时一个 APK 几分钟跑出来」
  - **有数据损坏风险**：s4h123「过程中会有数据模型损坏的风险，定期清数据，建议备份好」
  - 原理疑问：飞机专题「用的啥原理」；Dznml「可以」
  - 教程获取：御坂祈雨「破甲可以试一下」/「这软件在哪下载」→ s4h123「酷安发教程，直接在 deepseek 找教程」
- **截图证据**：KernelSU 容器 4.6.2、System compromised、反 root 检测项 `me.weishu.kernelsu...window.hook`
- 定位：酷安话题 `#临时root免刷BL锁` / `#天玑骁龙root` → 帖子 天烬 + 评论区 s4h123

### 案例 3：天玑临时 root 话题（107 讨论，最活跃话题）
- **入口**：酷安搜索「天玑root」→ 话题「天玑临时root」（107 讨论 / 9220 浏览）
- **子话题关联**：`#天玑临时root#`、`#天玑骁龙root#`（9 条）
- **关联应用**：**天玑Root**（作者 搞机不腻，"分享与交流搭载联发科天玑处理器的设备 root 相关技术、方法与经验"）

**已读案例：**
1. **你都拆了**（**OnePlus Ace 5**，Android 16）："#天玑临时root# 还是挺有意思的"。截图为 **aShell You**（Shizuku 终端 App），底部命令 `/sdcard/sh/data/local/tmp/su`。说明一加 Ace 5（天玑）走 Shizuku + su 提权。
2. **呀拉索**（**iQOO NEO11 星铁版**，15 小时前）："**提权工具适配设备列表**" —— 列出一大批 iQOO 机型：
   - iQOO 数字系列：**iQOO 16、iQOO 15 Ultra、iQOO 15、iQOO 13、iQOO 12 Pro、iQOO 12、iQOO 11S、iQOO 11 Pro、iQOO 11、iQOO 10 Pro、iQOO 10、iQOO 9 Pro、iQOO 9、iQOO 8 Pro、iQOO 8、iQOO 7、iQOO 5 Pro、iQOO 5、iQOO 3、iQOO Pro**
   - **iQOO Neo 系列列表**（标题，全文待采）
   - 价值：这是一份 **iQOO 提权工具的官方适配清单**，覆盖面极广，说明 iQOO 全系基本都有临时 root 方案
- 待采：呀拉索"提权工具适配设备列表"全文、iQOO Neo 系列明细

### 案例 4：整理文档线索（待展开）
- **作者**：唐杂丘（主页标签已打开）
- **内容**：「分享文档：整理比较系统级挖洞开启手机 root App，请查看更多」
- **价值**：一份「系统级挖洞 → root」的整理文档，需点进去读全文和链接
- 状态：**待展开**

### 案例 5：一加 Ace 3 Pro — GhostLock 绕过内核检测（★ 用户同机型）
- **机型**：一加 Ace 3 Pro（与本机同型号）
- **作者**：岚王
- **工具**：GhostLock（内核层检测绕过 + 漏洞提权，支持 KernelSU / APatch）
- **能力**：自动识别芯片/内核、自定义 CPU 核心组、导入配置文件、解析包链接/本地镜像加载配置、强制攻击测试、导出 debug 日志、安全模式禁用所有模块、Shizuku 执行
- **下载链接**：夸克盘 https://pan.quark.cn/s/5f4034445982
- **定位**：酷安动态 75313589「GhostLock！绕过内核检测！漏洞提权root神器」，2026-11-28（全站扫描新增）
- ⚠️ 帖子为资源分享+免责声明模板，非作者亲测帖，按同机型资源收录、实操前务必备份

---

## 五、补充采集（最近一个月：2026-11-08 至今，新接口）

> **采集方式**：酷安桌面客户端本地 REST 接口（`http://127.0.0.1:51168`），话题「临时root免解BL锁」分 6 页共 150+ 条动态，按 `dateline` 时间筛出近一个月候选，剔除纯求助（无成功操作/无下载链接）、聊天卖包（"包教包会/来找我"类）、骗子警告类，仅保留以下 4 条符合要求的案例/工具发布（均带下载链接或源码链接、支持特定机型）。
> **采集日期**：2026-11-28 14:02

### 补充案例总表

| # | 工具/案例 | 漏洞/漏洞方向 | 手机型号 | 版本/内核信息 | 下载/资源链接 | 动态ID |
|---|---|---|---|---|---|---|
| 1 | 11.28 日新增可临时root机型（机型清单更新） | 未在动态标注 | 覆盖 iQOO 数字旗舰/Neo 性能/Z 系列、vivo 全系、小米/红米、OPPO/一加/真我、红魔/联想/三星/摩托罗拉/华硕/Nothing/Infinix/荣耀 全系列（含小米17T 等新机型） | 未在动态标注具体内核版本 | UC 盘 `https://drive.uc.cn/s/9e39cbf129454?public=1` | 75317690 |
| 2 | 临时root 全量包 资源总览（iQOO 全机型资源合集） | 含 43499（iQOO12 CVE-2026-43499 提权包）等多机型方案 | 覆盖欧加（一加/真我）、小米/红米、iQOO/vivo 多阵营机型 | 含 iQOO12 CVE-2026-43499 提权包、潘多拉内核等 | 内容为网盘/QQ群资源汇总（无单一直链，见动态正文） | 75314935 |
| 3 | realme GT 大师版成功越狱（SukiSU 内核模块方案） | 内核提权 + 内核模块（非公开 CVE 号） | realme GT 大师版（RMX3361） | 系统 Android 13 / API 33，版本 RMX3361_13.1.0.161(CN01)，内核 5.4.254-qgki-gbc9e50096f48 | GitHub 源码 `https://github.com/cwlcwx123/sukisu-rmx3361-lkm` | 75313543 |
| 4 | 11.28 最新密钥/密钥库（一加 Ace 5 Pro 相关 KernelSU 方案） | KernelSU 密钥（RKP/BASIC/DEVICE/STRONG INTEGRITY） | 一加 Ace 5 Pro | 未在动态标注内核版本 | `http://tonghuaziyuanfenxiang.wbuild.top/`（密钥资源站） | 75313042 |

### 补充案例详情

#### 1. 11.28 日新增可临时root机型（机型清单更新）
- **发布用户**：彦文掏nb666；**动态ID**：75317690
- **定位**：新增机型临时root清单更新，覆盖全品牌机型（含 11.28 新增的小米17T 等）。
- **支持机型**（按品牌分类）：
  - iQOO 数字旗舰：iQOO16、iQOO15T、iQOO15 Ultra、iQOO15、iQOO13、iQOO12 Pro、iQOO12、iQOO11S、iQOO11Pro、iQOO11、iQOO10 Pro、iQOO10、iQOO9Pro、iQOO9、iQOO8Pro、iQOO8、iQOO7、iQOO5Pro、iQOO5、iQOO3、iQOO Pro
  - iQOO Neo 性能系列：iQOO Neo12、iQOO Neo11 至尊版、iQOO Neo11、iQOO Neo10 Pro+、iQOO Neo10 Pro、iQOO Neo10、iQOO Neo9S Pro+、iQOO Neo9S Pro、iQOO Neo9 Pro、iQOO Neo9、iQOO Neo8Pro 等
  - iQOO Z 系列：iQOO Z11 Turbo、iQOO Z11、iQOO Z11x、iQOO Z10 Turbo+、iQOO Z10 Turbo Pro、iQOO Z10 Turbo、iQOO Z10x、iQOO Z9 Turbo+、iQOO Z9 Turbo、iQOO Z9 等
  - vivo 全系：X300u 定制版、X300 Pro、X300、X200 Ultra、X200S、X200 Pro mini/Pro、X200、X100 Ultra、X100s Pro/s、X100 Pro、X100、X Fold5、X Fold3 Pro、X Fold+、X Flip、S50 Pro mini、S30 Pro mini、S30、S20 Pro、S20、S19 Pro、S16 Pro、Y500、Y300 Pro+/Pro/Y300 等
  - 小米/红米：小米 18 Pro Max/17 Ultra/17 Pro/17/17T、15S Pro、15 Pro、15、14 Pro、14、13U/13/13T、MIX Fold4/Flip、Civi5 Pro、Turbo5 Max/5、平板8 Pro/8、7 Ultra、7S Pro、6S Pro、pad9PM、18fold；红米 K90 Pro Max/Ultra、K80 Ultra/Pro、K70U、K70、K60 Pro/Pro、K50U/K50、Turbo5 Max、Turbo4、Note15 4G/Pro+/Pro、Note13 Pro、Note12 Turbo、Note14 Pro+、Note14 5G 等
  - OPPO/一加/真我：OPPO Find X9 Pro/X9/X8s/X8 Ultra/X8 Pro/X8/X7 Ultra/X6 Pro/Find N5、Pad 5/4 Pro/3 Pro、Reno15c/15/14/13/11 Pro/11/10 Pro 5G/9 Pro+、K13 TP；一加 ACE6 至尊/ACE6T/ACE6/ACE5 至尊/ACE5 Pro/ACE5、15T/15/14/13T/13/12、ACE 3 Pro/ACE3/ACE2、平板 Pro、Pad2 Pro；真我 GT8 Pro/GT8/GT7 Pro/GT7/GT6、GT Neo6、Neo7 SE/Neo7/Neo8、GT Neo5 240W 等
  - 红魔/联想/三星/其他：红魔 11 Pro+/Air/Pro/10 Pro/10S Pro、电竞平板5 Pro/3 Pro；联想拯救者平板 Gen5、Y700 无极/五代/四代/三代/二代、小新 Pad Pro 12.7、Yoga Tab Plus；Galaxy Z Fold 7、S25 Ultra/+/S25/S25 Edge、S24 Ultra/+、S24、S23 Ultra、Z Flip7、A56 5G、A36 5G；摩托罗拉 Razr Fold/60 Ultra/50 Ultra/Razr+ 2024/Edge 60 Pro；华硕 Zenfone 12/11 Ultra、ROG Phone 9；Nothing Phone 3/3a；Infinix GT30 Pro/GT30/Note 50s 5G；荣耀 WIN RT/WIN/Magic8 Pro/Magic8/Magic7 Pro/Magic7/GT Pro/Magic V5/荣耀500 Pro/MagicPad3 Pro 13.3/X80 Pro/X70/X50/90 等
- **下载链接**：UC 盘 `https://drive.uc.cn/s/9e39cbf129454?public=1`（动态正文提供）

#### 2. 临时root 全量包 资源总览（iQOO 全机型资源合集）
- **发布用户**：奇遇Ovo；**动态ID**：75314935
- **定位**：iQOO Root 资源总览（最新更新置顶，按时间倒序），收录各品牌机型提权方案、解锁工具、性能调度与系统模块合集，分四类：机型解锁与临时提权方案、电脑端刷机/提权工具合集、KernelSU/隐藏与环境修复、性能调度与系统优化模块。
- **涉及机型/方案**（覆盖多阵营）：
  - 欧加阵营：一加 15/15T/Pad3 Pro/真我GT8 Pro 一键解BL；Ace6T/Ace5至尊/K80至尊/K70至尊/K60至尊/OPL 通用临时提权；小米/红米8 Gen2 临时Root脚本、一加13T临时Root、Ace5至尊回锁方案
  - 小米/红米：莫离然然搞机工具箱v4.7.5（2026.3.17版）、K100 Pro Max专用、K90 Max、K80、小米18 Fold、红米8 Gen2、小米一键解锁工具、G2引导文件（铠侠芯片禁用）
  - iQOO/vivo：橘子7/6、iQOO X10、Neo8/9S Pro+/10/10 Pro、Z10 Turbo Pro/Z11t、vivo X100、su权限修复脚本、蓝厂8E专用包、iQOO13/Neo10 Pro+/Neo11/Z10 Turbo+/iQOO12/X200/Pad5 Pro preload.so提权库
  - 其他：荣耀KSU提权包、荣耀90系列、天玑全平台BL解锁方案、联想Y700四代9008引导文件
- **收录工具清单**（动态正文收录，网盘/群内获取，无单一直链）：
  - 机型解锁与提权工具：莫离然然搞机工具箱v4.7.5（2026.3.17版）、K100 Pro Max专用工具包、K90 Max提权安装包、K80临时Root包、小米18 Fold提权工具、橘子7/6临时Root压缩包、iQOO X10临时Root（boot镜像+提权辅助APP+KernelSU管理器）、iQOO Neo8/9S Pro+/10/10 Pro临时Root、iQOO Z10 Turbo Pro/Z11t提权、vivo X100临时Root、vivo/iQOO su权限修复脚本、vivo一键越狱工具、蓝厂8E专用包、荣耀KSU提权安装包、荣耀90系列Root压缩包、天玑全平台BL解锁方案、MTK专业解锁工具、MTK离线提权工具、联想Y700四代9008引导文件、联想线刷包查询工具
  - 电脑端刷机/提权工具：小小阳刷机工具包、Im-flashtool、紫罗兰工具箱、一加全能工具箱、小陈刷机工具、天机六月工具箱、叶子刷机工具箱、高通工具箱、All-FlashTool、mtkClient、MTK_Client联发科专业工具、NEBUMTK_OFFLINE、RMFlashTool、可怜的tony箱、NekoTool、MY工具箱、QNtool2、XiaoChenTool、TMFX_Client、NDP472、NeatDM、欧加8E熔断引导文件、欧加真熔断识别助手、欧加智能线刷工具、欧加奇美拉工具箱
  - 驱动与环境：一键安装驱动包、platform-tools最新Windows版、NDM多线程下载器、多线程下载器
  - 高通平台专用：8 Gen3熔断后9008引导、8 Gen3熔断免授权方案、8gen3解锁文件、8 Pro超频工具（含超频bin文件）、骁龙8 Gen3线程优化、mir_naouth_firehose_8gen3.melf引导、Y700四代.melf引导、8g3熔断后9008引导
  - 其他辅助工具：宇库检测、绕社区限制工具、免授权引导收集包、临时iQOO工具箱、刷机匣、RomLinkRetrievalTool、Xiaomi14 Ultra工程小包、ToDesk远程工
  - KernelSU/隐藏与环境修复工具：KernelSU面具管理器、Shizuku-NEXT V1.4Beta、GhostLock提权辅助APP、越狱成功断网恢复模块、隐藏越狱模式模块、临时Root一键隐藏、月虹一键隐藏模块、修复Root实权脚本、preload.so提权库合集（含vivo系、小米系全机型目录与压缩包）、伪装机型模块、防设备标记模块、临时Root一键隐藏
  - 性能调度与系统优化工具：Scene性能调度APP、去温控正式版、骁龙8 Gen3线程优化包、IMS_VAROS_R25调度包、平板环境优化包、mountify挂载模块、线程优化脚本、调度优化包、iQOO极限性能调度、神秘魔法调优包、手机管家17.5.0、工程模式16.0.0、OFreezer冻结设置v1.0.1、跳转钱包简化页面脚本、清理ColorOS满血核心残留并恢复默认脚本、跳转深度保养脚本、一加平板2 Pro音频优化、CPU110/GPU115温度墙修改、一加15全局165Hz高刷、Ace5 Pro触控优化、欧加真墓碑增强（3.0/4.0）、欧加真马达振动增强、内存泄漏修复、OPPO特性补全、OPLUS亮度增强、ColorOS触控采样率优化、jamesdsp音效、Extreme_GT去温控、CoreGate省电模块、日用限频版/非限频版云控修改包、恢复OiFace属性值脚本、移除禁用项脚本、恢复horae进程脚本、调度模块残留清理卸载包
  - 自用应用与美化工具：欧加网络助手、星流_AstraFlow、冰环、WeKit_git、WeType美化、TAssistant、Salt Player播放器、OShin、Root Activity Launcher、ColorOS Live Lyrics Bridge、MT管理器、OPCameraPro、LuckyTool、ZhangSystemHook、InstallerX Revived、HookNext、酷安净化、抖音一键优化脚本、Miss自动答题、LauSo、MapAdKiller广告屏蔽、BlockDirs、LotusX、Bilibili_Innocent_Lab、BetterHeybox、ColorOS图标包、LSP美化资源、ColorOS通知图标增强
  - 其他收录：全机型官方ROM下载库、手机全量固件包下载渠道、preload.so独立文件包、Z10tb.so、temp_extract_preload.so临时提取库、iQOO12 CVE-2026-43499漏洞提权包、强开原子工作台应用、网盘加速器、内核刷写器、OTG线刷工具、内核提权包（潘多拉内核）、隐藏应用工具、元模块合集、兰台奇美拉、欧加支持快捷方式、强力BL工具、欧加散包下载链接说明、六月解锁tool、连连Link、火线安全软件、mtk_v5.rar
- **下载方式**：动态为网盘/QQ群资源汇总，具体文件需按动态指引在网盘/群内获取，无单一直链
- **动态ID**：75314935

#### 3. realme GT 大师版成功越狱（SukiSU 内核模块方案）
- **发布用户**：是小依吖；**动态ID**：75313543
- **定位**：真我GT大师版（RMX3361）BL 锁、flash.locked=1、verifiedbootstate=green 场景的成功 root 方案，用内核提权把 SukiSU 内核模块 insmod 进内核实现 root，源码开源。
- **支持机型**：realme GT 大师版（RMX3361）
- **版本/内核信息**：
  - 系统：Android 13 / API 33，版本 RMX3361_13.1.0.161(CN01)
  - 内核：5.4.254-qgki-gbc9e50096f48
- **方法要点**：BL 锁不可动 boot.img → 走内核提权 + 内核模块方案；核心用 register_kprobe() 泄漏/解引用内核指针稳定返回 -EFAULT，加地址空间/syscallno 校验后内核继续执行原 syscall 实现 root；out-of-tree 编译不改内核树，不执行 ksud post-fs-data（该内核会挂死复位）。
- **文件大小/其它**：SukiSU 管理器版本 35100-6
- **下载链接**：GitHub 源码 `https://github.com/cwlcwx123/sukisu-rmx3361-lkm`

#### 4. 11.28 最新密钥/密钥库（一加 Ace 5 Pro 相关 KernelSU 方案）
- **发布用户**：格林童话OvO；**动态ID**：75313042
- **定位**：11 月 28 最新密钥资源发布，提供 KernelSU 密钥（RKP-key、BASIC_INTEGRITY、DEVICE_INTEGRITY、STRONG_INTEGRITY 均校验通过），配合一加 Ace 5 Pro 等机型 KernelSU 临时root方案。
- **支持机型**：一加 Ace 5 Pro（机型详情见动态，密钥可对应一加 KernelSU 系列机型）
- **下载链接**：密钥资源站 `http://tonghuaziyuanfenxiang.wbuild.top/`
- **动态ID**：75313042

## 六、适配记录补充（2026-11-29 第四次采集）
针对「有详细适配记录的工具不多」的问题，本次按工具名逐个搜索酷安动态（10 组关键词，去重 255 条），重点抓取带「机型 + 内核版本 + 验证结果」三要素的记录。来源动态定位方式同前：搜索关键词 + 作者名。


### 6.1 新发现工具速览（10 个）
以下工具在本汇总前几章未收录或无适配记录，本次补充：

| 工具 | 适配对象 | 漏洞/链路 | 要点 | 作者 | 获取 |
| --- | --- | --- | --- | --- | --- |
| **DashRoot** | 联想拯救者 Y700 四代专用 | 持久 KernelSU（两阶段，非临时） | 锁 BL 不清数据，AVB 设备端重签 | EternalDash（恒定破折号） | GitHub 开源，GPL-3.0 |
| **iQOO Neo8 专用 DirtyFrag 修复版 v1.0.19** | iQOO Neo8（V2301A） | CVE-2026-43284 内核级临时 root | 修复原包 5 处硬伤，DirtyFrag 1.15 利用链 | 盛光华 | 评论区取包 |
| **幽影**（月虹/GhostLock/KsuRoot 新增机型包） | POCO X6 Pro / 荣耀 Magic V5 / Infinix GT 30 / Moto Razr 60 Ultra / Razr Fold / Legion Y700 Wuji | 多链 | 2026-09-24 发布 | RS鹤辞 | 见动态 |
| **KsuRoot 三星包** | 三星 S25 全系 / S24 / S23U / A56 / A36 等 | CVE-2026-43499 | 按机型列内核版本映射 | RS鹤辞（同帖） | 见动态 |
| **KsuRoot + GhostLock 免 ADB 版** | 一加13（仅 ColorOS） | CVE-2026-43499 | momo12166 无 ADB/Shizuku 方案，破解旧付费版 | 礼貌的Lim | 评论区 |
| **GhostLock 一键 KernelSU 3.0** | iQOO Neo10 Pro+ 等多机型 | CVE-2026-43499 | 设备端解析 boot.img 自动算偏移生成载荷 | 韩某爱上厕所 | 见动态 |
| **99491 魅族链脚本** | vivo X Fold3 Pro | CVE-2026-99491 | 比 98260 稳定，5 跑 1 重启，约 15 秒提权 | FuXiangA | 进组织免费 |
| **KMRoot / OpenWindow / 原神提权** | ColorOS17 / ColorOS15&16 | — | 回作资源帖按系统版本分类 | 回作 | 网盘总资源 |
| **Stellar 引擎** | 月虹提权助手内置引擎 | — | 云端按内核下发 preload.so | 月虹yh | 月虹内 |

另外确认几条机型适配结论：Shark 2.0（Smartisan_Apple，一加16）新增 6.18.21 内核 Droidspaces 支持、越狱压缩至 5 秒内、失败免重启可重试、已开源；OPPO Find X9 Pro 用户（回作）实测整理 ColorOS15&16 用 GhostLock / 手雷 / 原神 / 月虹，ColorOS17 用 GhostKey / KMRoot / TimerRoot / OpenWindow / Shark。


### 6.2 已验证适配记录明细（17 条）
带「机型 + 内核串 + 验证结果」的已验证 / 明确映射记录：

| 工具 | 机型 | 型号/代号 | 系统 | 内核（uname -r） | 验证状态 | 来源作者 |
| --- | --- | --- | --- | --- | --- | --- |
| iQOO Neo8 专用 DirtyFrag v1.0.19 | iQOO Neo8 | V2301A | Android 16 / OriginOS 6 | `5.10.246-gki-g8c3d0d7851ff` | **已验证**（内核必须逐字节一致，补丁 2026-08-01） | 盛光华 |
| DashRoot | 联想拯救者 Y700 四代 | TB322FC | ZUXOS 1.5.10.183 ~ .358（Android 16） | 内核指纹门禁自动核验 | **已实机验证 .183 / .259 / .358**，其余版本自动拦截 | EternalDash |
| DirtyFrag（@啊机机 修改版） | vivo X Flip | — | OriginOS 3 | `5.10.233` | **成功**（2026-10-17 实测，KSU 管理器） | 辞娍 |
| CVE-2026-98260 自写脚本 | vivo X Fold3 Pro | — | — | — | **跑通**：5 次成功 1 次重启，约 15 秒提权，99491 比 98260 稳定 | FuXiangA |
| 98260 完整重推导流程 | OPPO Find X7 Ultra | PHY110 | Android 17 / SDK 37 / 补丁 2026-10-01 | `6.1.157-android14-11-o-g78ff3c4bea38` | **稳定 uid=0**（6.1.141 方案失效后重做，kallsyms→call site→slabinfo 全流程成文） | 三难三难 |
| GhostLock 一键 KSU 3.0 | 多机型（rt_mutex + pipe_buffer 链） | — | — | `6.6 / 6.12 两系验证，6.7~6.11 同理` | **已验证**；低于 6.6 需 Shizuku 授权 | 韩某爱上厕所 |
| GhostLock 一键 KSU（免 ADB 版） | 一加13 系 ColorOS | — | ColorOS | `6.6.89 / 6.12.23 / 6.6.102 / 6.6.118 / 6.6.77` | 版本表明确，自测为主 | momo12166 / 礼貌的Lim |
| KsuRoot（免 ADB 版） | 一加13 系 ColorOS | — | ColorOS boot`15.0.0 / 16.0.0~16.0.9` | — | 版本表明确，自测为主 | momo12166 / 礼貌的Lim |
| 幽影（月虹/GhostLock/KsuRoot） | POCO X6 Pro | — | — | `6.1.115 / 6.1.138` | 官方新增机型 | RS鹤辞 |
| 幽影（月虹/GhostLock/KsuRoot） | 荣耀 Magic V5 | — | — | `6.6.89` | 官方新增机型 | RS鹤辞 |
| 幽影（月虹/GhostLock/KsuRoot） | Infinix GT 30 | X6876 | — | `6.1.145` | 官方新增机型 | RS鹤辞 |
| 幽影（月虹/GhostLock/KsuRoot） | Moto Razr 60 Ultra / Razr Fold | — | — | `6.6.118 / 6.12.38` | 官方新增机型 | RS鹤辞 |
| 幽影（月虹/GhostLock/KsuRoot） | 联想 Legion Y700 Wuji | — | — | `6.12.38` | 官方新增机型 | RS鹤辞 |
| KsuRoot 三星包 | Galaxy S25 全系 / Z Fold 7 | S93x / F966 系列 | — | `6.6.98` | 机型-内核映射明确 | RS鹤辞 |
| KsuRoot 三星包 | Galaxy S24 Ultra / S24+ / S24 | S928U / S926B / S921B | — | `6.1.145 / 6.1.157 / 6.1.157` | 机型-内核映射明确 | RS鹤辞 |
| KsuRoot 三星包 | Galaxy S23 Ultra / A56 / A36 | S918 系 / A566 / A366 | — | `5.15.189 / 6.6.102 / 6.6.46` | 机型-内核映射明确 | RS鹤辞 |
| KSuRoot | 荣耀畅玩50 | — | — | — | **兼容性负面记录**：3.1.x 重启 / 3.2.0 不可用 / 4.0.0 无可用载荷 | wasdong |


### 6.3 「11月28日新增支持临时Root机型」全量清单（50+ 机型）
原帖：酷安 @颜川爱搞机Y（2026-11-28，「11月28日 新增支持临时Root机型」，同文转载见 @东还帝皇 / @by苏烈 / @辉君酱）。

**内核适配基线**：5.10 / 5.15 / 6.1 / 6.6 / 6.12 全系适配，OPPO 4.19 系列，部分 5.4 系列；iQOO 6.6 系 OS4/5/6 同内核架构通用。

| 机型 | 内核/版本备注 |
| --- | --- |
| iQOO 16（OriginOS6） | 6.12.58 |
| iQOO Neo12（OriginOS6） | 6.12.58 |
| iQOO 15（16.0.24.7~16.0.26.19、16.0.27.12） | — |
| iQOO 12（15.1.17.0 / 15.1.17.4） | — |
| iQOO Neo9 Pro（16.2.11.0） | 6.1.145 |
| iQOO Neo9s Pro | 6.6.145 |
| iQOO Neo9s Pro+（15.1.21.0、OS6 16.2.13.0 / 16.2.16.1 以下） | 6.1.145 |
| iQOO Neo10（15.0.19.3、OS6 16.1.16.2） | 6.1.145 |
| iQOO Neo10 Pro | 6.6.89 |
| iQOO Neo10 Pro+ | — |
| iQOO Z9 | 5.15.178 |
| iQOO Z9T / Z9T 长续航版 / Z9T+ | — |
| iQOO Z10 Turbo（16.1.14.1） | — |
| iQOO Z10 Turbo Pro（OS5） | 6.6.57 |
| iQOO Z10 Turbo+ | — |
| iQOO Z11 / Z11T | — |
| iQOO Pad 初代 / 2 / 2 Pro / 5 / 5 Pro / 5c / 5e / 6 Pro | — |
| iQOO Pad Pro 8.8 电竞版 / iQOO Pad Ultra | — |

vivo 全系：

| 机型 | 内核/版本备注 |
| --- | --- |
| vivo T4 | — |
| vivo S16 Pro | 5.10.233 |
| vivo S19 Pro | PD2362C |
| vivo S50 Pro mini | PD2527_V2527A |
| vivo X Note / X90 全系 | — |
| vivo X100 全系（含 Ultra） | — |
| vivo X200 系列（X200 Pro 6.6.89）/ X200 Ultra | — |
| vivo X300 / X300 Pro（8 月补丁）/ X300u 定制版 | 6.12.58 |
| vivo X Fold / Fold+ / Fold2 / Fold3 / Fold3 Pro / Fold5 / Fold6 | — |
| vivo X Flip | — |
| vivo S20 / S20 Pro / S30 / S30 Pro mini | — |
| vivo Y200i / Y300 Pro / Y300 Pro+ | — |
| vivo Y300 / Y500 | — |
| vivo Pad 2（部分版本） | — |

红米 / OPPO / 一加：

| 机型 | 内核/版本备注 |
| --- | --- |
| 红米 Note12 Turbo / 13 Pro / 15 Pro（6.1.138）/ 15 Pro+ / 15 4G | — |
| Redmi Note14 5G / 14 Pro / 14 Pro+ | — |
| 红米 K50 / K50U / K60 / K60 Pro / K70 / K70U | — |
| 红米 K80 鸿蒙4 / K80 Pro / K80 Ultra | — |
| 红米 K90（OS4.0.27）/ K90 Ultra（6.6.118 九月补丁）/ K90 Pro Max | — |
| REDMI K100 Pro | 6.12.69 |
| 红米 Turbo4 / Turbo5 Max | — |
| OPPO Reno9 Pro+ / Reno10 Pro 5G / Reno11 / Reno11 Pro / Reno13 / 14 / 15c | — |
| OPPO Find X6 Pro / X8 / X8 Pro / X8 Ultra / X8s / X9 / X9 Pro | — |
| OPPO Find X7 Ultra（可尝试） | — |
| 一加 ACE5 / ACE5 Pro 等（清单未发全） | — |

⚠️ 该清单为作者宣称口径，未逐台核验；其中 @爱玩机的大峰 的类似清单因有人反馈为骗子，未采纳（沿用前次结论）。


### 6.4 待适配需求池（14 条，滚动更新）
近两日仍在滚动出现的「机型 + 内核串」求适配帖，可作 profile 缺口对照表（谁有对应内核的 conf / payload 可按机型回帖）：

| 所需工具/文件 | 机型 | 型号/代号 | 系统 | 内核（uname -r） | 备注 | 作者 |
| --- | --- | --- | --- | --- | --- | --- |
| 月虹提权助手 / Stellar | OPPO A55 5G | PEMM00（天玑700） | Android 13 | — | 云端无适配包，提权卡住 | 乐乐人7891 |
| GhostLock conf | iQOO Z9 Turbo | PD2352B_A_16.2.16.5 | — | `6.1.145` | 注意区分 Z9 / Z9 长续航版 | 口感好吧哒 |
| 月虹 libksu preload.so | iQOO Z9 Turbo 长续航版 | — | — | `6.1.145-android14-11-maybe-dirty` | — | 忧郁的小泽777 |
| HelpRoot / GhostLock profile | vivo iQOO Z9x | V2353A | — | `5.10.246-gki-g13957c4256ba` | 缺 offset.ucounts / task_cred / task_struct_size / cred_uid，无 BTF | 适量饮水 |
| GhostLock profile | OPPO Reno7 SE 5G | PFCM00 | — | `4.19.191+` | 64560 报 posix_timers_cache baseline 失败 | plm1811010203 |
| 98260 profile / payload | 一加 15 | PLK110 | Android 16 / 补丁 2026-01 | `6.12.23-android16-5-g188c695beb6d-ab14367805-4k` | 内核校准失败 | 小灰不懂机 |
| glk profile / kallsyms | 小米平板 5 | nabu | MIUI V13.0.9.0.RKXCNXM | `4.14.180-perf-g11d81629da33` | 缺符号文件 | 觉得见嗯好的吧 |
| 全量 OTA（GhostLock+KSuRoot 载荷） | iQOO Neo11 至尊版 | V2573A / PD2573C_A | — | `6.12.58` | 只要全量包，增量包不可用 | 无名996 |
| RootMyVivo payload | iQOO Z7x | PD2272 / PD2272_A_13.0.13.50 | Android 13 | `5.4.281-qgki-g9f95729ea9a5` | — | （求包帖） |
| RootMyVivo 适配 | iQOO Neo10 标准版 | V2425A | — | `6.1.172-android14-11-maybe-dirty` | — | （求包帖） |
| RootMyVivo 适配 | vivo S10e | V2130A / PD2130_A_6.21.1 | OriginOS 3 | `4.14.186+` | — | （求包帖） |
| 固件 / boot.img | vivo S9e | PD2048 / PD2048_A_6.13.30 | Android 13 | `4.14.186` | 求固件包用于月虹 GhostLock 镜像解析 | zys0076 |
| RootMyVivo 适配 | vivo X70 Pro+ | V2145A / PD2145C_A_8.9.3 | 补丁 2025-09-01 | `5.4.281-qgki-ga69bcfb1ab0c` | 工具提示不支持 | p6667 |
| 临时 KSU LKM 补丁 | vivo（机型未标） | — | — | `4.14.186+` | 免解 BL，Shizuku + aShell | （求补丁帖） |


## 七、近 12 小时新方案（2026-11-29 06:00–18:00）
第五次采集：按 47 组关键词扫描酷安公开动态，时间窗内去重 674 条；筛掉求助、卖包、接单、无关美化/模块后，对 34 条候选取全文、另补搜新工具名。本章只收录时间窗内出现的新工具、新链路、新适配实测与明确的负面结论。


### 7.1 新工具 / 新链路速览（10 个）
时间窗内首次出现或首次收录的工具 / 链路（含下载来源）：

| 工具 / 链路 | 漏洞 / 链路 | 适配对象 | 要点 | 下载 / 来源 |
| --- | --- | --- | --- | --- |
| **uhidroot** | CVE-2026-99491 + CVE-2026-98499（HID wacom UAF / 越界读） | 欧加真 SM8750 家族：一加 13 / 13T / Ace 5 Pro，OPPO Find X8 Ultra / N5 / Pad 4 Pro，realme GT7 Pro 等 13 个机型 | 内置 23 个内核 build 配置档；官方全量包 URL 或本地 boot.img 在机端标定；成功率宣称 95%+，快速路径约 3s；不依赖竞态、无残留进程；GPL 开源 | [GitHub](https://github.com/aapplle/uhidroot)·[Release](https://github.com/aapplle/uhidroot/releases)（@枫落1911） |
| **白鹿提权助手 / BaiLu Video 2.0** | CVE-2026-98260 | iQOO / vivo 5 系、6 系基本全系（机型列表极长），主内核 6.6.127 及部分 6.6.x | 免刷入、不改 boot、重启失效；注入 libcve98260_ksu.so；窗口内新增 iQOO Neo11 6.6 内核实测成功；刷模块后必须软重启 | [百度网盘（提取码 o0nu）](https://pan.baidu.com/s/1Uj-leLlpIi3trqb_e8n2xQ)（@白鹿ovo / @白鹿宣传） |
| **SuMyOWW212 0.0.2** | 新增未公开编号 CVE（作者称首次提取后可重启独立提权） | OPPO Watch 3（智能手表） | 0.0.2 修复大量问题；需 WRITE_SECURE_SETTINGS，首次须用手机 adb 执行一次`adb shell sh /sdcard/Android/data/com.sumy.oww212/files/start.sh` | [123 云盘](https://1818645831.share.123pan.cn/123pan/fithjv-E9Tg)（@MuRasameOvO，评论补链） |
| **XenonSU** | KernelSU 系 / COUI-Kit | ColorOS 17（宣称） | 窗口内仅预告「所有工作基本完成，马上发布」，**尚无下载链接、无适配清单** | 原帖预告，未发布（@Himer） |
| **iQOO Neo6 SE 专用提权软件** | — | iQOO Neo6 SE（源码来自 @RunamiYachiyo 的 iQOO Neo5 SE 版） | 先激活 Shizuku 再点提权；作者连发两版，17:43 明确**建议用第一版**；必须版本/系统与作者一致，失败多重启几次 | [第一版](https://1813432727.share.123pan.cn/123pan/yKVUVv-tVYAd)·[第二版](https://1813432727.share.123pan.cn/123pan/yKVUVv-6MoAd)（@天莠羽） |
| **vivo X70 112 版本临时 root 工具** | — | vivo X70（112 版本系统） | 作者注明「工具来源于网络」，仅单一版本验证 | [123 云盘](https://1828808134.share.123pan.cn/123pan/gWn7jv-MtRBh)（@aLiMM1M215） |
| **荣耀 X70 10 / 10.175 新提权软件** | — | 荣耀 X70（10 系统 / 10.175 版本） | 宣称最快一分钟提权；@絮叨ouo 独立贴给出 10.175 一分钟适配，其他版本自测；付费内容被免费转发 | [UC 网盘](https://drive.uc.cn/s/15a3218ebb624?public=1)（@Linmiao / @絮叨ouo） |
| **Rift + BakaSU「橘子 7」链路** | 橘子 7 临时 root（不要选橘子 6） | vivo X Fold6（OriginOS 6，内核`6.12.58`）亲测；X300 系列同源 | Shizuku 授权 → Rift 选 BakaSU → 橘子 7 → 自动重启；root 后软重启不掉，电源键重启需重跑 | [工具包](https://pan.quark.cn/s/85586b165c1a?pwd=58SP)（@豆子大哥） |
| **Y700 四代 ColorOS 16.0.8.300 免 BL 镜像** | SukiSU Nova v3.0.0 / KernelSU CI v3.3.1-57 | 联想拯救者 Y700 四代（guf），ColorOS 16.0.8.300 | 免解 BL、不用刷 AOSP，直接刷入；版本必须严格对应，**建议只刷 A 槽** | [镜像](https://pan.quark.cn/s/de5ccf3893c2)·[刷机包](https://pan.quark.cn/s/e6bfdb4445cf)（@初夏belife） |
| **DFRoot 精确 vermagic 适配法** | CVE-2026-43284（DirtyFrag） | iQOO Neo8 V2301A / PD2301，OriginOS 6 / Android 16，`5.10.246-gki-g8c3d0d7851ff` | ①换用与本机 vivo vermagic 精确匹配的 dfroot.ko；②启动 ksud 带`--package-name com.sukisu.nova`；③「去除 Vr 探针」保持关闭；不改 boot、免解 BL。方法可迁移到其他 vivo 内核，但 ko 必须逐机匹配 | 原帖无直链，作者 AI 自制工具（@东风风光你就） |


### 7.2 窗口内已验证适配记录（18 条）
时间窗内明确给出「机型 + 内核串 + 结果」的新增实测记录：

| 机型 | 型号 / 系统 | 工具 / 链路 | 内核（uname -r） | 结果 | 下载 / 来源 |
| --- | --- | --- | --- | --- | --- |
| Redmi K70 Pro | — | GhostLock（Help Root + SukiSU 管理器） | `6.1.138-android14-11-g0c3d559bcd85-ab14529422` | **服务器已有同机型实测跑通**，逐字符匹配 | [安装包](https://api.xionggaoai.online/r/k01-16?c=ca) |
| iQOO Neo10 | — | GhostLock（同上） | `6.1.145-android14-11-maybe-dirty` | **实测成功** | 同上 |
| vivo X200 Pro mini | — | GhostLock → 不通换 DirtyFrag VR | `6.6.57-android15-8-ge9c3d7352454-abogki428077543-4k` | **两条链路均有跑通记录** | 同上 |
| vivo X300 / X300 Pro / X300U | gdf8d34 | CVE-2026-99491 + Rift（KSU / SukiSU Nova / Ultra / Next / BakaSU / FinaSU 自动解析） | `6.12.81` | **已验证可用** | [UC 网盘](https://drive.uc.cn/s/8968fa04fb714?public=1) |
| vivo X Fold6 / X500；iQOO 15 / 15T / 15U / Neo11 | g7dd0640 / gdf8d34 | 同上 | `6.12.81` | **已验证可用**；9600/9500 套壳机型内核串一致即可 | 同上 |
| X300S | 新内核与 X300 不同 | CVE-2026-99491 | — | **暂不支持**（旧内核的 X300S 不受影响） | — |
| iQOO Neo11 | 补丁 11-28 | 白鹿提权助手 | `6.6`/ 11-28 补丁`6.6.127` | 疑似成功（作者自称），需软重启 | 见 7.1 白鹿链接 |
| iQOO Neo9S Pro+ | PD2403_A_17.3.10.5.W10.V000L1 | @Dchigve 方案 | — | **临时 root 成功** | 原帖未附直链 |
| iQOO Neo8 | V2301A / PD2301 | DFRoot 精确 vermagic ko | `5.10.246-gki-g8c3d0d7851ff` | **成功**（原通用 dfroot.ko 会卡引导超时） | 见 7.1 方法 |
| iQOO Neo7 SE | OriginOS 6 最新系统 | （作者未公开工具名） | — | 已解决 | 原帖评论区 |
| 红米 K60 | mondrian / 澎湃 OS 3.0.5.0.VMNCNXM | KernelSU + 电脑端脚本 | `5.10.236-android12-9` | **成功**，脚本需小改 | [蓝奏云（密码 h4ar）](https://wwavl.lanzouu.com/iM5kw4hrbehg) |
| 红米 14C | — | DFRoot | — | **成功** | [Play 商店](https://play.google.com/store/apps/details?id=df.root) |
| vivo Y300 | OriginOS 6 | （未公开） | `5.15.178` | 首开成功 | 原帖无链接 |
| 红米 K80 | 澎湃 OS 4 4.0.3.0 | （未公开） | — | **临时越狱成功** | 原帖无链接 |
| 荣耀 Magic6 | MagicOS 11.110 | Magic6 模块内方案 | — | 已可稳定临时 root | 原帖指向模块区 |
| iQOO Z11 Turbo | OriginOS 7 | 根之使魔 + 自适配 SukiSU Nova CI 包 | — | 吃上 SukiSU Nova（原版一直下载失败） | 投币自取（含 shizuku-next） |
| Redmi Turbo 4 Pro | 澎湃 OS 4 | 月虹提权助手 GhostKey 模式 + KSU | — | **完整流程跑通**（含隐藏模块 / HMA-OSS / 软重启要点） | 原帖教程 |
| vivo X Fold6 | OriginOS 6 | Rift + BakaSU 橘子 7 | `6.12.58` | **亲测可用** | 见 7.1 |


### 7.3 Help Root v1.6.33 三计时模式 / 月虹能力更新
@熊稿玩机带练 窗口内发布**Help Root v1.6.33**修复版（对应前文工具 29），三计时模式细节首次明确；安装仍是「主程序 + SukiSU 管理器两个包，不用装引擎」。

| 模式 | 机制 | 内核 / 机型范围 | 注意 |
| --- | --- | --- | --- |
| **GhostKey 计时模式** | 主力新模式，自动校准后执行，无需自己找配置 | `6.1 / 6.6 / 6.12`；vivo、iQOO、小米、红米、一加 | 需连无线调试并授权；过程中重启正常，概率型需多试 |
| **TimerRoot 计时模式** | 按内核 build 精确匹配，包内已内置一批资产 | `6.1.141 / 6.1.157 / 6.6.118 / 6.12.69`；Pixel、小米、红米、一加 | 未命中先用 GhostKey；后续继续补构建 |
| **SamTimer 计时模式** | 三星专用，冲三星额外防护层 | 国行 Galaxy S24 已内置资产 | 其他三星陆续适配；非三星机型不要用 |
| 保留的老模式 | GhostLock 按完整内核串精确匹配最稳；载荷池按机型+内核；DirtyFrag VR 兜底 | 全系 | 全失败可在 App 内提交适配申请 |

[v1.6.33 下载](https://api.xionggaoai.online/r/k01-40?c=ca)

**月虹提权助手（前文工具 28）能力补充**：@忍者_神龟 确认已内置 Stellar、DirtyFrag、GhostLock、GhostKey 以及 vivo/iQOO 有线提权，适配 5–6 系内核；冷门机型（如 vivo Pad3 Pro）仍未适配。

**负面 / 提醒**：@一只想躺平的well 反馈某机型最新版本系统已修复漏洞，月虹 GhostKey 使用后重启、临时 root 未生效，建议暂缓OTA；另有 HyperOS4 用户反馈同类现象。


### 7.4 待适配 / 负面记录（8 条）
窗口内新增的明确缺口与负面结论（可与第六章 6.4 需求池合并查看）：

| 机型 / 来源 | 型号 | 内核 | 现象 | 状态 |
| --- | --- | --- | --- | --- |
| iQOO Z9x | V2353A | `5.10.246-gki-g13957c4256ba` | HelpRoot / GhostLock 缺 offset.ucounts、task_cred、task_struct_size、cred_uid，内核无 BTF，按钮灰 | 求完整 profile 或带 BTF 固件 |
| OPPO Pad 4 Pro | — | `6.6.89` | 是否有可用临时 root 方案 | 求确认 |
| iQOO Neo11 | — | `6.6.127`（11-28 补丁） | 已 root 补丁但缺可用工具 | 求工具 |
| 荣耀 Play9c | 天玑 6100+ | `5.15.104` | 能否临时 root | 求确认 |
| 荣耀 WIN（117 版本） | mgroot | — | root 后几分钟卡死、重启，不稳定 | 负面记录 |
| vivo Pad3 Pro | — | 5–6 系 | 月虹未适配，需另找工具 | 工具缺口 |
| X300S | 新内核 | 与 X300 不同 | 99491 链路暂不支持 | 明确不支持 |
| @爱玩机的大峰 11-28 机型清单 | 被 @心疼的资源 等转载 | 宣称 5.10/5.15/6.1/6.6/6.12 全系 100% 支持 | 有人反馈为骗子，沿用前次结论不采纳 | **不采纳** |

