术语表
======

.. glossary::

   mbuf
      BSD 内核网络栈的内存缓冲区结构，用于在内核各层之间传递网络数据。

   ifnet
      FreeBSD 内核网络接口的抽象结构体，统一管理各类网卡设备。

   netinet
      FreeBSD 内核 IPv4 协议栈实现目录（``sys/netinet``）。

   FIB
      Forwarding Information Base，转发信息库；FreeBSD 支持多路由域（multi-FIB）。

   LLE
      Link-Level Entry，链路层地址表条目，ARP 缓存在现代 FreeBSD 中的实现载体。

   PCB
      Protocol Control Block，协议控制块（如 inpcb、tcpcb）。

   inpcb
      IPv4 协议控制块，关联 socket 与传输层协议（TCP/UDP）状态。

   tcpcb
      TCP 协议控制块，保存 TCP 连接状态（序列号、窗口、定时器等）。
