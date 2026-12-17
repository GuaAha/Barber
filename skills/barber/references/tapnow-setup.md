# 第一次在 Codex 连接 TapNow

Barber 负责选款和组织任务，TapNow 负责生成。只看发型目录可跳过连接。安装或检查连接不会生成照片，不需要提供人像。

## 第一步 · 让 Codex 检查现有连接

安装 Barber 后，在新的 Codex 对话中发送下面这句话。

```text
用 $barber 展示发型目录，帮我检查并配置 TapNow MCP。先复用已连接的 TapNow。缺少连接时按我的 TapNow 站点安装，告诉我在哪完成授权，最后检查 Seedream 5.5 是否支持 4K、3:4 和参考图。不要上传照片或生成图片。
```

如果 Codex 能读到已登录账户的画布列表并确认模型能力，可以直接开始选款。工具来自现有插件时，`codex mcp list` 里可能没有单独的 `tapnow` 记录，不必重复添加。

## 第二步 · 没有连接时选一种方法

### 在界面里连接

1. 打开插件目录，搜索 **TapNow**。如果能找到，选择安装和连接。已有插件时检查是否启用、是否需要重新连接。
2. 搜不到插件时，在设置中查找 **MCP** 或 **连接器**。若界面支持添加自定义连接，名称填 `tapnow`，选择 HTTP（Streamable HTTP）和 OAuth，粘贴下表中的地址。若没有添加入口，使用下方命令。
3. 在浏览器登录 TapNow，检查当前账号和团队后授权。所选团队决定画布归属和额度。授权完成后回到 Codex，新开对话执行第三步。不要在聊天中发送密码、令牌或登录回调地址。

| 平时登录的站点 | TapNow 官方自定义 MCP 地址 |
|---|---|
| `app.tapnow.ai` | `https://mcp.tapnow.ai/api/agent-gateway/mcp/general/mcp` |
| `app.tapnow.media` 或 `app.tapnow.tv` | `https://mcp.tapnow.media/api/agent-gateway/mcp/general/mcp` |

### 让 Codex 用命令连接

使用本机 Codex CLI。Codex 可以在用户要求安装后协助执行，先检查当前会话工具和 `codex mcp list`。如果已有同名配置，核对站点，保留原配置，避免覆盖。仅在无法判断站点时询问用户平时登录的域名。两个站点只选一个。Skill 元数据中的默认地址适用于 app.tapnow.ai。使用其他站点时按上表选址，若 Codex 提示添加默认地址，请跳过该提示，改用对应的命令。

**使用 app.tapnow.ai**

```sh
codex mcp add tapnow --url https://mcp.tapnow.ai/api/agent-gateway/mcp/general/mcp
```

**使用 app.tapnow.media 或 app.tapnow.tv**

```sh
codex mcp add tapnow --url https://mcp.tapnow.media/api/agent-gateway/mcp/general/mcp
```

若添加时已弹出授权页面，按提示完成即可。已经添加但尚未授权，或授权已过期时，运行下方命令。已有其他名称则替换命令中的 `tapnow`。

```sh
codex mcp login tapnow
```

回到终端，用 `codex mcp list` 查看配置，或在 Codex CLI 中用 `/mcp` 查看当前工具。新开对话，仍未刷新时重启 Codex。

## 第三步 · 免费验收

```text
用 $barber 只读检查 TapNow。确认能读取画布列表，并核实 Seedream 5.5 支持参考图、4K 和 3:4。只告诉我是否连通、是否能按要求生成和还缺哪一步，不展示画布内容，不上传、不生图。
```

Codex 应调用 TapNow 的 `list_visual_projects(limit=1)` 或等效的账户只读工具，成功返回空列表也表示已授权。再调用 `list_models(model="seedream-5.5")`，核实参考图和输出选项，检查上传、估价、生成、查结果工具是否可用。仅 `tapnow_status` 正常或列表里有服务器名称，还不足以确认登录与生图能力。

| 遇到的情况 | 可以这样处理 |
|---|---|
| 找不到 `codex` 命令 | 使用界面方式，或按 [Codex CLI 指引](https://developers.openai.com/codex/cli/) 安装后重新打开终端。 |
| 工具没有出现 | 确认地址完整、连接已启用并新开对话。检查工作区是否允许该 MCP，受限时联系管理员。 |
| 登录失败、401、团队不对 | 核实站点和当前 TapNow 团队。在插件内重新连接，或对手动添加的服务器执行登录命令。 |
| 查得到画布，但缺模型或生成工具 | 检查工具权限和模型能力，避免重复添加服务器。可继续浏览目录，待可用后再生成。 |
| Tapies 不足 | 查看账户或团队额度。生成会消耗 Tapies，额度不足时不会自动降低画质。 |

连接地址见 [TapNow 官方设置说明](https://docs.tapnow.ai/zh/docs/mcp/add-a-custom-connector)。命令和授权方式见 [Codex MCP 文档](https://developers.openai.com/codex/mcp)。
