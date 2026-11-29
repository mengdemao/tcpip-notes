TCP/IP 详解：FreeBSD 15 协议栈笔记
====================================

《TCP/IP详解 卷1：协议》与《TCP/IP详解 卷2：实现》的重构笔记：原理与源码合并对照，
不再拆分原理卷、实现卷。基准为 **FreeBSD 15 内核协议栈** （netinet），
并配套用户态移植方案（学习调试用途）。

.. toctree::
   :maxdepth: 2
   :caption: 正文

   preface
   chapter01-link-base
   chapter02-arp
   chapter03-ip
   chapter04-icmp
   chapter05-udp
   chapter06-tcp
   chapter07-routing
   chapter08-porting

.. toctree::
   :maxdepth: 2
   :caption: 附录

   appendix/freebsd-src-map
   appendix/debug-tools
   appendix/capture-examples
   appendix/glossary
   appendix/userland-build
