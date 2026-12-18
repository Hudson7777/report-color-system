# 个人报告配色 1.0 RC1

这是一份待验收的桌面浅色主题包。预览不需要网络或安装任何依赖。解压后点击 standalone.html 可直接体验。examples/index.html 有三份独立样稿，每份都能切换 C07、C12、C15。

## 接入

在 HTML 中引入 styles/colors.css 与 styles/components.css。把 data-color 和 cc 类放在同一报告容器上，避免把主题套到整个站点。每个独立容器选择一种主题。

```html
<link rel="stylesheet" href="styles/colors.css">
<link rel="stylesheet" href="styles/components.css">
<article class="cc" data-color="C12">
  <div class="cc-body">
    <p class="cc-decision">两项需要处理</p>
    <span class="cc-tag fail">× 重传</span>
    <span class="cc-tag pass">✓ 通过</span>
    <span class="cc-tag recommend">◆ 推荐</span>
    <span class="cc-tag wait">△ 待核</span>
  </div>
</article>
```

定位、选中与展开说明复用 examples/interactions.js。在页面末尾引入脚本即可。脚本只改变当前容器的展示。存档报告要保留文字、表头、图例和数据表。自定义内容要按所在的 HTML 上下文转义。不要把未受信的字符串直接传给 innerHTML。

## 文件与规则

- palette.json 是颜色的单一来源。shared 保存 24 个跨主题值。每个主题再提供 50 个值及三条十档基础色阶。default 仅为示例建议，不会覆盖容器上的选择。
- tokens/ 下按主题分别提供颜色 JSON。每份 role 以大括号路径引用 common 或 theme 的命名颜色。建议分开载入，未验证任何第三方设计软件。
- 表内红色仅表示错误，配合叉号、描边、动作词。通过使用深绿文字和勾，无背景无边框。选中状态另用浅底、蓝线与 aria-pressed。
- 扫表用浅蓝推荐、浅金待核。说明段落外层加 cc-inline 可移除这两种底色。普通说明不铺底。页首使用 mast、headline、deck 和 key，装饰用 ribbon1–4。不要直接用红色基阶绘制数据系列或按钮。
- 横条使用 series。重点条用 barStrong，另写推荐标签。需要核对 5.2 原值可查 originalSeries。无序分类用 cat1–4，同时写标签。顺序用 seq1–5 配 onSeq1–5。偏差用 div1–5 配 onDiv1–5，中心为零，保留正负号。线图使用实线/虚线、圆点/方点和数值表。
- C12 热力表最深两档与动作就近排列是候选改动。目前演示使用一致的数据，尚未验证查找速度。
- 升级时替换整套 CSS 与对应脚本，在预览副本核对后再接入。旧的硬编码红色、行内背景、按钮和多色图表不会自动替换。见 MIGRATION.md。回退时恢复先前完整版本。

## 构建与检查

在解压副本的根目录运行。需要 Python 3.9 或以上版本，无第三方库。只读复核可直接运行最后一条。

```sh
python3 tools/build.py
python3 tools/build.py --check
python3 tools/test.py
```

生成脚本更新 styles/colors.css、tokens、verification.json 和 standalone.html。示例直接引用同目录的样式表。verification.json 记录指定角色对在 sRGB 实色背景下的对比度。普通文字下限 4.5，必要图形相对底面下限 3。按完整值判断，文件显示六位小数。检查不覆盖任意背景组合、整站无障碍、全部视觉条件或审美。

接入样稿后逐一确认键盘焦点、数字与单位、字号、长文行宽、跳转及错误含义。严禁从颜色猜测业务含义。状态由真实业务数据决定。模板样例里的日报数据均为模拟。字符与颜色示例不包含原始审阅记录。

