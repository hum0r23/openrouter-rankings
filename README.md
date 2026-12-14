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
| 🛡️ **离线兜底** | 内置最新一次成功拉取的数据快照，API 不可用时仍可正常浏览 |
| 🧩 **Schema 自适应** | 解析层兼容 API 任意版本结构，新增/下线维度不会导致整页失败 |
| 🌐 **多数据源** | 官方直连 + CORS 代理，自动降级，应对网络环境差异 |
| 🎨 **精致 UI** | 玻璃拟态卡片、渐变标题、脉冲状态点、动效进度条，深色主题 |
| 📱 **响应式** | 自适应桌面与移动端，单列布局自动切换 |
| 📈 **访问统计** | 集成不蒜子统计,显示 PV / UV |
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

---

## 技术栈

- **HTML + CSS + 原生 JS** — 零框架、零依赖
- **CSS Variables** — 主题与配色集中管理
- **CSS Grid + Backdrop Filter** — 现代玻璃拟态布局
- **fetch API + async/await** — 数据拉取与降级
- **不蒜子 Busuanzi** — 轻量访问统计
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
├── index.html              # 单文件应用（HTML + CSS + JS 全在内）
├── screenshots/
│   └── preview.png         # README 预览图
└── README.md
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