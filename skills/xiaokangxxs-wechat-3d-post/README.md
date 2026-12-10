# 小康新鲜事儿 · 3D 贴图 Skill

把当期贴图素材做成一张 V5「折角开窗」封面 PNG、真实主题配图和一份可直接复制的发布文案。保留真实 3D 小康仔、折角卡面和排字，每期结合主题调整头部朝向、眼神、神态与手势。可发布批次由已公开选题组成（除非作者明确授权某项内容对外公开）；不会自动发布。

![第 01 期封面](assets/examples/issue-01.webp)

## 怎么用

把整个 `xiaokangxxs-wechat-3d-post` 目录装入你的 Agent Skills 目录（Codex 可用 `$CODEX_HOME/skills/`，未设置时一般是 `~/.codex/skills/`），不要只复制 `SKILL.md`。安装后可以这样说：

> 用 xiaokangxxs-wechat-3d-post 帮我做一期贴图。这次分享我的离线简历编辑器，素材是这三张截图。帮我出封面、发布标题和正文，内页直接沿用原图。

[浏览器离线模板](assets/cover-editor.html)可以单独保存，在电脑上离线打开，改主题和一句描述，点击“导出 PNG”。这是**固定人物画面**的备用方案，只能换字，不会生成按主题定制的神态或动作。需要主题定制时参阅 [参考图、姿态组合和检查点](references/visual-direction.md#每期换动作不换画面)。如果在 GitHub 文件页，使用 Download raw file 下载 HTML，而不是复制预览页面。想在终端出同款封面，看 [渲染说明](references/rendering.md)。

- [Skill 入口](SKILL.md)
- [发布文案规范](references/editorial.md)
- [选题与终稿复盘](references/feedback-loop.md)
- [第 01 期成稿和海报](references/issue-01.md)

版本：1.2.0。这里是独立子 Skill，不改变 Writer 的长文使用流程。小康新鲜事儿的品牌标识和角色不是可自由替换、挪用的通用素材；他人使用应自行提供有权使用的品牌与底图。
