#!/usr/bin/env python3
"""Use the actual font-fix CSS and the original shared fonts for browser regression checks."""
from pathlib import Path
import urllib.request
ROOT=Path(__file__).resolve().parents[1]
FIXTURE=ROOT/'_preview'
files={
 'cn/media/css/fonts.css':'https://raw.githubusercontent.com/dustincys/cn/dd23af37c5df331c7548fcacab29ee0c48b2d590/media/css/fonts.css',
 'fontmin/SentyPea-ysc.woff2':'https://raw.githubusercontent.com/dustincys/dustincys.github.com/05b8a6b66dd35cec527165912f4db984ca76459d/fontmin/SentyPea-ysc.woff2',
 'fontmin/SentySnowMountain-ysc.woff2':'https://raw.githubusercontent.com/dustincys/dustincys.github.com/05b8a6b66dd35cec527165912f4db984ca76459d/fontmin/SentySnowMountain-ysc.woff2'
}
for name,url in files.items():
 target=FIXTURE/name;target.parent.mkdir(parents=True,exist_ok=True)
 with urllib.request.urlopen(url,timeout=30) as response:target.write_bytes(response.read())
page=FIXTURE/'cn/font-check.html';page.parent.mkdir(parents=True,exist_ok=True)
page.write_text('''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><link rel="stylesheet" href="/cn/media/css/fonts.css"></head><body><h1 style="font-family:SentySnow">石见 石页</h1><nav style="font-family:SentyPea">博客 软件 幻灯片 发表文章 链接 书</nav></body></html>''')
print('Prepared actual shared-font CSS and WOFF2 files')
