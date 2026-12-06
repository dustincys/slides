#!/usr/bin/env python3
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlsplit,unquote
ROOT=Path(__file__).resolve().parents[1]
class Handler(SimpleHTTPRequestHandler):
 def translate_path(self,url):
  path=unquote(urlsplit(url).path).lstrip('/')
  base=ROOT/'_preview' if path.startswith(('cn/','fontmin/')) else ROOT
  target=(base/path).resolve()
  if not target.is_relative_to(base.resolve()):return str(ROOT/'__missing__')
  return str(target)
 def log_message(self,*args):pass
ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
