# 本地标题字体

`lxgw-wenkai-headings.woff2` 是霞鹜文楷 Regular 的网页标题子集，使用 SIL Open Font License 1.1；完整授权文本见 [`OFL.txt`](OFL.txt)。当前文件为 12,800 字节、静态字重 400，WOFF2 cmap 覆盖 53 个 Unicode 码位。它只适用于本项目当前模块标题，不是完整字体。

当前字体文件的精确 CSS 覆盖范围：

```css
unicode-range: U+3002, U+4E00, U+4E0B, U+4E1C, U+4E86, U+4E8E, U+4E9B, U+4F5C, U+4F60, U+4F8B, U+4FBF, U+4FDD, U+505A, U+516C, U+5173, U+5199, U+53E5, U+5427, U+54C1, U+5728, U+5750, U+597D, U+5C0F, U+5F00, U+5F20, U+5F55, U+6211, U+6280, U+6301, U+6587, U+6700, U+672F, U+6765, U+6B22, U+6B63, U+6D3B, U+6F14, U+751F, U+7559, U+7684, U+793A, U+7AE0, U+7B7E, U+7CFB, U+8054, U+897F, U+8A00, U+8BB0, U+8BDD, U+8FCE, U+8FD1, U+8FD9, U+FF0C;
```

## 重新构建

从 [lxgw/LxgwWenKai](https://github.com/lxgw/LxgwWenKai) 官方仓库取得 `fonts/TTF/LXGWWenKai-Regular.ttf`。字体源文件和构建工具不属于本项目，不要提交它们。

构建脚本需要 Python 3.10 或更新版本，以及可选开发工具 `fonttools` 与 `brotli`，不需要也不会安装生产依赖。可在系统临时目录建立独立虚拟环境；以下为 PowerShell 示例：

```powershell
$fontEnv = Join-Path $env:TEMP 'qingyu-font-tools'
python -m venv $fontEnv
& (Join-Path $fontEnv 'Scripts/python.exe') -m pip install fonttools brotli
$fontSource = Read-Host '官方 LXGW WenKai Regular TTF 文件路径'
& (Join-Path $fontEnv 'Scripts/python.exe') scripts/build-heading-font.py --source $fontSource
```

脚本扫描根目录 HTML 中的 `h2` 和固定模块标签，写出 `assets/fonts/lxgw-wenkai-headings.woff2`，并报告静态字重、覆盖码位、文件大小和精确 `unicode-range`。脚本不会修改 CSS。改动标题后，将新范围同步到 `site.css` 的 `@font-face`，同时更新本页的覆盖范围与文件大小，确认新增字符在源字体 cmap 中，再检查浏览器渲染和回退效果。

---

# 文章手绘标题与局部手写字体

- `excalifont-regular.woff2`：Excalifont Regular（Excalidraw 手绘拉丁/数字/符号字体，SIL Open Font License 1.1），52,296 字节，静态字重 400，用于替换站内 `--hand` 装饰手写体，并与 `Xiaolai` 组合用于文章页 `--article-hand`。
- `xiaolai-article-headings.woff2`：小赖字体（Xiaolai Regular，SIL Open Font License 1.1，源自 [lxgw/kose-font](https://github.com/lxgw/kose-font)）的文章标题、二级小标题、图注与引用块网页子集。当前文件为 81,468 字节、静态字重 400，WOFF2 cmap 覆盖 446 个 Unicode 码位；仅用于文章页标题（`.post-title`）、小标题（`.post-section h2`）、图注（`figcaption`）与引用块（`.post-content blockquote`），不是完整字体。

当前 `xiaolai-article-headings.woff2` 的精确 CSS 覆盖范围：

```css
unicode-range: U+0020, U+0025, U+0028-0029, U+002D, U+002F, U+0031-0035, U+0038, U+0041-0042, U+0044, U+0048-0049, U+004B-004D, U+0050-0057, U+0061-0069, U+006B-006C, U+006E-0070, U+0072-0075, U+0077, U+0079, U+201C-201D, U+2192, U+3001-3002, U+300A-300B, U+4E00, U+4E09-4E0B, U+4E0D-4E0E, U+4E22, U+4E24, U+4E2A, U+4E32, U+4E3A-4E3B, U+4E48, U+4E4B, U+4E5F, U+4E86, U+4E8B-4E8C, U+4E8E, U+4E92, U+4E94, U+4E9B, U+4EA4, U+4EAB, U+4EBA, U+4EC0, U+4ECD-4ECE, U+4EE3, U+4EE5, U+4EF6-4EF7, U+4EFB, U+4EFD, U+4F18, U+4F1A, U+4F46, U+4F4D, U+4F4F, U+4F59, U+4F5C, U+4F7F, U+4F9B, U+4FDD, U+4FE1, U+5019, U+503C, U+505A, U+505C, U+508D, U+50CF, U+5148, U+5165, U+5171, U+5173, U+5178, U+5185, U+518D, U+5199, U+51B3, U+51E0, U+5206, U+5212, U+5219, U+5224, U+522B, U+5230, U+5236-5237, U+524D, U+529B, U+52A0-52A1, U+52A8, U+5316, U+533A, U+534A, U+5355, U+5386, U+538B, U+539F, U+53BB, U+53C2, U+53CC, U+53D6, U+53D8, U+53E3, U+53E5, U+53EC, U+53EF, U+53F2, U+5404, U+5408, U+540C-540E, U+542F, U+5462, U+5468, U+548C, U+54EA, U+56DB, U+56DE, U+56E2, U+56FE, U+5728, U+5730, U+5761, U+578B, U+57FA, U+5883, U+589E, U+5904, U+590D, U+591A, U+5927, U+5929, U+597D, U+5982, U+59CB, U+5B50, U+5B57-5B58, U+5B66, U+5B83, U+5B8C, U+5B9A, U+5B9E, U+5BA1, U+5BB9, U+5BDF, U+5BF9, U+5C0F, U+5C11, U+5C31, U+5C40, U+5C42, U+5C4F, U+5C55, U+5D29, U+5DF1-5DF2, U+5E38, U+5E76, U+5E8F, U+5E93, U+5E95, U+5EFA, U+5F00, U+5F02, U+5F04, U+5F0F, U+5F15, U+5F20, U+5F84-5F85, U+5F97, U+5FD7, U+5FEB, U+5FF5, U+6001, U+600E, U+601D, U+6027, U+606F, U+60F3, U+610F, U+611F, U+6162, U+61C2, U+6210-6211, U+6237, U+624D, U+6253, U+6263, U+6267, U+6279, U+627E, U+628A, U+62C5-62C6, U+62CD, U+62E9, U+6301-6302, U+636E, U+6389, U+6392, U+63A5, U+63A8, U+63D0, U+6458, U+64CD, U+6536, U+653E, U+6545, U+6548, U+6559, U+655B, U+6570, U+6574, U+6587, U+6599, U+65AD, U+65B0, U+65B9, U+65E5, U+65F6, U+660E, U+6613, U+662F, U+6655, U+665A, U+66F4, U+6700, U+6709, U+670D, U+671F, U+672A, U+672C, U+673A, U+6761, U+6765, U+6784, U+679C, U+67B6, U+67D3, U+67E5, U+6811, U+6837, U+68C0, U+695A, U+697C, U+6982, U+6A21, U+6B21, U+6B65, U+6BB5, U+6BCF, U+6BD4, U+6C34, U+6C61, U+6CBF, U+6CD5, U+6CE8, U+6D3B, U+6D3E, U+6D41, U+6D4B, U+6D88, U+6E05, U+6E83, U+6E90, U+6F14, U+70B9, U+7136, U+7167, U+72B6, U+72EC, U+73AF, U+7406, U+7528, U+7531, U+753B, U+754C, U+7559, U+767D, U+7684, U+76D8, U+76F4, U+76F8, U+7701, U+770B, U+771F, U+7740, U+77E5, U+7801, U+786E, U+78E8, U+793A, U+79EF, U+7A0B, U+7A33, U+7A7A, U+7A81, U+7A84, U+7ACB, U+7AE0, U+7AEF, U+7B14, U+7B2C, U+7B49, U+7B97, U+7CFB, U+7D22, U+7D2F, U+7EA7, U+7EB8, U+7EBF, U+7EC4, U+7ECF, U+7ED3, U+7ED5, U+7ED9, U+7EDF, U+7EE7, U+7EED, U+7F18, U+7F29, U+7F6E, U+8003, U+804A, U+8054, U+80CC, U+80FD, U+810F, U+81EA, U+8349, U+884C, U+8868, U+8981, U+89C1-89C2, U+89C4, U+89E3, U+8BA1-8BA2, U+8BA4, U+8BA9, U+8BB0, U+8BBA, U+8BBF-8BC0, U+8BCD, U+8BD5, U+8BDD, U+8BE2, U+8BE5, U+8BF4, U+8BFB, U+8C01, U+8D1F, U+8D23, U+8D26, U+8D44, U+8D70, U+8D77, U+8DC3, U+8DD1, U+8DEF, U+8FB9, U+8FBE, U+8FC7, U+8FD0-8FD1, U+8FD8-8FD9, U+8FDB, U+8FDE, U+9000, U+9009, U+9010, U+901A, U+90A3, U+90E8, U+90FD, U+91CC-91CD, U+91CF, U+94FE, U+9501, U+957F, U+95ED-95EE, U+95F4, U+9605, U+961F, U+9632, U+9699, U+969C, U+9700, U+9760, U+9762, U+9875, U+987A, U+9898, U+98CE, U+FF0C, U+FF1A, U+FF1F;
```

## 重新构建全站小赖子集

全站现使用 `xiaolai-site.woff2` 搭配 Excalifont。此前的文章标题子集保留为历史资产，不再由 CSS 引用。新增界面文案、文章标题或摘要后，先运行 `node scripts/build-articles.mjs`，再重建全站小赖子集。脚本收集页面界面文字与文章标题等手写内容，不为正文段落抽字；未覆盖的字会使用系统回退字体。

```powershell
$fontEnv = Join-Path $env:TEMP 'qingyu-font-tools'
python -m venv $fontEnv
& (Join-Path $fontEnv 'Scripts/python.exe') -m pip install fonttools brotli
$xiaolaiSource = Read-Host 'Xiaolai-Regular.ttf 文件路径'
& (Join-Path $fontEnv 'Scripts/python.exe') scripts/build-article-heading-font.py --source $xiaolaiSource
```
