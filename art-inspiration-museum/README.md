# 艺术灵感博物馆 · Art Inspiration Museum

从艺术参考出发，寻找视觉方向、分析图片并整理可执行的创作方案。

包含 1,378 条视觉目录和 1,128 张参考卡。参考卡以具体作品为线索，记录来源以及色彩、构图、光线、质感、情绪和创作应用等内容。视觉特征可能是编辑分析；参考资料的核验状态见各条记录。

## 安装

```bash
npx skills add kaiyihe699-max/codex-skills --skill art-inspiration-museum
```

也可将本目录复制到 Codex 的 skills 目录。

## 使用

向支持该 Skill 的助手描述创作主题、媒介和想要的感觉，例如：

> 使用 $art-inspiration-museum，帮我为一组安静、温暖的室内摄影寻找三个独立的视觉方向。

也可用 Python 3 搜索或查看一张完整参考卡：

```bash
python3 scripts/search.py 色彩 光线
python3 scripts/search.py --id R001
```

## 资料与边界

参考库基于标注为 2026-10-11 的 0.5-complete 资料。链接和来源状态随时间可能变化，准确事实与授权请向原始来源核实。文件中的视觉分析可能是编辑解读，不代表逐件重新核验。

此版本不附原作品图片；部分记录中的历史本地图片路径不随包提供。作品链接不代表取得图像使用权。参考图分析取决于运行 Skill 的 AI 环境是否支持读图。
