第 7 章 路由：FIB 路由系统
===========================

本章讲解 FreeBSD 的 FIB 路由系统与 rtalloc 查找路径，
对照 FreeBSD 15 的 ``sys/net/route/`` 实现分析。

协议原理
--------

（待补充：路由表与 FIB 多路由域、最长前缀匹配、rtalloc 查找流程）

抓包样例
--------

（待补充）

流程图
------

（待补充：Mermaid 路由查找流程图，置于 _static/diagrams/）

FreeBSD 15 源码解析
-------------------

- ``sys/net/route/route_helpers.c``：rtalloc1_fib 等查找入口
- ``sys/net/route/fib_algo.c``：FIB 算法框架
- ``sys/net/route/nhop*.c``：nexthop 管理

（待补充）

调试方法
--------

（待补充）
