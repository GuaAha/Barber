# Barber

在 Codex 里用一张人像试多款发型。从下图选编号，或上传自己的发型参考图。Barber 会为每款单独生成一张照片，尽量保持原照的五官、姿势、发色和服装，方便并排比较。

## 先选发型

内置 **22 款**。每张照片下方的绿色标签是选款编号。想比较短发、侧分和狼尾，可以先试 **B001 前刺、B012 三七侧分、B022 中分狼尾长发**。

[![Barber 发型集合图，B001 至 B022，含前刺、碎盖、中分、侧分、背头与狼尾。点击查看高清大图。](skills/barber/assets/catalog-01.png)](skills/barber/assets/catalog-01.png)

[查看高清集合图](skills/barber/assets/catalog-01.png) · [按编号查看单款原图](skills/barber/assets/styles)

## 安装到 Codex

把下面这段话发给 Codex 即可。完整安装包约 302 MB，包含集合图和 22 张独立发型参考图。

```text
请用 $skill-installer 从 https://github.com/GuaAha/Barber/tree/v1.0.0/skills/barber 安装 Barber。若已安装，请先保留我的本地修改和自定义发型。完成后检查 SKILL.md、发型目录和 22 张参考图是否齐全。
```

也可以下载 [Barber v1.0.0 安装包](https://github.com/GuaAha/Barber/releases/download/v1.0.0/Barber-v1.0.0.zip)，解压后将整个 `barber` 文件夹放入 `$CODEX_HOME/skills/`。默认安装位置是 `~/.codex/skills/barber/SKILL.md`。

安装后重新启动 Codex，在新对话中输入 `$barber 展示发型目录`。首次调用时会显示带编号的集合图。试发型需要当前环境具备 Codex 内置图像编辑能力。

## 怎么试

**按编号选款**　上传一张清晰人像，尽量让发顶、额角和耳周都入镜。正面照和侧身照都可以。

```text
用 $barber 给这张人像试 B001、B012 和 B022。保留原来的发色、眼神、耳环和构图，每款单独出一张图。
```

**用自己的参考图**　如果集合图里没有想要的发型，把人像放在第一张，后面附一张或多张发型参考。也可以同时选内置款。

```text
用 $barber，图 1 是我的人像，图 2 和图 3 是两款发型参考。再加上内置的 B017 龙须背头，共出三张图。
```

内置款沿用 `B` 编号。自带参考按顺序记为 `H01`、`H02` 等，默认只用于本次生成。选好后可以指定某一款继续调整，例如「只把 H02 的刘海剪到眉毛上方」。

每款都从同一张原始人像开始生成。正面参考没有展示的后颈和侧面细节会由模型推断。想精确控制这些位置，可以补充同款的侧面或背面照，并说明它们属于同一发型。

## 扩充本地发型库

在技能目录下新建 `assets/inbox/`，放入准备长期保留的参考图，再告诉 Barber「把投放目录里的新发型编号入库，更新集合图」。新款从 B023 起顺延。只有维护目录时才需要 Python、Pillow 和本地浏览器，详见[发型库维护说明](skills/barber/references/catalog.md)。
