# 敬畏那位为我们作见证的神 · 约书亚记9章 · 海德堡要理问答主日37
# Revere the God Who Witnesses for Us · Joshua 9 · Heidelberg Catechism Lord’s Day 37

## 线上链接 / Live links

- GitHub Pages: https://08-ser-grok-je-personal-20261003.github.io/sermon-jingwei-zuojianzheng-shen-hc-ld37-jos9-20261226-v1-GROKser/
- Surge: https://jingwei-zuojianzheng-shen-hc-ld37-jos9-20261226-v1-grokser.surge.sh
- Repository: https://github.com/08-Ser-Grok-Je-Personal-20261003/sermon-jingwei-zuojianzheng-shen-hc-ld37-jos9-20261226-v1-GROKser

讲题：敬畏那位为我们作见证的神。要点：① 不可轻率　② 必须守信　③ 仰望基督。
口诀：慎 · 守 · 望。
诗歌只列编号：圣诗第5首 · 韵诗12篇 · 韵诗15篇 · 韵诗第1篇 · 圣诗第9首。

静态多页网站（HTML / CSS / 原生 JS，无外部库）。结构与版式沿用主日36站点的玻璃拟态、近满宽布局、可折叠目录与三套主题。

## 结构 / Structure

| 文件 | 内容 |
|---|---|
| `index.html` | 总入口、一句话总结、三点默想、口诀、礼拜编号、视觉入口 |
| `sermon.html` | 完整讲章、释经、四个闭环、十二视角、十八道讨论、四处会众原文阅读 |
| `points.html` | 三点专题：不可轻率、必须守信、仰望基督；四张对照表 |
| `creeds-read.html` | 三大信经阅读与背诵 |
| `forms-read.html`, `hc.html`, `belgic.html`, `dort.html` | 本主日所用三项联合信条条文 |
| `compare.html` | 三信经、三信条、标明的威斯敏斯特准则摘要、四张对照表 |
| `memorize.html` | 闪卡、十五道填空、总结、金句、七天复习 |
| `resources.html` | 约书亚记9章逐节大意、起誓参照表、历史保留、延伸参考网站 |
| `corpus/` | 信经与信条 JSON 与原始 HTML（CCI 文本，来自 ccifellowship.org） |
| `build.py` | 由 `src/` 与 `corpus/` 生成页面 |
| `verify_verbatim.py` | 对照 `corpus/raw/` 的逐字校验 |

## 版本说明 / Version notes

### v1.0 · 2026-12-26

- 新站：敬畏那位为我们作见证的神（约书亚记9章；海德堡主日37，问101–102）。
- 三个要点贯穿首页、讲章与专题页。口诀：慎、守、望。
- 三大普世信经与三项联合信条只由 `corpus/` 生成，并对照 `corpus/raw/` 核验（32/32）。
- 讲章四处会众原文阅读位置分别载入问101与102、问102、问112、问1。
- 圣经讲解标为“大意”。威斯敏斯特信仰告白第22章、小要理第53–56问、大要理第111–114问只以标明的摘要出现。
- 诗歌只列编号，不转录歌词。指神时统一用“祂”。
- 历史保留：征服迦南早期说／晚期说并列；吉甲确切遗址尚有讨论；迦南战事属旧约神权审判，不是今日教会的模式。吃亏的约须守，犯罪的恶誓不可行。

## 如何重新生成

```bash
python3 build.py
python3 verify_verbatim.py
python3 tools/check_links.py
python3 tools/qa.py /tmp/shots-ld37 --shots
python3 tools/contrast_audit.py /tmp/contrast-ld37
```

引文指令如 `{{HC 101}}`、`{{BC 36}}`、`{{DORT 2-2}}`、`{{CREED apostles}}` 只从 `corpus/` 取文。

## 保留与限制

- 地图标明为示意图。古吉甲确切遗址尚存考古学讨论；基遍传统定位于今 El-Jib。
- 闪卡进度只存在访问者浏览器的 localStorage。
- 延伸参考网站标为“延伸参考网站（未逐页引用）”。
