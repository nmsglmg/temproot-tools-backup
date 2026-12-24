---
name: temproot-wf
description: 酷安临时root数据 -> 核验 -> 速查表 -> Cloudflare Pages 部署的完整工作流。当用户说「拉数据更新网页」「更新速查表」「采集酷安」「部署网页」或任何涉及临时root速查表数据更新与上线时使用。
---

# 临时root 速查表更新工作流

一句话目标：从酷安采集临时root相关新动态，经用户人工核验后，重建速查表并部署到 `https://temproot-lookup.pages.dev/`。

## 核心原则

1. **人工核验卡点不可跳过**：采集后必须生成核验清单交用户勾选，用户未确认编号前，绝不写入汇总文档、绝不部署。
2. **不做自动判定**：是否采纳、是否骗子/传闻、机型工具归类，由用户勾选 + 助手整理，不用规则自动放行。
3. **校验不过不部署**：任何校验失败（记录数减少、无链接、中文污染链接、JS 语法错）立即停止。

## 目录与文件约定

| 路径 | 作用 |
|---|---|
| `wf_scan.py` | 第 1-2 步：采集 + 筛选 + 生成核验清单 |
| `wf_apply.py` | 第 3 步：把核验通过的记录写入汇总 HTML |
| `wf_deploy.py` | 第 4-5 步：重建 + 校验 + 部署 + 备份 |
| `build_quick_table.py` | 从汇总 HTML 抽取记录生成速查表（生成器，勿手改产物）；会读取 `device_images.json` 注入图片映射 |
| `fetch_device_images.py` | 从 Wikimedia Commons 抓机型缩略图，Commons 漏检时回退 Openverse（仅 CC0/PDM/BY/BY-SA），生成 `device_images.json` + `photos/`；抓不到就留占位图 |
| `zol_device_images.py` | 从中关村在线补抓机型官方产品图（品牌目录→详情页→800x600 落盘）。⚠️ ZOL 图非开放许可，版权归厂商/ZOL，页面已标注来源；型号匹配用全名精确比对（防 K70/至尊版错配），品牌名用 ZOL 实际叫法（红米/Moto/真我） |
| `counter-worker/` | 访问计数器：Cloudflare Worker + KV（temproot-counter.903241935.workers.dev，`/hit` 自增、`/count` 只读，CORS 全开）。页面页脚调用。改代码后 `cd counter-worker && wrangler deploy`，KV id 已写死在 wrangler.toml |
| `device_images.json` / `photos/` | 机型图片索引与本地图片。`wf_deploy.py` 会一起复制到 `deploy-site/` 和 GitHub 备份 |
| `酷安临时root案例与工具汇总.html` | 数据源（唯一真相源） |
| `临时root机型工具速查表.html` | 生成产物 |
| `wf_review/candidates.json` | 本次采集的结构化候选 |
| `wf_review/核验清单.html` | 给用户勾选的可视化清单 |
| `wf_review/watch_authors.json` | 重点监控作者名单（可编辑） |
| `wf_review/approved.json` | 用户核验通过的记录（助手生成） |
| `wf_review/last_stats.json` | 上次记录数，用于防误删校验 |
| `deploy-site/index.html` | 部署目录，速查表的副本 |
| `.deploy-tools/` | 本地 Wrangler（已装，token 已授权） |
| `temproot-backup/` | GitHub 备份仓库（nmsglmg/temproot-tools-backup） |

## 五步流程

### 关注列表的读取（重要）

关注作者名单**能从酷安客户端界面直接读取**，不用让用户手动复制：

1. 桌面双击酷安图标启动客户端（或用 computer-use 激活已开的窗口）。
2. 左侧栏展开 → 点「我的」（侧栏靠下，x≈90,y≈729）→ 进到「我的」页。
3. 顶部标签栏找到/切到关注用户列表（窗口最大化后是「有摘要的留言」那页的左栏区），能看到一列作者头像+用户名。
4. 用截图识别用户名，更新 `wf_review/watch_authors.json` 的 `names` 数组；`excluded` 里的用户（天秀宝宝）不加入。
5. 用户说「刷新关注列表」时重走这一步。

注意：Agent Bridge 的 `/v1/health`、`/v1/search`、`/v1/user/{uid}/feeds` 等端点里**没有** following 端点（试探均 404）；accounts.json 里虽有 cookie/token，但酷安官方 v6 API 有 X-Sign 签名，直接调返回 403。所以从客户端界面读是最可靠路径。

### 工具作者名单（重要）

`watch_authors.json` 现在含两类作者，都重点监控：
1. `origin=我的关注`：从客户端「我的关注」读到的 10 位（真实关注列表）。
2. `origin=工具作者`：从 `酷安临时root案例与工具汇总.md` 提取的速查表工具作者/发布者，逐个用 `/v1/search?q=名字&type=user` 解析精确 UID 后加入（2026-11-29，31 位）。注意酷安显示名可能与文档署名不同：如 EternalDash = 恒定破折号；海鸥、戴玛山h、东风风光你就 搜不到精确账号，暂未加入。已排除转载者（颜川爱搞机Y/东还帝皇/by苏烈/辉君酱/心疼的资源）、骗子（爱玩机的大峰）、求助与负面反馈者。

`authors` 对象存每位作者的 `{uid, origin}`；wf_scan.py 优先用 UID 直拉 `/v1/user/{uid}/feeds`，无 UID 才回退名字搜索且做精确匹配校验（防止「海鸥」搜到「海鸥_」等同名号误拉）。

用户说「工具作者加 XXX」时：搜索解析 UID → 写入 `names` + `authors`；转载/骗子/纯反馈者不加。

### 第 1 步：采集（wf_scan.py）

```bash
cd C:/Users/Administrator/WorkBuddy/2026-11-26-19-16-29
python wf_scan.py --hours 24 --detail
```

- `--hours`：时间窗，默认 24 小时；用户说「最近一天」用 24，「半天」用 12。
- `--detail`：拉取候选正文详情（**必须开**，下载链接大多只在正文里，搜索结果摘要不含）。默认最多拉 200 条，候选更多时用 `--max-detail 300` 调大。
- 依赖酷安桌面客户端在运行（Agent Bridge），token/port 从 `%APPDATA%\com.coolapk.desktop\agent-bridge.json` 动态读取。
- 会按 `watch_authors.json` 里的关注作者定向补搜，核验清单里标记【关注】。天秀宝宝在 excluded 里，已排除。
- 耗时约 2 分钟（关键词多、请求限速），用后台任务跑，不要前台等。

### 第 2 步：核验卡点（必须停下等用户）

1. 把 `wf_review/核验清单.html` 用 present_files 打开给用户。
2. 同时用表格在对话里列出重点候选（关注作者、有链接、高分），方便用户快速判断。
3. 用户勾选后会把编号列表（如 `3,7,12-15`）发回来。
4. 助手解析编号，从 `candidates.json` 取出对应记录，**人工整理**成结构化格式写入 `wf_review/approved.json`：

```json
[
  {"device":"一加 13","tool":"uhidroot","kernel":"6.6.127","cve":"CVE-2026-99491",
   "link":"https://github.com/...","note":"实测成功","source":"枫落1911"}
]
```

字段：`device`(必填，机型)、`tool`(必填)、`kernel`、`cve`、`link`(URL)、`note`、`source`。
无链接但用户仍想保留的，助手按惯例补光鸭云盘合集链接：
`https://www.guangyapan.com/s/1974105069891584008_awwI2NyhnxiEXkqp`

### 第 3 步：写入汇总文档（wf_apply.py）

```bash
python wf_apply.py --dry-run    # 先预览
python wf_apply.py              # 确认无误后写入
```

- 会在汇总 HTML 末尾追加「核验新增（时间）」章节，生成器等能识别。
- 自动备份原文件为 `酷安临时root案例与工具汇总.html.bak-wf`。
- 写入历史记录到 `wf_review/applied_history.jsonl`。

### 第 4 步：重建 + 校验（wf_deploy.py --dry-run）

```bash
python wf_deploy.py --dry-run
```

校验项：记录数 > 0 且不比上次少、每条都有链接、无中文污染链接、JS 语法通过。
任一项失败立即停止，修数据后再跑。通过后继续第 5 步。

### 第 5 步：部署 + 备份（wf_deploy.py）

```bash
python wf_deploy.py
```

- 复制速查表到 `deploy-site/index.html`
- Wrangler 部署到 Cloudflare Pages（`temproot-lookup`）
- 同步速查表和构建脚本到 GitHub 备份仓库并推送
- 线上地址：`https://temproot-lookup.pages.dev/`

## 常用补充操作

- **只部署不推 GitHub**：`python wf_deploy.py --skip-git`
- **维护关注作者**：编辑 `wf_review/watch_authors.json` 的 `names` 数组；用户说「关注作者加 XXX / 删 XXX」时直接改。
- **改时间窗**：`--hours 12` / `--hours 48` 等。
- **刷新机型图片**：`python fetch_device_images.py`；只抓开放许可图源（Commons + Openverse）并本地保存，页面按机型别名自动匹配。替换某张图用 `python fetch_device_images.py --refresh slug1,slug2`。图片全部用 `loading=lazy` + `decoding=async`，卡片还有 `content-visibility:auto`，不会一次性拉 200 多张图。新增机型图片时在脚本 `CANDIDATES` 里加 `(slug, 查询词, 别名正则)`，抓到后正常走 `wf_deploy.py` 即可。
- **ZOL 补图**：开放图源搜不到的国产机型（一加 Ace/iQOO/真我/红米 等）用 `python zol_device_images.py` 从中关村在线抓官方产品图；ZOL 图版权属厂商/ZOL，页面来源说明已声明「仅供识别参考、侵删」。新机型在脚本 `TARGETS` 里加 `(slug, (品牌关键词列表, 机型名候选列表))`，品牌页只翻前 3 页，POCO 等未收录品牌会 MISS。当前 30 款机型有真机图（15 ZOL + 15 开放许可）。
- **页面 UI**：机型视图默认卡片（带图片/占位图），`▤ 表格` 可切紧凑表格；`◐ 主题` 切换深浅色并记忆。不要直接手改 `临时root机型工具速查表.html`，改 `build_quick_table.py` 里的模板。
- **线上验证**：`curl -s https://temproot-lookup.pages.dev/ | python -c "..."` 核对记录数与本地一致。

## 环境要点

- Node v22 / npm 10，Wrangler 4.169.1 在 `.deploy-tools/`，OAuth token 已授权（账号 903241935@qq.com），后续无需重新登录。
- Windows 下 curl/git 需 `GIT_SSL_NO_VERIFY=1`；本地分支 master，远程 main，推送用 `git push origin HEAD:main`。
- 酷安 API 有 read 限速 60/分钟，脚本已内置 0.9-1.1 秒间隔，不要去掉。
- 校验用 `node --check` 抽内联 JS；浏览器实测可用 Edge `--headless --dump-dom`。
