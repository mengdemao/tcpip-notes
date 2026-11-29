# Sphinx 配置
# https://www.sphinx-doc.org/en/master/usage/configuration.html

project = 'TCP/IP 详解：FreeBSD 15 协议栈笔记'
copyright = '2026, Meng Demao'
author = 'Meng Demao'
release = '0.1'

extensions = [
    'sphinxcontrib.mermaid',
]

exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']

language = 'zh_CN'
