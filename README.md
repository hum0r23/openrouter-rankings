---
title: OpenRouter 模型排行榜
description: AI 模型 Benchmark 实时排行榜 · Intelligence / Coding / Agentic Index · 基于 OpenRouter 数据，每 10 分钟自动同步。
---

<div align="center">

# OpenRouter 模型排行榜 · AI Benchmark Rankings

**基于 OpenRouter Rankings API 的实时 AI 模型 Benchmark 排行榜**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-hum0r23.github.io-6366f1?style=for-the-badge&logo=github-pages&logoColor=white)](https://hum0r23.github.io/openrouter-rankings/)
[![Data Source](https://img.shields.io/badge/Data-OpenRouter-8b5cf6?style=for-the-badge&logo=openrouter&logoColor=white)](https://openrouter.ai/rankings/benchmarks)
[![License](https://img.shields.io/badge/license-MIT-34d399?style=for-the-badge)](LICENSE)
[![Auto Refresh](https://img.shields.io/badge/Auto%20Refresh-10%20min-f59e0b?style=for-the-badge&logo=clockify&logoColor=white)](#)

一个零依赖、纯静态、单文件的 AI 模型排行榜页面。数据与 [openrouter.ai/rankings/benchmarks](https://openrouter.ai/rankings/benchmarks) 实时同步，展示每个维度的 Top 20 与当前冠军。

</div>

---

## 预览

<div align="center">

![OpenRouter 模型排行榜预览](screenshots/preview.png)

*实时数据 · 三维榜单 · Top 20 完整排名*

</div>

---

## 核心特性

| | |
|---|---|
| 🎯 **三维榜单** | Intelligence Index（智能指数）/ Coding Index（编码指数）/ Agentic Index（智能体指数） |
| 🏆 **冠军卡片** | 顶部三张卡分别展示各维度的当前第一，含组织与分数 |
| 📊 **Top 20 完整** | 每个维度展示 Top 20 完整排名 + 渐变进度条，Top 3 金银铜配色 |
| 🔄 **实时同步** | 页面打开即拉取，**每 10 分钟自动刷新**，离线时每 2 分钟重试 |
| 🛡️ **离线兜底** | 内置最新一次成功拉取的数据快照，API 不可用时仍可正常浏览 |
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

页面打开时实时拉取，按 `intelligence` / `coding` / `agentic` 三个维度各取 Top 20。当 API 不可用时自动降级为页面内置快照，确保页面永不空白。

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

想新增一个榜单维度？改 `CATS` / `CAT_META`，并在 `FALLBACK` 里加一份兜底数据即可。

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