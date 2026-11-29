第 3 章 IPv4
=============

本章讲解 IPv4 协议原理（报文格式、分片与重组、校验和），
对照 FreeBSD 15 的 ip_input/ip_output 路径分析实现。

协议原理
--------

（待补充：IP 报文格式、分片与重组、头部校验和、转发路径）

抓包样例
--------

（待补充）

流程图
------

（待补充：Mermaid 输入/输出路径流程图，置于 _static/diagrams/）

FreeBSD 15 源码解析
-------------------

- ``sys/netinet/ip_input.c``：ip_input 输入路径
- ``sys/netinet/ip_output.c``：ip_output 输出路径
- ``sys/netinet/ip_reass.c``：分片与重组

（待补充）

调试方法
--------

（待补充）
