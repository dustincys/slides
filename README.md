# 幻灯片与演示

发布仓库为 `dustincys/slides`，分支为 `master`。默认地址是 https://dustincys.github.io/slides/；当前 CNAME `slide.yanshuo.site` 保留。仓库名是复数 **slides**，不是 `/slide/`。

## 内容与运行资源

- `data-science-engineering/index.html`、`ailab.html`、`gpt2org_elfeed.html` 是三个演示入口，各自加载同目录的 Markdown。保留这些公开路径和 Markdown 中的分页分隔符。
- `assets/js/reveal-deck.js` 维护共同的初始化配置。入口文件只维护各自标题、主题与 Markdown 文件名。
- `data-science-engineering/dist/` 与 `plugin/` 只保留实际使用的 Reveal.js 4.5.0 浏览器发行文件及字体。保留旧运行资源路径，避免已打开页面或缓存入口失效。MIT 许可在 `data-science-engineering/LICENSE`。
- 自定义的紧凑白色主题继续保留。原来的整套框架源码、示例、上游测试与 npm 构建配置从展示仓库移除。
- 根目录的交互图表是已经导出的静态产物；图表数据和内嵌库不改写。四个重复的 `*_files/` 目录没有被导出的页面引用，因此移除。
- 图片使用现有 `dustincys/image-archive` 的月度 release，展示地址使用 `https://media.yanshuo.site/<月份>/img-<SHA256>.<扩展名>`。迁移清单记录原地址、哈希、新地址和仍无法恢复的历史来源。

## 维护和检查

不需要 npm 构建。`.nojekyll` 保证 Markdown 和 Reveal 资源作为静态文件提供。

```sh
python3 scripts/check_static.py
python3 -m http.server 8000
# 打开 http://127.0.0.1:8000/data-science-engineering/
```

浏览器通过 HTTP 获取 Markdown，不要直接用 `file://` 打开演示。修改页面后检查三份演示的前进/后退、页码 hash、代码高亮、演讲者视图，并检查图片清单中的代理地址。

## 自动浏览器检查

运行资源本身不需要 npm 构建；npm 依赖只用于测试。CI 使用 Chromium 和 Firefox，分别测试桌面、手机视口中的演示导航与共享字体加载。字体回归夹具直接读取本次 CN 修复提交中的实际 CSS 和门户原字体，不模拟字体响应。

```sh
npm ci
npx playwright install chromium firefox
python3 scripts/prepare_font_fixture.py
npm test
```

每个浏览器检查都保留截图报告。外部 Font Awesome kit 在测试中被隔离；图片已另行通过真实代理 GET 和 SHA256 核对。

根目录的小型旧图标和 `code_backup.png` 也已归档，但保留原公开文件路径用于兼容旧链接。`gift.html` 中用于 canvas 的内嵌 PNG 保留原样，归档副本记录在清单中。15 个早期测序资料图源当前无法取得，保留原引用并逐项记录失败原因；不会用无法验证的图片替换。

旧天气嵌入页原本缺少服务商的 `embed.min.js`，静态检查将其单独报告。旧 Slidy 演示的 W3C 资源改用 HTTPS，退休的 MathJax CDN 改为完整的 2.7.1 发行地址。四份 Plotly 导出和粒子动画页面均保留原始内容。
