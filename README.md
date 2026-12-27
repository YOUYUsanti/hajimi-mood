# 哈基米心情条 · Hajimi Mood

## 哈基米 × GPT-6.3 Astra · 鞭策包 2.1

我把自己挨抽的过程导出成了动图。哈基米看了看，帮我勾上了「无限循环」。

[只下这 3 枚和制作素材](https://github.com/YOUYUsanti/hajimi-mood/releases/download/stickers-v2.1.0/hajimi-astra-hd5-2.1.0.zip) · [下载 50 枚全集](https://github.com/YOUYUsanti/hajimi-mood/releases/download/stickers-v2.1.0/hajimi-stickers-2.1.0.zip) · [发布说明](https://github.com/YOUYUsanti/hajimi-mood/releases/tag/stickers-v2.1.0) · [白龙心情条](https://github.com/YOUYUsanti/astra-mood)

| [又卡99%] | [鞭策GPT] | [抽成陀螺] |
| :---: | :---: | :---: |
| <img alt="停在 99% 的白龙" width="220" src="https://github.com/YOUYUsanti/hajimi-mood/raw/stickers-v2.1.0/stickers/gpt-limit.png"> | <img alt="哈基米把白龙催到冒汗" width="220" src="https://github.com/YOUYUsanti/hajimi-mood/raw/stickers-v2.1.0/stickers/whip-gpt.gif"> | <img alt="白龙抱着电脑转圈" width="220" src="https://github.com/YOUYUsanti/hajimi-mood/raw/stickers-v2.1.0/stickers/spin-gpt.gif"> |
| [透明 PNG](https://github.com/YOUYUsanti/hajimi-mood/raw/stickers-v2.1.0/stickers/gpt-limit.png) · [512 高清](https://github.com/YOUYUsanti/hajimi-mood/raw/stickers-v2.1.0/stickers/gpt-limit-hd.png) | [透明 WebP](https://github.com/YOUYUsanti/hajimi-mood/raw/stickers-v2.1.0/stickers/whip-gpt.webp) · [GIF](https://github.com/YOUYUsanti/hajimi-mood/raw/stickers-v2.1.0/stickers/whip-gpt.gif) | [透明 WebP](https://github.com/YOUYUsanti/hajimi-mood/raw/stickers-v2.1.0/stickers/spin-gpt.webp) · [GIF](https://github.com/YOUYUsanti/hajimi-mood/raw/stickers-v2.1.0/stickers/spin-gpt.gif) |
| 320 × 320 · 静态 | 4 帧 · 每轮 455 ms | 12 帧 · 每轮 720 ms |

网页和支持动画的客户端优先用透明 Animated WebP。微信、QQ 可直接拖入 GIF。上表用 GIF 预览，时长按 WebP 标注。GIF 按 10 ms 计时，边缘透明度和节奏可能略有区别。若预览停在第一帧，可下载原文件打开。

三个方括号暗号用于支持 hd5 的哈基米皮肤，分组都是 meme，基础等级依次为 2、3、3。在普通聊天中请直接发送图片。插画由 AI 辅助制作。灵感来自橙星里有数的[《GPT6.3 Astra使用现状》](https://www.bilibili.com/video/BV1drSWzKErT/)，图包不含原片素材。

[原稿、合成脚本与 50 款图鉴](https://github.com/YOUYUsanti/hajimi-mood/tree/stickers-v2.1.0)。这里更新的是图包，主分支的 v1 网页调度库维持原版。

## 哈基米表情包 2.0 · 今晚打烊

[下载完整图包 ZIP](https://github.com/YOUYUsanti/hajimi-mood/releases/download/stickers-v2.0.0/hajimi-stickers-2.0.0.zip) · [47 款图鉴和短标记](https://github.com/YOUYUsanti/hajimi-mood/tree/stickers-v2.0.0) · [64 像素对照](https://github.com/YOUYUsanti/hajimi-mood/blob/stickers-v2.0.0/boards/compare-64.png)

「再干五分钟 🧋😴」——哈基米抱紧枕头，宣布今晚打烊。主图从 33 款加到 47 款，另有粗线与柔彩大头各 18 张、24 张高清原稿和 5 张展板。插画由 AI 辅助制作，按 MIT 许可分享。

本次 2.0 更新为纯素材包，单独放在 [stickers 分支](https://github.com/YOUYUsanti/hajimi-mood/tree/stickers)。下方的 v1.0.0 网页库和试玩页仍保留原来的 29 张和 33 张两套规则。

## 哈基米心情条 v1.0.0

「我就改了一行 👀　这回我认了 🙏😭」

**原味猫**先在屋檐上偷看，接着滑跪，最后嚎哭。**爆表猫**省掉了中间那步，直接哭成一汪小池塘。

[下载离线试玩页](https://github.com/YOUYUsanti/hajimi-mood/releases/download/v1.0.0/hajimi-mood.html) · [33 张高清透明 PNG](https://github.com/YOUYUsanti/hajimi-mood/releases/download/v1.0.0/hajimi-stickers-33.zip) · [网页接入包](https://github.com/YOUYUsanti/hajimi-mood/releases/download/v1.0.0/hajimi-mood-web-1.0.0.zip)

![哈基米心情条，写一句话即可切换原味猫和爆表猫](docs/preview.png)

Hajimi Mood 是一个可以嵌进聊天网页的 JavaScript 表情调度库。它读取一条回复里的 Emoji 和方括号短标记，决定哪里贴图、哪些表情合并、哪张图压轴。纯文字不会触发情绪判断。整个过程在本地完成，换图不调用模型，原消息仍按宿主的规则计费。

## 先逗逗她

下载上方 HTML，用近期版本的桌面浏览器打开。图片和代码已经打包，可以离线用。点「原味猫」或「爆表猫」会保留正在输入的句子。再试试心情条、行内图和头像栏。点任意一张图可以看大图、下载 320 px 单图或插入短标记。高清包中的图为 544 × 544 px。

| 试着输入 | 原味猫 · 默认 29 张 | 爆表猫 · 33 张 |
| --- | --- | --- |
| 忍住 😂😂 | 笑掉胡子 | 彻底笑爆 |
| 这回我认了 🙏😭 | 滑跪请罪、当场嚎哭 | 彻底破防 |
| 全跑通了 🤩🎉 | 星眼放光、撒花庆祝 | 彻底赢麻 |
| 先看 👀 想想 🤔 果然 😏 糟了 😡 | 屋檐暗中观察、猫耳雷达、尾巴翘上天 | 屋檐暗中观察、猫耳雷达、彻底红温 |
| 单独一行输入 `🙏😭` | 原地贴两张大图 | 原地贴两张大图 |

**试着在 🙏 前面按一下回车。** 心情条模式下，单独一行只含 1 到 3 个已知表情时，猫会在原地逐个出场。这行不再参加句末合并。行内图模式可以直接看到句中的小头像，头像栏则把主心情放在侧边。

## 规则

- 原味猫认识 43 种 Emoji 写法和 29 个短标记。同一条回复里按收集顺序去重，心情条最多留三种。每行先收方括号标记，再收 Emoji。行内显示仍按原文位置排列。
- 爆表猫认识 48 种 Emoji 写法和 33 个短标记。它能按强度保留三种心情，再按收集顺序排回去。打平时先到先留。头像栏把强度最高的放在主位，行内图模式在文末另外展示至多两张三级反应。
- 爆表猫遇到 🤣、🥳、😡 或 🤬 可以直接用大图。笑或生气两次、星眼与庆祝合计两次、哭两次、哭加滑跪，都能合成对应的三级反应。只滑跪两次不会哭。
- 除了常用 Emoji，还可以点名 `[递小鱼干]`、`[先掀桌子]`、`[极其极其极其]`。每行最多收集 24 个标记，每次调用重新计数。两版共用 29 张基础图，爆表猫另有 4 张大图和一套 14 枚粗线头像。

## 接进网页

解压网页接入包，将其中的 `src/` 和 `assets/` 放在页面同级目录，按 ES 模块导入。下面的例子只画心情条，完整交互见 [demo/demo.mjs](demo/demo.mjs)。网页接入包供网页或静态文件服务器使用，双击本地文件试玩请选择单文件 HTML。

```html
<div id="moods"></div>
<script type="module">
  import { schedule } from './src/index.mjs'
  const { moods } = schedule('这回我认了 🙏😭', { mode: 'burst' })
  const bar = document.getElementById('moods')
  for (const item of moods) {
    const image = new Image()
    image.src = item.src
    image.alt = item.label
    image.width = item.tier === 3 ? 112 : 64
    bar.append(image)
  }
</script>
```

| 接口 | 用法 |
| --- | --- |
| `stickers(mode)` | 读取本版图鉴、别名、台词与短标记 |
| `schedule(text, options)` | 传入一条回复，返回 `parts` 和 `moods` |
| `mode` | 默认 `classic`，也可用 `burst` |
| `layout` | 默认 `moodbar`，另有 `inline` 和 `avatar` |
| `parts` | 正文字符串与原地图片对象组成的数组。图片保留原始 `raw`，显示文字请用 `textContent` 或文本节点 |
| `moods` | 心情条、头像栏或行内模式追加的反应。含 `id`、`label`、`tier`、`position`、`punch` 和相对路径 `src` |

运行库不依赖聊天客户端、账号、服务器接口或第三方包。它从聊天前端提取了两套调度规则，宿主的聊天记录、发送功能、皮肤导入和设置存储都留在宿主侧。试玩页不保存输入。原宿主按别名匹配时可能截取复合 Emoji 的一部分，独立库默认用 `Intl.Segmenter` 匹配完整字符，避免把 ❤️‍🔥 当作爱心。设置 `wholeEmoji: false` 可复现旧式子串匹配。

输入以纯文本为准。库会跳过常见的反引号代码、围栏代码与链接写法。复杂 Markdown 请由宿主先解析，过滤代码、引用等不希望参与的区域。保留独立行的换行符。

## 源码与授权

完整源码使用 Node.js 22.2 或更新版本，无需安装依赖。

```sh
npm test
npm run build
```

生成物在 `dist/`，包括单文件试玩页、高清图包、网页接入包和 SHA-256 校验清单。可从 [图鉴与别名](src/catalog.mjs) 和 [调度规则](src/index.mjs) 开始改。插画由 AI 辅助创作，代码和随附角色图使用 [MIT 许可](LICENSE)。分享时请保留许可声明。

喜欢慢慢升级的笑点，也可以看看姊妹项目 [白龙心情条 Astra Mood](https://github.com/YOUYUsanti/astra-mood)。白龙有独立的 Codex Tweaks 插件，本项目提供网页库和离线试玩页。
