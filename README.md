# Report Color System

三套面向中文桌面报告的独立配色基线。C07 暖白墨蓝、C12 深蓝朱红、C15 酒红象牙白使用共同的操作与状态语义。

**归档版本为 1.0 RC1。** 原工程包已通过个人验收，保留候选稿原值和显示效果。日常样式演进放在 [Report Design System](https://github.com/Hudson7777/report-design-system)，无需反向改动本仓库。

## 后续配色实验

[查看实验路线图、当前进度与下一步](ROADMAP.md)

研究计划和阶段结论在路线图持续更新。已验收的 1.0 RC1 保持原样，场景调整由下游设计仓库验证。

## 开始

下载仓库后打开 [色彩手册](docs/handbook.html)，或直接打开 [单文件日报](baseline/standalone.html)。也可下载 [完整 1.0 RC1 工程包](releases/report-colors-1.0-rc.1.zip)。无需外部脚本、字体或登录。

| 使用场景 | 文件 |
|---|---|
| 应用主题 | [接入说明](baseline/README.md) · [组件样式](baseline/styles/components.css) · [颜色变量](baseline/styles/colors.css) |
| 查看样稿 | [验收日报](baseline/examples/daily.html) · [选型比较](baseline/examples/choice.html) · [中文长读](baseline/examples/essay.html) |
| 追溯 | [研究总结](docs/method.md) · [设计复核](docs/audit.html) · [参考资料](docs/references.md) · [旧版迁移](baseline/MIGRATION.md) |
| 工程数据 | [颜色源](baseline/palette.json) · [独立主题 JSON](baseline/tokens) · [对比记录](baseline/verification.json) |

## 验证基线

    python3 -B baseline/tools/test.py
    shasum -a 256 -c CHECKSUMS.sha256

只读验证使用 Python 3.9+。三套共 312 个 CSS 变量、321 对指定实色配对。检查范围有限，普通对比度通过仍可能有系统强制颜色、分类辨识和热力色阶问题。见设计复核。

## 版本边界

baseline 目录与原始压缩包内工程逐字节对应。按主题加载颜色文件。下游按提交和摘要固定依赖。这里不接受场景特例的直接覆盖。将来若需要改变共享语义，建议另发版本，保留历史基线。

## 历史资料

- [19 套初看与复看，另含 20 组局部对照](archive/color-03.html)
- [47 组补测材料](archive/color-03-followup.html)
- [24 份整稿原件](archive/phase-4.zip)
- [早期主题文件](archive/0.1-palettes.zip)、[组件试读](archive/phase-5.3.html)、[密集查读](archive/phase-5.4.html)

带选择器的历史展页保留样稿的样式、数据和渲染逻辑，剥离意见收集界面。未附原始研究回执、个人账户信息或外部作品截图。第三方链接仅作研究参考。
