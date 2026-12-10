# longe — 静态博客（可直接上传 GitHub Pages）

纯静态站点，没有构建步骤、没有数据库、没有后端。
文件夹里每一个 `.html` 都是手写的，改完刷新浏览器就能看到效果；
把整个文件夹推到 GitHub，Pages 直接就能跑。

---

## 一、仓库结构

```
longe.github.io/
├── index.html                 首页：主图 + 文章卡片网格
├── archive.html               归档（14 条）
├── 404.html                   自定义 404 页
├── .nojekyll                  【关键】空文件，告诉 GitHub Pages 别用 Jekyll 处理
├── .gitignore                 忽略 .DS_Store 等
├── README.md                  本文件
├── favicon.ico                浏览器标签页图标
│
├── css/
│   ├── notes.css              站点外壳样式（导航 / 首页 / 卡片 / 归档 / 页脚）★自己改的多半在这
│   ├── default.css            原模板正文排版 ★别删，删了文章排版就散
│   ├── sticky-footer-navbar.css
│   └── bootstrap-carousel.css
│
├── bootstrap/                 Bootstrap 2 的 CSS/JS ★别删，页面骨架靠它
├── fonts/                     Computer Modern 字体（正文衬线）★别删，删了数学与正文会掉字体
├── highlight/                 代码高亮样式 ★别删，文章里的代码块靠它
├── js/
│   ├── footnotes.js           脚注气泡 ★别删，文章脚注靠它
│   ├── toc.js                 目录
│   ├── bootstrap-carousel.js
│   └── analytics.js           已停用（不再引用）
│
├── images/
│   ├── zhangdaqian-shizhu.png 首页主图（1199×4134 原尺寸无损）
│   └── post-covers/           卡片备用封面（原站用过的图）
│
├── posts/                     14 篇文章，每篇一个文件夹 + 自己的 img/
│   ├── 2014-03-NN-Manifolds-Topology/
│   ├── ...
│   └── 2020-05-University/
│
├── notes/                     3 篇笔记（不在首页出现，但有直链）
└── personal/                  1 篇随笔（不被首页引用）
```

**图例**：★ 标记的是「删了会坏」的目录/文件，其余都是内容，可以自由增删。

总大小约 118 MB，最大单文件 7.7 MB，远低于 GitHub 单文件 100 MB 的上限。

---

## 二、上传到 GitHub Pages

### 1. 建仓库，名字很重要

| 仓库名 | 最终网址 |
|---|---|
| `<你的用户名>.github.io` | `https://<你的用户名>.github.io` （根域名，**推荐**，和 colah.github.io 一样） |
| 任意名字，比如 `blog` | `https://<你的用户名>.github.io/blog/` |

两种都能用，站内全是相对路径，**换到子路径也不用改任何代码**。

### 2. 推代码

先把 zip 解压，进到 `longe.github.io` 这一层（能看到 `index.html` 的那一层），然后：

```bash
git init
git add .
git commit -m "init: longe blog"
git branch -M main
git remote add origin https://github.com/<你的用户名>/<仓库名>.git
git push -u origin main
```

### 3. 打开 Pages

仓库 → Settings → Pages → Source 选 **Deploy from a branch** →
Branch 选 `main`，目录选 **/ (root)** → Save。

等 1–3 分钟，访问 `https://<你的用户名>.github.io` 即可。

> 如果你以后买了域名：Pages 页面里填 Custom domain，仓库根目录会自动生成 `CNAME` 文件，
> 记得把它 commit 进去，否则下次推送会被覆盖掉。

### 4. 以后更新文章

```bash
git add .
git commit -m "new post: xxx"
git push
```

推上去自动重新发布，不用手动点任何按钮。

---

## 三、四个容易踩的坑（都已提前处理好）

1. **`.nojekyll`**：GitHub Pages 默认会跑一遍 Jekyll。Jekyll 会忽略 `_` 开头的目录、也会解析
   `{{ }}` 之类语法，碰上这种手写站点容易把页面搞坏。根目录那个空的 `.nojekyll` 就是用来关掉它的，
   **别删，也别在 GitHub 网页上编辑时把它弄丢**。
2. **大小写敏感**：GitHub Pages 是 Linux，`img/Fig.png` 和 `img/fig.png` 是两张不同的图。
   本地 macOS 不区分大小写，所以本地能开、线上 404 的情况几乎都是这个原因。已检查过全站引用，当前一致。
3. **不要直接把 zip 传上去**：GitHub 不会解压，必须先解压再 `git push`。
4. **单文件 100 MB / 仓库建议 < 1 GB**：当前 118 MB 很安全。以后加视频、大 GIF 建议放到
   外部（YouTube / B 站 / 图床）再嵌入，不要直接塞进仓库。

---

## 四、日常维护

### 加一篇新文章

1. 复制任意一个 `posts/2014-xx-某篇/` 文件夹，改名成 `posts/2026-12-新文章/`。
2. 打开里面的 `index.html`：`<h1>` 改成标题、`<div class="info">` 改日期、`<title>` 改掉、
   正文换成你的内容，图片放同目录 `img/` 下。
3. 首页 `index.html` 的卡片网格里加一张卡（放最前面就是最新）：

```html
<a class="sq-card" href="posts/2026-12-新文章/">
    <span class="sq-card-figure"><img src="posts/2026-12-新文章/img/封面图.png" alt="" /></span>
    <span class="sq-card-body">
        <span class="sq-card-title">你的标题</span>
        <span class="sq-card-meta"><span>2026 · 12</span><span>标签</span></span>
    </span>
</a>
```

4. `archive.html` 的 `<ul>` 里也加一条 `<li class="post_item">`。

### 改站点名

出现在 `index.html` 的 `.sq-brand`、`<h1>`、`<title>`，以及 `archive.html`、`404.html`、各篇文章里的 `.sq-brand`。
编辑器全局替换 `longe` → 你的名字（约 50 个文件，一次搞定）。

### 换主图

把新图放进 `images/`，改 `css/notes.css` 里两处 `url("../images/zhangdaqian-shizhu.png")`
（`.sq-hero` 和移动端 media query 各一处）。图不压缩、不裁切：
桌面按「高度撑满一屏、宽度自适应」，手机以原比例排在标题下方。
想放大缩小改 `background-size: auto 100%`。

### 首页卡片图

缩略图取文章自己的图（或 `images/post-covers/`），`object-fit: contain`，不裁切、留白居中。
桌面 3 列 / 平板 2 列 / 手机 1 列。
两篇没有配图的随笔（2020 University、2019 Collaboration）用年份数字占位，
换成图片时把 `<span class="sq-year">2020</span>` 替换成 `<img src="...">`，
并去掉外层 `sq-card` 上的 `sq-card--note` 类。

---

## 五、相对原站做了哪些改动

**没动的**：14 篇文章的正文、图片、脚注、More Posts 区块，一字未改（md5 逐篇核对过）。

**动了的**：

- 删除 About / Contact 页面与导航入口、作者人像照片（`images/portrait-*`）
- 删除 Google Analytics 统计代码（全站 42 处）
- 旧导航（含 font-awesome 图标）换成极简导航；页脚改成一行灰字
- 首页重写：主图 + 卡片网格；新增 `css/notes.css` 作为独立外壳样式
- 字体：外壳英文 Helvetica Neue（无衬线），中文楷体；文章正文保留原 Computer Modern
- 配色：纯白底、`#1A1A1A` 墨色、`#8A8A8A` 灰、`#A33A2E` 印章红作唯一强调色
- MathJax 从已停服的 `cdn.mathjax.org` 换到 `cdn.jsdelivr.net`（否则公式全是裸的 `\(A\)`）
- 归档页补齐到 14 条（原站漏登 5 篇）
- 删除未被任何页面引用的 `DeepIntro/`（85 MB reveal.js 幻灯片）与 `js/MathBox.js`（5.3 MB）
  —— 想找回原站那份幻灯片，从原始 `colah.github.io.zip` 里把这个目录解出来放回根目录即可

---

## 六、原站遗留的失效链接（按「文章不动」原则保留）

`posts/2015-01-*/` 里两个 tags 链接、`posts/2015-02-*/` 里两个 tags 链接、
`posts/2014-10-*/` 里两个 data js、`posts/2014-03-*/` 里一个相对锚点。
这些在原始包里就是坏的，与本次改动无关；点开会落到 404 页。

---

## 七、其他托管方式

- **Vercel / Netlify**：拖文件夹进去，Build command 留空，Output directory 填 `.`
- **自己的服务器**：整个文件夹丢到 Nginx / Apache 的 web 根目录即可
- **对象存储**（OSS / COS / S3）：开启静态网站托管，默认首页 `index.html`、错误页 `404.html`