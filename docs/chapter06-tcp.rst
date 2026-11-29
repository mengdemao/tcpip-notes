第 6 章 TCP
============

本章是全书的重点，讲解 TCP 状态机、收发、定时器与拥塞控制，
对照 FreeBSD 15 的 tcp_input/tcp_output 与 cc 框架分析实现。

协议原理
--------

（待补充：报文格式、状态机、三次握手与四次挥手、滑动窗口）

抓包样例
--------

（待补充）

流程图
------

（待补充：Mermaid 状态图与收发流程图，置于 _static/diagrams/）

FreeBSD 15 源码解析
-------------------

- ``sys/netinet/tcp_input.c``：tcp_input 输入路径与状态处理
- ``sys/netinet/tcp_output.c``：tcp_output 发送路径
- ``sys/netinet/tcp_subr.c``：连接建立与关闭
- ``sys/netinet/tcp_timer.c``：重传、keepalive 等定时器
- ``sys/netinet/tcp_sack.c``：SACK 处理
- ``sys/netinet/cc/``：拥塞控制框架（newreno、cubic 等）

（待补充）

调试方法
--------

（待补充）
