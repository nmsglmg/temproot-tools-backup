# 临时 ROOT 工具包备份

来源：酷安公开动态采集 + 手机本地工具包（2026-11-29）。
用途：个人备份 / 机型适配研究。使用前请自行核实机型、内核与风险，刷机有变砖风险。

## 目录说明

按漏洞 / 适用场景分目录，与原手机目录结构一致。

### CVE-2026-43284

- `AAA-临时ROOT-2.1-release.apk`
- `DirtyFrag-v1.18.apk`

### CVE-2026-43499

- `GhostKey_1.2.0.apk`
- `GhostLock(改版)(1).apk.1`
- `GhostLock-release.apk`
- `Ghostlock PD2118_0.6.1-pd2118.apk.1`
- `KSuRoot-4.1.2.apk`
- `LSPrivilege-release.apk`

### CVE-2026-98260

- `DirtyFragX-v2.0.0.apk`
- `SukiSU Nova.apk`
- `TimerRoot.apk`
- `白鹿提权助手_20.0.apk`

### CVE-99491/98499

- `uhidroot-v1.3.1-arm64-v8a-release.apk`

### 其他专用包

- `IQOO 15IQOO Z 11 Turbo/`、`IQOO Neo3/`、`IQOO Neo5/`、`OPPO 4 系提权/`、`OPPO Reno6 Pro+/`、`OPPO 系列/`、`vivoX300Ultra.../`：厂商/机型专用整合包与 OneClick Root。

## 已有官方 GitHub 的工具（可直接同步官方源）

| 工具 | 官方仓库 | 说明 |
|---|---|---|
| uhidroot | https://github.com/aapplle/uhidroot | 本仓库内的 v1.3.1 与官方 Release 一致（tool sha256 已核对） |
| DFRoot / 手雷 | https://github.com/diabl0w/DFRoot | 社区广泛引用的 DFRoot 仓库（另有多个 fork） |
| DirtyFrag | https://github.com/V4bel/dirtyfrag | CVE-2026-43284 相关源码入口之一 |
| KernelSU / SukiSU | https://github.com/KernelSU-Next/KernelSU-Next | 管理器本体，SukiSU Nova 为其分支 |

> 备注：部分工具的 GitHub 仓库归属存在多个社区分支，上表仅为参考入口；以各工具作者公布为准。

## 配套速查表与脚本（`速查表与脚本/`）

| 文件 | 说明 |
|---|---|
| `临时root机型工具速查表.html` | **主力查询页**：单文件，浏览器直接打开。按机型 / 工具 / 记录三视图，支持厂家、机型、工具、内核族、漏洞、来源下拉筛选与全文搜索 |
| `酷安临时root案例与工具汇总.md` | 原始汇总文档（Markdown 源），含采集到的案例全文与适配清单 |
| `酷安临时root案例与工具汇总.html` | 早期长文档版汇总（带全文搜索、深色模式），速查表的数据来源 |
| `build_quick_table.py` | 速查表生成脚本：从长文档 HTML + `uhidroot_supported.json` + 本地包记录重建速查表 |
| `apkinfo.py` | 手机传来 APK 的元数据解析脚本（包名 / 版本 / 内置配置档） |
| `uhidroot_supported.json` | uhidroot 官方适配清单（13 机型 × 210 系统版本 × 23 内核 build，含 APK 提取的完整 `uname -r`） |

## 换机 / 恢复

见 [换机恢复指南.md](换机恢复指南.md)：含文件映射、新机恢复步骤、日常一条龙命令、K 线不变量、以及哪些本机凭据不进公开仓库。

当前基线（2026-12-24）：637 条记录全带链接、413 具体机型、K 线 140 根 total=413；线上 https://temproot-lookup.pages.dev/ 。

## 免责声明

仅用于个人学习与设备维护研究，不提供任何提权指导。请遵守所在地区法律与设备厂商条款。
