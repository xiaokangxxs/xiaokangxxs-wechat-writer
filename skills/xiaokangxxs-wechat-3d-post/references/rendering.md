# 封面渲染

使用 Python 3、Pillow 和中文字体。脚本会尝试 Noto Sans CJK SC、微软雅黑或苹方；也可传入自己的中文字体路径。Pillow 尚未安装时，可在有依赖安装权限的环境中执行 `python3 -m pip install Pillow`。

## 有主题手势的底图

先提取随包 HTML 内的已确认 V5 无字底图，供局部编辑参考：

```sh
python3 scripts/render_cover.py --extract-base out/v5-base.png
```

把实际底图及用户授权的真实 3D IP 图传给可用的图像编辑工具，按[人物姿态检查点](visual-direction.md#每期换动作不换画面)做局部编辑。在编辑底图中不要加品牌、标题或描述，以免和排字重叠；保留需要排字的空白区。优先使用原始画布 1122 × 1402，并保持角色窗口、文字、品牌所在区域的相对坐标不变。脚本接受接近 4:5 的静态不透明 PNG、WebP 和 JPEG（最小 800 × 1000，最大单边 8192，比例 0.8 ± 0.004），只会按整图尺寸等比附近缩放，不裁切或修复版式。

```sh
python3 scripts/render_cover.py --art out/topic-gesture-blank.png --topic '小程序找机会' --description '把公开新品和游戏玩法变成可验证的选题' --output out/cover.png
```

`--art`只叠加原来的品牌、栏目、主题和描述，不生成或验证头向、眼神、神态与手势。导出为 1122 × 1402 像素 PNG。底图不符合结构或位置要求时，请修图，不靠缩放瞒过检查。

## 离线固定手势备用版

**使用前说明：这个方式只换主题和描述，人物头向、眼神、表情和手势都固定，不能完成按主题定制。** 用户接受后，下载整个 `assets/cover-editor.html`，用电脑浏览器离线打开，编辑两栏后点击“导出 PNG”。若浏览器拦截下载，可以用 Chrome 或 Edge 打开本地实际 HTML，不是在 GitHub 文件文本页操作。终端不传 `--art` 同样只使用固定手势，并在标准错误输出提示：

```sh
python3 scripts/render_cover.py --topic '人像变成潮玩' --description '全身人像与插画的 3D 玩偶实验' --output out/cover.png
```

脚本和浏览器共享底图、Logo、坐标和配色。系统字体和字体渲染器可能导致少量差异。发布前看实际成品，不以文件存在代替视觉检查。
