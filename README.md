# tcpip-notes
> 《TCP/IP详解 卷1：协议》+《TCP/IP详解 卷2：实现》重构笔记，基准：**FreeBSD 15 内核协议栈**
> 原理与源码合并对照，剔除过时内容，配套 netinet 用户态移植方案

## 📖 项目简介
原版《TCP/IP详解 卷2》基于古老的 4.3BSD Reno，大量结构体、流程、算法在现代 FreeBSD 中已经改动或废弃，直接对照阅读容易被误导。

本仓库重新组织学习笔记，**不再拆分原理卷、实现卷**：
- 第一章统一讲解链路层、mbuf、ifnet，作为协议栈公共底层基础
- ARP / IP / ICMP / UDP / TCP / 路由，单协议一章：协议原理 + 抓包样例 + Mermaid流程图 + FreeBSD15源码解析 + 调试方法
- 新增独立移植章节：netinet 协议栈剥离、shim垫片适配、移植边界与风险
- 附录提供可落地的用户态编译方案，支持 gdb 单步调试协议逻辑，无需频繁编译内核
- 标记并剔除 4.3BSD Reno 废弃机制

## 📂 文档目录（Sphinx）
```
docs/
├── index.rst                      # 首页
├── preface.rst                    # 前言、阅读约定、版权说明
├── chapter01-link-base.rst        # 链路层、mbuf、ifnet
├── chapter02-arp.rst              # ARP
├── chapter03-ip.rst               # IPv4
├── chapter04-icmp.rst             # ICMP
├── chapter05-udp.rst              # UDP
├── chapter06-tcp.rst              # TCP（状态机、收发、定时器、拥塞控制）
├── chapter07-routing.rst          # FIB路由系统、rtalloc
├── chapter08-porting.rst          # netinet 协议栈移植说明
├── appendix/
│   ├── freebsd-src-map.rst        # FreeBSD源码导航
│   ├── debug-tools.rst            # Dtrace / ktrace / tcpdump 调试工具
│   ├── capture-examples.rst       # 抓包示例
│   ├── glossary.rst               # 术语表
│   └── userland-build.rst         # 用户态编译实操方案
└── _static/diagrams/              # Mermaid图表、抓包截图
```

## 📜 源码引用约定
- 优先链接：https://github.com/mengdemao/freebsd-src （分支 freebsd/15.0）
- 官方对照：https://cgit.freebsd.org/src/
- 仅贴核心代码片段，完整源码跳转仓库并附带行号
- `[OBSOLETE]` 标记原版书籍存在、FreeBSD15 已移除的逻辑

> ⚠️ 移植方案定位：仅用于学习调试，**不适合生产环境**；垫片层会替换内核UMA、epoch、softclock、SMP锁等原生组件，时序、并发行为和原生内核存在差异。

## 🛠️ 文档工具链
- 文档框架：Sphinx
- 主题：sphinx-rtd-theme
- 绘图：sphinxcontrib-mermaid
- 部署：ReadTheDocs 自动构建 HTML / PDF
- 格式：reStructuredText

## 🚀 本地构建文档
```bash
# 安装依赖
pip install sphinx sphinx-rtd-theme sphinxcontrib-mermaid

# 构建
cd docs
make html

# 打开文档
open _build/html/index.html
```

## 📚 阅读顺序推荐
1. chapter01-link-base（mbuf、ifnet 是所有协议的基础，优先阅读）
2. ARP → IPv4 → ICMP → UDP → TCP → 路由
3. chapter08-porting 移植章节
4. 附录：调试工具、用户态编译工程

## 📄 参考资料
- TCP/IP Illustrated Vol1: The Protocols
- TCP/IP Illustrated Vol2: The Implementation
- FreeBSD 15 内核源码

## 📜 License
- 笔记正文：CC BY-NC-SA 4.0
- FreeBSD 原始内核源码：BSD 2-Clause License
- 仓库内自行编写的垫片、用户态模拟代码：BSD 2-Clause License
