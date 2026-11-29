第 5 章 UDP
============

本章讲解 UDP 协议原理（报文格式、端口分配、校验和），
对照 FreeBSD 15 的 udp_usrreq 分析收发路径。

协议原理
--------

（待补充：UDP 报文格式、端口分配与复用、校验和、发送/接收队列）

抓包样例
--------

（待补充）

流程图
------

（待补充：Mermaid 收发流程图，置于 _static/diagrams/）

FreeBSD 15 源码解析
-------------------

- ``sys/netinet/udp_usrreq.c``：UDP 输入、输出与用户请求处理
- ``sys/netinet/udp_var.h``：inpcb 相关结构

（待补充）

调试方法
--------

（待补充）
