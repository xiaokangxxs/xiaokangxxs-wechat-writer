# 小康新鲜事儿 · 3D 立体贴图 Skill

给微信公众号做一组可以手动发布的 3D 卡片贴图，包含封面、按需生成的配图、推荐标题和可直接复制的短配文。适合 AI 实验、小工具、开源作品和开发见闻。默认是「小康新鲜事儿 / 新鲜实验室」的蓝白立体卡片，其他创作者也可使用自己的品牌。

<p align="center"><img src="assets/examples/issue-01.webp" alt="新鲜实验室第 01 期：照片变成 3D 玩偶，蓝色厚边卡片样例" width="380"></p>

## 安装与调用

在 GitHub 仓库选择 **Code → Download ZIP** 后解压，将其中的 `skills/xiaokangxxs-wechat-3d-post` 文件夹复制到目标项目的 `.agents/skills/` 里。从该项目目录打开 Codex，即可使用下面的示例调用。保留 `SKILL.md`、`references/` 和 `assets/` 的相对位置。

> 使用其他支持 Agent Skills 的工具时，把整个目录放到该工具识别的技能目录，再显式调用。出图需要可用的图像工具；不包含图像模型、付费密钥、微信授权或自动发布。

示例调用：

> 用 $xiaokangxxs-wechat-3d-post 做新鲜实验室下一期。主题是我做的小程序待办提醒，沿用上一张蓝边立体卡。给我一张封面、两张配图、推荐标题和发布配文；提醒截图是演示数据。

- [Skill 主流程](SKILL.md)
- [视觉规范与提示词](references/visual-direction.md)
- [标题与配文规则](references/editorial.md)
- [第 01 期：照片变成 3D 玩偶](references/issue-01.md)

示例仅用于展示版式，不表示品牌标识、人设资产或第三方内容可供任意人使用。

## English

A reusable Agent Skill for 4:5 portrait WeChat Official Account image posts. It produces a physical pop-up card cover, optional companion visuals, one ready-to-paste headline, and a short caption. It does not publish or schedule posts. Use your own brand assets when adapting the workflow.
