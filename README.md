---
title: OpenRouter 模型排行榜
description: AI 模型 Benchmark 实时排行榜 · 12 个 Artificial Analysis 维度 · 基于 OpenRouter 数据，每 10 分钟自动同步。
---

<div align="center">

# OpenRouter 模型排行榜 · AI Benchmark Rankings

**基于 OpenRouter Rankings API 的实时 AI 模型 Benchmark 排行榜**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-hum0r23.github.io-6366f1?style=for-the-badge&logo=github-pages&logoColor=white)](https://hum0r23.github.io/openrouter-rankings/)
[![Data Source](https://img.shields.io/badge/Data-OpenRouter-8b5cf6?style=for-the-badge&logo=openrouter&logoColor=white)](https://openrouter.ai/rankings/benchmarks)
[![License](https://img.shields.io/badge/license-MIT-34d399?style=for-the-badge)](LICENSE)
[![Auto Refresh](https://img.shields.io/badge/Auto%20Refresh-10%20min-f59e0b?style=for-the-badge&logo=clockify&logoColor=white)](#)

一个零依赖、纯静态、单文件的 AI 模型排行榜页面。数据与 [openrouter.ai/rankings/benchmarks](https://openrouter.ai/rankings/benchmarks) 实时同步，展示 **12 个 Artificial Analysis 维度**各自 Top 20 与冠亚季军。

</div>

---

## 预览

<div align="center">

![OpenRouter 模型排行榜预览](screenshots/preview.png)

*实时数据 · 12 维度 · Top 20 完整排名*

</div>

---

## 核心特性

| | |
|---|---|
| 🎯 **12 个维度** | 综合智能 / 编码 / 工程 / 网络安全 / 多语言 / 开放度 / 财会 / 战略运营 / 经济 / 决策 / 法律 / 医疗健康 |
| 🏆 **冠亚季军卡片** | 顶部三张卡展示当前维度的第 1–3 名，含组织、分数与落后榜首差值 |
| 📊 **Top 20 完整** | 每个维度展示 Top 20 完整排名 + 榜单内归一化进度条，Top 3 金银铜配色 |
| 🔢 **样本透明** | 标注每个维度的参评模型总数（如「Top 20 / 共 23 款」），避免误读小样本榜 |
| 🔄 **实时同步** | 页面打开即拉取，**每 10 分钟自动刷新**，离线时每 2 分钟重试 |
| 🛡️ **双层兜底** | 同域 `snapshot.json`（Actions 每 6 小时刷新）+ 页面内嵌快照，API 不可用时仍显示近期数据 |
| 🧩 **Schema 自适应** | 解析层兼容 API 任意版本结构，新增/下线维度不会导致整页失败 |
| 🌐 **国内可看** | 直连被墙时自动降级到同域快照，不再依赖已大面积失效的公开 CORS 代理 |
| 🎨 **精致 UI** | 玻璃拟态卡片、渐变标题、脉冲状态点、动效进度条，深色主题 |
| 📱 **响应式** | 自适应桌面与移动端，单列布局自动切换 |
| 📈 **访问统计** | 集成不蒜子统计,显示 PV / UV |
| 🧭 **最近访客** | 底部展示最近 5 位访客所在城市 + 北京时间（前端查 IP 归属地，经 ntfy.sh 公共 topic 事件流共享，仅存城市名不存 IP，消息 12 小时自动过期） |
| ⚡ **零依赖** | 单文件 HTML，无构建步骤、无 npm、无后端，纯静态托管即可 |

---

## 数据源

所有分数来自 OpenRouter 官方的 [Rankings Benchmarks API](https://openrouter.ai/api/frontend/v1/rankings/benchmarks)（Artificial Analysis Index）：

```
https://openrouter.ai/api/frontend/v1/rankings/benchmarks
```

页面打开时实时拉取，按 `data.aaData.indexes.*` 的 12 个维度各取 Top 20。当 API 不可用时自动降级为页面内置快照，确保页面永不空白。

### 字段映射（2026-12 API v2）

OpenRouter 在 2026-11 前后重构了该接口，**旧的 `aaData.intelligence / coding / agentic` 三个数组已被移除**：

| 版本 | 结构 | 状态 |
|---|---|---|
| 旧（≤2026-10） | `data.aaData.{intelligence, coding, agentic}: [...]` | 已下线 |
| 新（2026-11 起） | `data.aaData.indexes.{intelligence_index, legal_index, …}: [...]` | 现行 |
| 编码维度替代 | `data.aaData.codingSignal.models`（FrontierCode-AA 2.0，0–1 fraction，页面 ×100 展示） | 现行 |

`buildData()` 解析层同时兼容以上三种来源：任一维度缺失只跳过该维度，全部缺失才判定失败。这样 API 后续再加/减维度都不会让整页退回离线快照。

### 三层数据链路

1. **页面内嵌快照** —— 首屏秒开，无需任何网络请求。
2. **同域 `snapshot.json`** —— 由 GitHub Actions 每 6 小时抓取并提交，直连被墙时也能拿到最多滞后 6 小时的数据。
3. **官方实时接口** —— 打开页面即拉取，成功后覆盖前两者，状态栏显示 `Last-Modified` 对应的数据更新时间。

公开免费 CORS 代理（allorigins / corsproxy.io / codetabs 等）在 2026-12 实测已大面积失效或强制要求 API key，因此不再作为兜底手段，改由 Actions 快照承担。

---

## 技术栈

- **HTML + CSS + 原生 JS** — 零框架、零依赖
- **CSS Variables** — 主题与配色集中管理
- **CSS Grid + Backdrop Filter** — 现代玻璃拟态布局
- **fetch API + async/await** — 三层数据链路与降级
- **GitHub Actions** — 每 6 小时抓取快照并提交
- **Python 3（仅 Actions 内）** — 快照生成脚本，零第三方依赖
- **不蒜子 Busuanzi** — 轻量访问统计
- **ntfy.sh 公共 topic** — 访客事件流（城市 + 服务端时间戳），供「最近访客」展示
- **GitHub Pages** — 静态托管

---

## 本地运行

无需任何构建步骤：

```bash
# 直接打开
open index.html

# 或者起一个本地服务（推荐，避免某些浏览器对 file:// 的 CORS 限制）
python3 -m http.server 8000
# 然后访问 http://localhost:8000
```

---

## 部署

本项目通过 **GitHub Pages** 部署：

1. `Settings` → `Pages`
2. `Source` 选 `Deploy from a branch`
3. `Branch` 选 `main` / `(root)`
4. 几秒后访问 `https://<username>.github.io/openrouter-rankings/`

由于是纯静态站点，也可一键部署到任何静态托管平台（Vercel / Netlify / Cloudflare Pages / EdgeOne Pages 等）。

---

## 项目结构

```
openrouter-rankings/
├── index.html                    # 单文件应用（HTML + CSS + JS + 内嵌快照）
├── snapshot.json                 # 运行时优先加载的同域快照（Actions 定时刷新）
├── scripts/
│   └── build_snapshot.py         # 抓 API → 写 snapshot.json + 更新 index.html 内嵌块
├── .github/workflows/
│   └── snapshot.yml              # 每 6 小时定时快照
├── screenshots/
│   └── preview.png               # README 预览图
└── README.md
```

刷新快照（本地手动）：

```bash
python3 scripts/build_snapshot.py
```

---

## 自定义

想改配色？所有颜色变量都在 `index.html` 顶部 `:root` 里：

```css
:root {
  --bg: #0a0e1a;
  --accent: #6366f1;
  --accent2: #8b5cf6;
  --gold: #f5b94c;
  --silver: #c3cad9;
  --bronze: #d98e4a;
  --live: #34d399;
  /* ... */
}
```

想新增或重排榜单维度？改 `DIM_ORDER`（展示顺序）与 `DIM_META`（中文名 / 英文名 / 副标题 / 说明），并在 `FALLBACK` / `FALLBACK_COUNTS` 里补一份兜底数据即可。未在 `DIM_META` 中声明的维度会自动以标题化 key 显示，不会报错。

---

## 相关链接

- 在线预览：<https://hum0r23.github.io/openrouter-rankings/>
- 源仓库：<https://github.com/hum0r23/openrouter-rankings>
- OpenRouter 官方榜单：<https://openrouter.ai/rankings/benchmarks>
- Artificial Analysis Index：<https://artificialanalysis.ai/>

---

## License

MIT © hum0r23

<div align="center">

如果觉得有用，欢迎 ⭐ Star 支持一下。

</div>