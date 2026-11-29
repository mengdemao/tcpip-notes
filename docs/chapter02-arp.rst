第 2 章 ARP：地址解析协议
=========================

本章讲解 ARP 协议原理，对照 FreeBSD 15 源码分析地址解析实现，并给出抓包样例与调试方法。

协议原理
--------

（待补充：ARP 报文格式、地址解析流程、ARP 缓存与超时、代理 ARP）

抓包样例
--------

（待补充：tcpdump 抓包输出与逐行分析）

流程图
------

图表源文件位于 ``_static/diagrams/``。示例（占位，待替换为完整流程图）：

.. mermaid::

   sequenceDiagram
       participant S as 发送方
       participant T as 目标主机
       S->>T: ARP Request（广播）
       T-->>S: ARP Reply（单播）

FreeBSD 15 源码解析
-------------------

- ``sys/netinet/if_ether.c``：arpresolve、ARP 输入处理
- ``sys/net/if_llatbl.c``：链路层地址表（LLE）

（待补充）

调试方法
--------

（待补充）
