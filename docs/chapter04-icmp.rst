第 4 章 ICMP
=============

本章讲解 ICMP 协议原理与差错报文处理，对照 FreeBSD 15 的 icmp_input 分析实现。

协议原理
--------

（待补充：报文格式、类型与差错报文、重定向、ping/traceroute 工作原理）

抓包样例
--------

（待补充）

流程图
------

（待补充：Mermaid 流程图，置于 _static/diagrams/）

FreeBSD 15 源码解析
-------------------

- ``sys/netinet/ip_icmp.c``：icmp_input、差错报文与回显处理

（待补充）

调试方法
--------

（待补充）
