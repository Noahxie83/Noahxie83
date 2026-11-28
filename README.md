<div align="center">
  <a href="https://noahxie.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/banner-observatory-dark.webp">
      <source media="(prefers-color-scheme: light)" srcset="assets/banner-observatory-light.webp">
      <img alt="Noah Xie (谢子诺) — Diffusion & Flow Models, Image Inverse Problems & AI Agents. XJTU CS Undergraduate guided by Prof. Xiangyong Cao." src="assets/banner-observatory-light.webp" width="100%">
    </picture>
  </a>

  <br/>

  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/typing-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/typing-light.svg">
    <img alt="Research and engineering focus terminal strip" src="assets/typing-light.svg" width="100%">
  </picture>

  <br/>
  <br/>

  <a href="https://noahxie.com"><img src="https://img.shields.io/badge/Website-noahxie.com-0B5FFF?style=flat-square&logo=safari&logoColor=white" alt="Personal Website — noahxie.com"/></a>
  <a href="https://orcid.org/0009-0007-3991-7640"><img src="https://img.shields.io/badge/ORCID-0009--0007--3991--7640-0D6E78?style=flat-square&logo=orcid&logoColor=white" alt="ORCID"/></a>
  <a href="mailto:noahxie@stu.xjtu.edu.cn"><img src="https://img.shields.io/badge/XJTU-noahxie@stu.xjtu.edu.cn-1F2937?style=flat-square&logo=maildotru&logoColor=38BDF8" alt="University Email"/></a>
  <a href="mailto:noahxie83@gmail.com"><img src="https://img.shields.io/badge/Gmail-noahxie83@gmail.com-9A7432?style=flat-square&logo=gmail&logoColor=white" alt="Personal Email"/></a>
</div>

---

### 🔭 Observatory & Research Focus

Hi, I'm **Zinuo Xie (Noah Xie / 谢子诺)** — an undergraduate in **Computer Science and Technology** at **Xi'an Jiaotong University (XJTU)**, studying under the guidance of **[Prof. Xiangyong Cao (曹相湧)](https://gr.xjtu.edu.cn/caoxiangyong/)**.

My work centers on **continuous-time generative dynamics** (*Diffusion Models, Score SDEs, Flow Matching, Rectified Flow*) and **zero-shot image inverse problems** (*HDPS, FlowDPS, FlowLPS, FLAIR*), alongside **Generative AI & AI Agents**. I favor first-principles mathematical derivation paired with controlled reproduction audits and open-source research tooling — documented on **[Visual Study Notes (noahxie.com)](https://noahxie.com)**.

```yaml
active_tracks:
  research:
    - "SD3 Medium Inverse-Problem Audits (HDPS / FlowDPS / FLAIR)"
    - "CIFAR-10 Generative Dynamics Baselines (OT-CFM / 2-Reflow / VP-SDE)"
  tooling:
    - "LexiBridge (Zotero 10) · Training Monitor · Staged Paper Reading"
```

### 📰 News

- **`2026-11`** · Shipped **[LexiBridge v1.5.0](https://github.com/Noahxie83/zotero-lexibridge/releases/tag/v1.5.0)** (PDF/EPUB/snapshot support, BYOK & Ollama context lookup) and **[Staged Paper Reading v2.2.1](https://github.com/Noahxie83/staged-paper-reading/releases/tag/v2.2.1)** (3-tier modes & `R01–R12` deterministic validation).
- **`2026-11`** · Shipped **[Training Monitor v0.1.0](https://github.com/Noahxie83/training-monitor/releases/tag/v0.1.0)** (Windows / macOS / Linux installers), a cross-platform desktop telemetry workstation for SSH/WSL ML training with multi-GPU idle auto-start.
- **`2026-10`** · **[LexiBridge](https://github.com/Noahxie83/zotero-lexibridge)** listed in the upstream Zotero Add-ons Registry ([`syt2/zotero-addons-scraper#274`](https://github.com/syt2/zotero-addons-scraper/pull/274) merged).

---

### 🧭 Featured Projects & Research Archive

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Noahxie83/Learning"><strong>📚 Learning</strong></a>
      &nbsp;<code>Archive</code><br/>
      <sub>Structured public vault of CS foundations (C/C++, Python, algorithms, discrete math), D2L PyTorch exercises, MIT 6.041SC probability notes, and paper derivations on DDPM, Score SDE, Flow Matching, HDPS &amp; FLAIR.</sub><br/><br/>
      <a href="https://github.com/Noahxie83/Learning/tree/main/CS%20Learning"><code>CS Learning</code></a> ·
      <a href="https://github.com/Noahxie83/Learning/tree/main/AI%20learning"><code>AI Learning</code></a> ·
      <a href="https://github.com/Noahxie83/Learning/tree/main/Paper"><code>Paper Notes</code></a>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Noahxie83/zotero-lexibridge"><strong>🌉 LexiBridge · 词译桥</strong></a>
      &nbsp;<img src="https://img.shields.io/github/v/release/Noahxie83/zotero-lexibridge?style=flat-square&color=0D6E78&label=" alt="LexiBridge Latest Release" align="absmiddle"/><br/>
      <sub>Zotero 10 lookup, translation &amp; AI context plugin for PDF, EPUB, and webpage snapshots — bridging offline local dictionaries (MDX/MDD, StarDict, DSL) with opt-in online translation and BYOK/Ollama. Listed in Zotero Add-ons Registry (<a href="https://github.com/syt2/zotero-addons-scraper/pull/274">PR #274</a>).</sub><br/><br/>
      <code>JavaScript</code> · <code>Zotero 10</code> · <a href="https://noahxie83.github.io/zotero-lexibridge/lexibridge/"><strong>Live Demo ↗</strong></a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Noahxie83/training-monitor"><strong>🖥️ Training Monitor</strong></a>
      &nbsp;<img src="https://img.shields.io/github/v/release/Noahxie83/training-monitor?style=flat-square&color=2563EB&label=" alt="Training Monitor Latest Release" align="absmiddle"/><br/>
      <sub>Cross-platform, local-first telemetry workstation for SSH, WSL, and local ML/DL training — zero-daemon probing, live Loss/LR/GPU curves, SQLite FTS5 log search, multi-GPU idle auto-start queue, and proactive alerts.</sub><br/><br/>
      <code>Electron</code> · <code>React</code> · <code>TypeScript</code> · <code>Python</code>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Noahxie83/staged-paper-reading"><strong>📑 Staged Paper Reading</strong></a>
      &nbsp;<img src="https://img.shields.io/github/v/release/Noahxie83/staged-paper-reading?style=flat-square&color=0B5FFF&label=" alt="Staged Paper Reading Latest Release" align="absmiddle"/><br/>
      <sub>Staged AI agent workflow for reading model &amp; algorithm papers — Quick / Standard / Full-Auto modes, arXiv <code>.tex</code> source-first verification, full Algorithm walkthroughs, cumulative Markdown notes, and <code>R01–R12</code> deterministic checks.</sub><br/><br/>
      <code>AI Agents</code> · <code>Python</code> · <code>Research Workflow</code>
    </td>
  </tr>
</table>

---

### ⚙️ Stack & Tooling

<p align="left">
  <strong>AI &amp; Research</strong><br/>
  <img src="https://img.shields.io/badge/PyTorch-161B22?style=flat-square&logo=pytorch&logoColor=EE4C2C" alt="PyTorch"/>
  <img src="https://img.shields.io/badge/Python-161B22?style=flat-square&logo=python&logoColor=3776AB" alt="Python"/>
  <img src="https://img.shields.io/badge/NumPy-161B22?style=flat-square&logo=numpy&logoColor=4DABCF" alt="NumPy"/>
  <img src="https://img.shields.io/badge/Jupyter-161B22?style=flat-square&logo=jupyter&logoColor=F37626" alt="Jupyter"/>
  <img src="https://img.shields.io/badge/LaTeX-161B22?style=flat-square&logo=latex&logoColor=2DD4BF" alt="LaTeX"/>
  <img src="https://img.shields.io/badge/Obsidian-161B22?style=flat-square&logo=obsidian&logoColor=A882FF" alt="Obsidian"/>
  <img src="https://img.shields.io/badge/Zotero-161B22?style=flat-square&logo=zotero&logoColor=CC2936" alt="Zotero"/>
</p>

<p align="left">
  <strong>Systems &amp; Engineering</strong><br/>
  <img src="https://img.shields.io/badge/C++-161B22?style=flat-square&logo=cplusplus&logoColor=38BDF8" alt="C++"/>
  <img src="https://img.shields.io/badge/TypeScript-161B22?style=flat-square&logo=typescript&logoColor=3178C6" alt="TypeScript"/>
  <img src="https://img.shields.io/badge/JavaScript-161B22?style=flat-square&logo=javascript&logoColor=F7DF1E" alt="JavaScript"/>
  <img src="https://img.shields.io/badge/React-161B22?style=flat-square&logo=react&logoColor=61DAFB" alt="React"/>
  <img src="https://img.shields.io/badge/Electron-161B22?style=flat-square&logo=electron&logoColor=9FEAF9" alt="Electron"/>
  <img src="https://img.shields.io/badge/Vite-161B22?style=flat-square&logo=vite&logoColor=BD34FE" alt="Vite"/>
  <img src="https://img.shields.io/badge/Linux_/_WSL-161B22?style=flat-square&logo=linux&logoColor=FCC624" alt="Linux / WSL"/>
  <img src="https://img.shields.io/badge/Git-161B22?style=flat-square&logo=git&logoColor=F05032" alt="Git"/>
</p>

---

### 📊 Live Telemetry & Contribution Orbit

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Noahxie83/Noahxie83/output/stats-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Noahxie83/Noahxie83/output/stats-light.svg">
    <img alt="Noah Xie GitHub Telemetry and Code Languages" src="https://raw.githubusercontent.com/Noahxie83/Noahxie83/output/stats-light.svg" width="100%">
  </picture>

  <br/>
  <br/>

  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Noahxie83/Noahxie83/output/snake-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Noahxie83/Noahxie83/output/snake-light.svg">
    <img alt="GitHub contribution grid snake animation" src="https://raw.githubusercontent.com/Noahxie83/Noahxie83/output/snake-light.svg" width="100%">
  </picture>
</div>

---

<details>
<summary><strong>🇨🇳 中文简介 · Chinese Bio</strong></summary>

<br/>

你好，我是 **谢子诺（Zinuo Xie / Noah Xie）**，西安交通大学计算机科学与技术专业本科生，目前跟随 **[曹相湧老师](https://gr.xjtu.edu.cn/caoxiangyong/)** 开展科研学习。

- **研究方向**：以**视觉生成动力学**（扩散模型、Score SDE、Flow Matching、Rectified Flow）与**免重训练图像逆问题**（HDPS、FlowDPS、FlowLPS、FLAIR）为主线，同时关注**生成式 AI 与 AI Agent**。
- **方法与实践**：注重“第一性原理推导 + 大规模受控复现审计”，并开发服务科研与阅读流程的开源工具（[LexiBridge 词译桥](https://github.com/Noahxie83/zotero-lexibridge)、[Training Monitor](https://github.com/Noahxie83/training-monitor)、[Staged Paper Reading](https://github.com/Noahxie83/staged-paper-reading) 与 [Learning 档案库](https://github.com/Noahxie83/Learning)）。
- **个人网站与联系**：[视觉研习札记 · noahxie.com/zh/](https://noahxie.com/zh/) · [noahxie@stu.xjtu.edu.cn](mailto:noahxie@stu.xjtu.edu.cn) · [noahxie83@gmail.com](mailto:noahxie83@gmail.com) · [ORCID 0009-0007-3991-7640](https://orcid.org/0009-0007-3991-7640)

</details>

<br/>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/footer-wave-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/footer-wave-light.svg">
    <img alt="Visual Study Notes Observatory Footer" src="assets/footer-wave-light.svg" width="100%">
  </picture>
</div>
