# 设计资料与使用范围

以下为外部资料链接，第三方品牌分析仅作参考。历史提交链接用于复核方法。

- [Carbon · 主题和分层](https://carbondesignsystem.com/elements/color/overview/)　主题变了，底面、文字和操作的职责不变。主阅读区只保留一个核心底面。
- [Radix Colors · 色阶用途](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)　把层次对应到悬停、按下、边框和文字。这里自建色阶，具体用途由对比度与原稿决定。
- [USWDS · 系统色](https://designsystem.digital.gov/design-tokens/color/system-tokens/)　原色库给主题提供选择。每次输出只取需要的角色，页面无需展示完整色谱。
- [Atlassian · 颜色角色](https://atlassian.design/foundations/color/)　中性色承担正文和大面积，含义稳定的状态独立命名，强调色留给决策。
- [WCAG 2.2 · 颜色之外的提示](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)　图表带数值，提示带文字与符号，选中项加标记，去色后仍有依据。
- [WCAG 2.2 · 对比度](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)　手册按普通文字至少 4.5∶1 测指定组合。没有给大字或禁用提示降低目标。
- [WCAG 2.2 · 非文字对比](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)　必要控件边界、焦点及有效图形与邻色按至少 3∶1 检查。浅色分隔线只作装饰。
- [CSS Color 4 · 色空间](https://www.w3.org/TR/css-color-4/)　衍生色在 OKLab 中插值并映回 sRGB。色板顺序再用实际输出的相对亮度核对。
- [Carbon · 图表颜色](https://carbondesignsystem.com/data-visualization/color-palettes/)　分类和有序数据分开，比较同一指标时保持同一种颜色。
- [Datawrapper · 数据色板](https://www.datawrapper.de/blog/colors-for-data-vis-style-guides)　主色、强调色和背景一起在图里检查。品牌色不必承担所有序列。
- [ColorBrewer · 数据类型](https://colorbrewer2.org/learnmore/schemes_full.html)　类别无序、数量有序、有中心的偏差各用一套编码。方向同时写正负。
- [Carbon · 状态标记](https://carbondesignsystem.com/patterns/status-indicator-pattern/)　状态标志由形状、文字和颜色共同构成。异常描边是本次实验提供的补充证据。
- [DTCG 2025.10 · 引用](https://www.designtokens.org/tr/2025.10/format/)　用命名引用分离具体值和用途。本轮输出可检查的草案，不承诺兼容所有设计工具。
- [DTCG 2025.10 · 颜色值](https://www.designtokens.org/tr/2025.10/color/)　原色使用 sRGB 三个 0 到 1 的分量和十六进制记法，角色引用原色。
- [USWDS · 主题色](https://designsystem.digital.gov/design-tokens/color/overview/)　基础颜色和实际主题分开管理，切换主题不改内容结构。
- [GOV.UK · 错误摘要](https://design-system.service.gov.uk/components/error-summary/)　从异常摘要直接定位到具体问题，保持摘要和行内名称一致。
- [Impeccable · Colorize](https://github.com/pbakaus/impeccable/blob/476a2f7f355f3787f9239d553344305d546c070d/skill/reference/colorize.md)　操作与阅读场景控制强调范围。给优先信息、选中、错误分别分配职责。
- [UI UX Pro Max · 色彩表](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/b8120d26abb98dd435d8fdc47f780e44475b357b/src/ui-ux-pro-max/data/colors.csv)　借用成对定义底色与前景的结构。复查此前参考的 62、100 两条，不把行业预设当作你的偏好。
- [Awesome Design MD · Mistral 分析](https://github.com/VoltAgent/awesome-design-md/blob/f263c872e7ca1d41581cfee762df0017ce9018cc/design-md/mistral.ai/DESIGN.md)　这是第三方对品牌的拆解。借鉴固定位置形成的辨识度，原始橙白配对另测对比度。
- [Schloss 与 Palmer](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488/)　区分组合的和谐感与个人喜好，增加你的自读和个人风格两项。
- [Impeccable 色彩起点](https://github.com/pbakaus/impeccable/blob/476a2f7f355f3787f9239d553344305d546c070d/crates/context/src/palette_data.rs)　参考陶土、橄榄和梅红。将偏紫的梅红移向酒红。
- [Awesome Design MD · Stripe](https://github.com/VoltAgent/awesome-design-md/blob/f263c872e7ca1d41581cfee762df0017ce9018cc/design-md/stripe/DESIGN.md)　借用第三方拆解中的靛紫主色。
- [Ant Design](https://ant.design/docs/spec/colors-cn/)　按基础色和用途组织颜色，区分状态与内容层级。
- [Claus Wilke](https://clauswilke.com/dataviz/color-basics.html)　数量、类别和重点分开处理。
- [IBM Carbon · 颜色原值](https://github.com/carbon-design-system/carbon/blob/main/packages/colors/src/dtcg/colors.json)　候选值取自 Carbon 色板。使用哪一档、把哪种颜色分给哪个角色，是本项目的建议。