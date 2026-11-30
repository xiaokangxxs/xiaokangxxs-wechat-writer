# 封面渲染

## 离线编辑

下载整个 `assets/cover-editor.html` 文件后，用电脑浏览器打开。两张底图资源都已内嵌，无需联网。编辑“封面主题”和“一句描述”，点击“导出 PNG”。若浏览器拦截下载，用 Chrome 或 Edge 打开实际下载到本地的 HTML，而不是在 GitHub 文件文本页操作。

## 终端直接生成

使用 Python 3、Pillow 和中文字体。脚本会尝试 Noto Sans CJK SC、微软雅黑或苹方；也可传入自己的中文字体路径。Pillow 尚未安装时，可使用离线 HTML 代替，或在有依赖安装权限的环境中执行 `python3 -m pip install Pillow`。

```sh
python3 scripts/render_cover.py --topic '人像变成潮玩' --description '全身人像与插画的 3D 玩偶实验' --output out/cover.png
```

脚本和浏览器共享相同底图、Logo、坐标和配色。系统字体和字体渲染器不同会导致少量字形或字距差异。发布前看实际成品，不以文件存在代替视觉检查。
