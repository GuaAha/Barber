# Barber

在 Codex 里用一张人像试多款发型。从下图选编号，或上传自己的发型参考图。Barber 通过 **TapNow MCP** 调用 **Seedream 5.5**，为每款单独生成一张 4K 照片，尽量保持原照的五官、姿势、发色和服装，方便并排比较。

[首次安装](#首次安装) · [连接 TapNow MCP](skills/barber/references/tapnow-setup.md) · [下载 v2.0.0](https://github.com/GuaAha/Barber/releases/download/v2.0.0/Barber-v2.0.0.zip)

## 先选发型

内置 **22 款**。每张照片下方的绿色标签是选款编号。想比较短发、侧分和狼尾，可以先试 **B001 前刺、B012 三七侧分、B022 中分狼尾长发**。

[![Barber 发型集合图，B001 至 B022，含前刺、碎盖、中分、侧分、背头与狼尾。点击查看高清大图。](skills/barber/assets/catalog-01.png)](skills/barber/assets/catalog-01.png)

[查看高清集合图](skills/barber/assets/catalog-01.png) · [按编号查看单款原图](skills/barber/assets/styles)

## 首次安装

### 1. 安装 Barber

把下面这段话发给 Codex。只想浏览发型时可以暂时跳过 TapNow 授权。

```text
请用 $skill-installer 从 https://github.com/GuaAha/Barber/tree/v2.0.0/skills/barber 安装 Barber。若已有旧版，请先备份并保留自定义发型和本地改动。检查 SKILL.md、TapNow 安装指引、集合图和 22 张内置参考图是否齐全。先不要上传照片或生图。
```

也可以下载 [Barber v2.0.0 安装包](https://github.com/GuaAha/Barber/releases/download/v2.0.0/Barber-v2.0.0.zip)（约 301 MB），解压后把 `barber` 文件夹放到用户技能目录，例如 `~/.agents/skills/barber/SKILL.md`。若使用 `$CODEX_HOME/skills`，沿用该目录即可。只保留一个启用的 Barber 副本。安装后新开对话，若未识别则重启 Codex。

### 2. 在 Codex 连接 TapNow

第一次使用时，将下面这段话发给 Codex。

```text
用 $barber 展示发型集合图，帮我检查并配置 TapNow MCP。已有可用连接就复用。缺少连接时，请按我登录的 TapNow 站点引导安装和浏览器授权。完成后只读检查 Seedream 5.5、4K、3:4 和参考图支持，不上传、不生成。
```

如果已有 TapNow 插件，完成连接和授权即可。需要手动添加时，使用 [TapNow MCP 分步安装指引](skills/barber/references/tapnow-setup.md)，其中包含界面操作、站点选择、命令及故障排查。

若已安装 Codex CLI 且尚未连接，在终端按平时登录的站点选一条命令。

```sh
# app.tapnow.ai
codex mcp add tapnow --url https://mcp.tapnow.ai/api/agent-gateway/mcp/general/mcp
```

```sh
# app.tapnow.media 或 app.tapnow.tv
codex mcp add tapnow --url https://mcp.tapnow.media/api/agent-gateway/mcp/general/mcp
```

在浏览器里登录 TapNow，核对账号和团队后授权。若已添加但尚未登录，运行 `codex mcp login tapnow`。新开对话发送 `$barber 检查 TapNow 连接，只读验收，不生图`。能读取画布列表并确认模型、参考图和档位后即可使用。

### 3. 了解画质与费用

- **生成**　Seedream 5.5，4K，竖版 3:4，每款一张。人像和所选参考会传到 TapNow，生成结果保存在授权账号的画布中，共享项目的成员可以查看。生成会消耗 Tapies，提交前按实际输入估价。
- **交付**　保留平台原图，主文件宽 **2496**、高 **3312** 像素。这个尺寸的精确比例为 52:69。需要严格 3:4 时，可要求另存 **2484 × 3312** 副本，无需再次生图。若平台原图尺寸不同，Barber 会按比例取景并核验，避免拉伸。
- **本地导出**　尺寸核验与另存工具使用 Python 3 和 Pillow（9.1 或以上），可让 Codex 在独立环境中准备。详见[导出说明](skills/barber/references/tapnow-run.md#核验尺寸与导出)。

### 从 v1 升级

v2 的生成依赖改为 TapNow。保留已有 `assets/` 目录，包括自定义参考、编号清单、集合图和投放区。备份后更新 `SKILL.md`、`agents/openai.yaml`、`references/` 和 `scripts/`，有本地修改时先合并。升级不需要重编旧编号。若要继续使用原来的生成方式，可保留 [v1.0.0](https://github.com/GuaAha/Barber/releases/tag/v1.0.0) 的离线备份。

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

在技能目录下新建 `assets/inbox/`，放入准备长期保留的参考图，再告诉 Barber「把投放目录里的新发型编号入库，更新集合图」。新款从 B023 起顺延。维护目录还需要本地 Chrome 或 Edge，详见[发型库维护说明](skills/barber/references/catalog.md)。
