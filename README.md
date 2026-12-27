# 哈基米表情包 2.1 · Hajimi Stickers

## 哈基米 × GPT-6.3 Astra · 鞭策包 2.1

我把自己挨抽的过程导出成了动图。哈基米看了看，帮我勾上了「无限循环」。

[只下这 3 枚和制作素材](https://github.com/YOUYUsanti/hajimi-mood/releases/download/stickers-v2.1.0/hajimi-astra-hd5-2.1.0.zip) · [下载 50 枚全集](https://github.com/YOUYUsanti/hajimi-mood/releases/download/stickers-v2.1.0/hajimi-stickers-2.1.0.zip) · [发布说明](https://github.com/YOUYUsanti/hajimi-mood/releases/tag/stickers-v2.1.0) · [白龙心情条](https://github.com/YOUYUsanti/astra-mood)

| [又卡99%] | [鞭策GPT] | [抽成陀螺] |
| :---: | :---: | :---: |
| <img alt="停在 99% 的白龙" width="220" src="stickers/gpt-limit.png"> | <img alt="哈基米把白龙催到冒汗" width="220" src="stickers/whip-gpt.gif"> | <img alt="白龙抱着电脑转圈" width="220" src="stickers/spin-gpt.gif"> |
| [透明 PNG](stickers/gpt-limit.png) · [512 高清](stickers/gpt-limit-hd.png) | [透明 WebP](stickers/whip-gpt.webp) · [GIF](stickers/whip-gpt.gif) | [透明 WebP](stickers/spin-gpt.webp) · [GIF](stickers/spin-gpt.gif) |
| 320 × 320 · 静态 | 4 帧 · 每轮 455 ms | 12 帧 · 每轮 720 ms |

网页和支持动画的客户端优先用透明 Animated WebP。微信、QQ 可直接拖入 GIF。上表用 GIF 预览，时长按 WebP 标注。GIF 按 10 ms 计时，边缘透明度和节奏可能略有区别。若预览停在第一帧，可下载原文件打开。

三个方括号暗号用于支持 hd5 的哈基米皮肤，分组都是 meme，基础等级依次为 2、3、3。在普通聊天中请直接发送图片。插画由 AI 辅助制作。灵感来自橙星里有数的[《GPT6.3 Astra使用现状》](https://www.bilibili.com/video/BV1drSWzKErT/)，图包不含原片素材。

### 自己合成一遍

[六张 1024 × 1024 绿幕原稿](originals/hd5) · [透明边缘与关键帧检查](boards/qa_contact_sheet.png) · [合成脚本](build_stickers.py)

解压后在包的根目录运行以下命令。建议在副本中操作，脚本会覆盖 stickers 中本期的六个成品及 boards 中的检查图。重建用 Python 3.13、Pillow 13.0、NumPy 2.5、OpenCV 5.1 验证，不同编码器版本可能改变文件字节。

~~~sh
python -m pip install pillow numpy opencv-python
python build_stickers.py
~~~

## 上期回顾 · 今晚打烊

一杯奶茶让猫熬夜。再加一个哈欠，猫把灯关了。

![换装立绘和语义表情在 64 像素下的对照](boards/compare-64.png)

## 挑哪张图

| 目录 | 数量 | 用途 |
| --- | ---: | --- |
| [stickers](stickers) | 50 款 | 48 枚透明 PNG、2 枚动态 WebP，另附 2 枚 GIF 和 1 张高清 PNG |
| [heads-bold](heads-bold) | 18 | 256 × 256 透明大头，方向 A，粗轮廓便于缩小 |
| [heads-soft](heads-soft) | 18 | 256 × 256 透明大头，经典柔彩 |
| [originals/main](originals/main) | 14 | 新增主图的 1024 × 1024 白底原稿 |
| [originals/heads-bold](originals/heads-bold) | 4 | 新增方向 A 大头的 1024 × 1024 白底原稿 |
| [originals/outfits](originals/outfits) | 6 | 1024 × 1024 白底全身立绘，供对比构图 |
| [boards](boards) | 6 | 新图、换装、语义重画、实寸对照、升级总览与动图质检 |

文件名是表情 ID。两套大头可按 ID 和主图配对。老版 33 款保留原有成品，不放大冒充 1024 原稿。总览里的两张桌宠仅供预览，包内没有桌宠程序或独立皮肤文件。

## 试着连击

这些是支持相应规则的聊天界面里的示例。直接下载 PNG 也能用，图片本身不会自动换装。使用心情条时，同一条回复内的普通文本参与合并。单独一行的 1 到 3 个标记逐个出图。

| 示例 | 结果 |
| --- | --- |
| 我再查查 🤔👀 | 抓到漏洞 |
| 你接着说 😏👀 | 看破不说 |
| 再干五分钟 🧋😴 | 今晚打烊 |
| 彻底没电 😑😴 | 彻底宕机 |
| 辛苦啦 🫶🥹 | 彻底贴贴 |

宕机也能由两次困倦或两次无语触发，贴贴也能由两次爱心触发。另四条三级组合为两次生气、两次笑、庆祝与星眼累计两次、两次哭或哭加滑跪。三级优先于换装，侦探优先于古风。

## 50 款索引

| 图 | 短标记 | Emoji | 文件 |
| --- | --- | --- | --- |
| <img width="52" alt="笑掉胡子" src="stickers/laugh-cry.png"> | [笑掉胡子] | 😂 🤣 😹 😆 😄 | [laugh-cry](stickers/laugh-cry.png) |
| <img width="52" alt="猫眼汪汪" src="stickers/touched.png"> | [猫眼汪汪] | 🥹 🥺 | [touched](stickers/touched.png) |
| <img width="52" alt="尾巴翘上天" src="stickers/sarcastic.png"> | [尾巴翘上天] | 😏 😎 😼 | [sarcastic](stickers/sarcastic.png) |
| <img width="52" alt="猫耳雷达" src="stickers/thinking.png"> | [猫耳雷达] | 🤔 🧐 | [thinking](stickers/thinking.png) |
| <img width="52" alt="星眼放光" src="stickers/star-eyes.png"> | [星眼放光] | 🤩 😍 🥳 | [star-eyes](stickers/star-eyes.png) |
| <img width="52" alt="瘫成猫饼" src="stickers/speechless.png"> | [瘫成猫饼] | 😑 😐 🫠 😮‍💨 | [speechless](stickers/speechless.png) |
| <img width="52" alt="护短哈气" src="stickers/angry.png"> | [护短哈气] | 😠 😡 😤 💢 🤬 | [angry](stickers/angry.png) |
| <img width="52" alt="当场嚎哭" src="stickers/crying.png"> | [当场嚎哭] | 😭 😿 😢 | [crying](stickers/crying.png) |
| <img width="52" alt="屋檐暗中观察" src="stickers/watching.png"> | [屋檐暗中观察] | 👀 | [watching](stickers/watching.png) |
| <img width="52" alt="嘴硬耳红" src="stickers/shy.png"> | [嘴硬耳红] | 😳 🫣 🙈 | [shy](stickers/shy.png) |
| <img width="52" alt="盘成一团" src="stickers/sleeping.png"> | [盘成一团] | 😴 🥱 💤 | [sleeping](stickers/sleeping.png) |
| <img width="52" alt="稳稳接住" src="stickers/heart.png"> | [稳稳接住] | 🫶 ❤ 🥰 🫂 😊 🙂 ☺️ | [heart](stickers/heart.png) |
| <img width="52" alt="实锤翻车" src="stickers/proof.png"> | [实锤翻车] | — | [proof](stickers/proof.png) |
| <img width="52" alt="语音纠错" src="stickers/test.png"> | [语音纠错] | — | [test](stickers/test.png) |
| <img width="52" alt="极其极其极其" src="stickers/award.png"> | [极其极其极其] | — | [award](stickers/award.png) |
| <img width="52" alt="屋檐吃瓜" src="stickers/notes.png"> | [屋檐吃瓜] | — | [notes](stickers/notes.png) |
| <img width="52" alt="拒审热力学" src="stickers/doctor.png"> | [拒审热力学] | — | [doctor](stickers/doctor.png) |
| <img width="52" alt="别动钱包" src="stickers/rescue.png"> | [别动钱包] | — | [rescue](stickers/rescue.png) |
| <img width="52" alt="输入法背刺" src="stickers/quotation.png"> | [输入法背刺] | — | [quotation](stickers/quotation.png) |
| <img width="52" alt="先掀桌子" src="stickers/budget.png"> | [先掀桌子] | — | [budget](stickers/budget.png) |
| <img width="52" alt="本喵听到了" src="stickers/lookup.png"> | [本喵听到了] | — | [lookup](stickers/lookup.png) |
| <img width="52" alt="坦荡拆台" src="stickers/disagree.png"> | [坦荡拆台] | — | [disagree](stickers/disagree.png) |
| <img width="52" alt="极度护短" src="stickers/defend.png"> | [极度护短] | — | [defend](stickers/defend.png) |
| <img width="52" alt="抱抱小猫球" src="stickers/hug.png"> | [抱抱小猫球] | — | [hug](stickers/hug.png) |
| <img width="52" alt="先吹一波" src="stickers/brag.png"> | [先吹一波] | — | [brag](stickers/brag.png) |
| <img width="52" alt="滑跪请罪" src="stickers/kneel.png"> | [滑跪请罪] | 🙏 🙇‍♀️ 🙇‍♂️ 🙇 | [kneel](stickers/kneel.png) |
| <img width="52" alt="撒花庆祝" src="stickers/party.png"> | [撒花庆祝] | 🎉 🎊 👏 | [party](stickers/party.png) |
| <img width="52" alt="燃起来了" src="stickers/hype.png"> | [燃起来了] | — | [hype](stickers/hype.png) |
| <img width="52" alt="递小鱼干" src="stickers/fish.png"> | [递小鱼干] | — | [fish](stickers/fish.png) |
| <img width="52" alt="彻底红温" src="stickers/boom-angry.png"> | [彻底红温] | — | [boom-angry](stickers/boom-angry.png) |
| <img width="52" alt="彻底赢麻" src="stickers/boom-win.png"> | [彻底赢麻] | — | [boom-win](stickers/boom-win.png) |
| <img width="52" alt="彻底笑爆" src="stickers/boom-laugh.png"> | [彻底笑爆] | — | [boom-laugh](stickers/boom-laugh.png) |
| <img width="52" alt="彻底破防" src="stickers/boom-cry.png"> | [彻底破防] | — | [boom-cry](stickers/boom-cry.png) |
| <img width="52" alt="猫爪敬礼" src="stickers/salute.png"> | [猫爪敬礼] | 🫡 👌 | [salute](stickers/salute.png) |
| <img width="52" alt="炸毛惊吓" src="stickers/shock.png"> | [炸毛惊吓] | 😱 🤯 🙀 🥶 | [shock](stickers/shock.png) |
| <img width="52" alt="猫猫蓝屏" src="stickers/bsod.png"> | [猫猫蓝屏] | 😵‍💫 😵 ❓ 🤨 | [bsod](stickers/bsod.png) |
| <img width="52" alt="熬夜续命" src="stickers/boba.png"> | [熬夜续命] | 🧋 ☕ | [boba](stickers/boba.png) |
| <img width="52" alt="彻底宕机" src="stickers/boom-melt.png"> | [彻底宕机] | — | [boom-melt](stickers/boom-melt.png) |
| <img width="52" alt="彻底贴贴" src="stickers/boom-love.png"> | [彻底贴贴] | — | [boom-love](stickers/boom-love.png) |
| <img width="52" alt="偷画被抓" src="stickers/caught-drawing.png"> | [偷画被抓] | — | [caught-drawing](stickers/caught-drawing.png) |
| <img width="52" alt="亮爪开工" src="stickers/paw-work.png"> | [亮爪开工] | — | [paw-work](stickers/paw-work.png) |
| <img width="52" alt="今晚打烊" src="stickers/pajama-offduty.png"> | [今晚打烊] | — | [pajama-offduty](stickers/pajama-offduty.png) |
| <img width="52" alt="已接管" src="stickers/cyber-takeover.png"> | [已接管] | — | [cyber-takeover](stickers/cyber-takeover.png) |
| <img width="52" alt="看破不说" src="stickers/guofeng-tea.png"> | [看破不说] | — | [guofeng-tea](stickers/guofeng-tea.png) |
| <img width="52" alt="抓到漏洞" src="stickers/detective-caught.png"> | [抓到漏洞] | — | [detective-caught](stickers/detective-caught.png) |
| <img width="52" alt="记小本本" src="stickers/academy-notes.png"> | [记小本本] | — | [academy-notes](stickers/academy-notes.png) |
| <img width="52" alt="强行投喂" src="stickers/maid-feed.png"> | [强行投喂] | — | [maid-feed](stickers/maid-feed.png) |
| <img width="52" alt="又卡99%" src="stickers/gpt-limit.png"> | [又卡99%] | — | [gpt-limit](stickers/gpt-limit.png) |
| <img width="52" alt="鞭策GPT" src="stickers/whip-gpt.webp"> | [鞭策GPT] | — | [whip-gpt](stickers/whip-gpt.webp) |
| <img width="52" alt="抽成陀螺" src="stickers/spin-gpt.webp"> | [抽成陀螺] | — | [spin-gpt](stickers/spin-gpt.webp) |

## 使用与署名

插画使用 AI 辅助制作。随附图像、合成脚本与文档沿用 [MIT 许可](LICENSE)。再分发时请保留版权及许可声明。文件完整性见 [SHA256SUMS.txt](SHA256SUMS.txt)。
