# 模力方舟接入说明（日常图默认渠道）

日常图（不涉及显式 NSFW）默认走模力方舟：z-image-turbo 文生图 + Qwen-Image-Edit-2511 改图。显式 NSFW 图走自托管 ComfyUI 渠道，见 `comfyui-workflows.md`。

## 接入方式

- 用户自备模力方舟 API key（在模力方舟平台注册获取）。
- 经 Muse 安全存储接入为自定义连接器：用 `credentials.request_api_access` 收集 key（api_key 方式，Bearer 头），不要把 key 写进任何文件、脚本参数或聊天记录。
- 连接器脚本由助手按模力方舟 API 文档编写，调用上游 `https://ai.gitee.com/v1/images/generations`（文生图）与异步改图接口（见下），key 经安全存储的代理注入。
- 首次接入后先用连接器的 check/余额查询验证 key 可用，再生成第一张图。

## 文生图：z-image-turbo

- 模型：`z-image-turbo`。
- 参数用 `width`/`height`（不是 `size`）。竖图推荐 768×1024 或 832×1216。
- `quality` 映射步数：low=6、medium=9、high=12。日常配图用 high（12 步）。
- 提示词：中文四段格式（角色形象 → 对应场景 → 场景相关 → 具体动作 → 摄影光影），拼装库见 `image-prompts.md`。负面词单独传。
- 已知局限：z-image-turbo 对显式性行为、开档内衣等内容画不出或会自行加回衣物；这类图不要硬刷，改走 ComfyUI 渠道。日常图若出现加回内裤/替代衣物、改服装款式、丢发饰、胸缩水，用 Qwen 改图修正一遍。

## 改图：Qwen-Image-Edit-2511

- 模型：`Qwen-Image-Edit-2511`，走异步接口：`POST /v1/async/images/edits`（multipart 上传原图 + 编辑指令），再轮询 `GET /v1/task/{task_id}` 取结果。
- 必须传与原图一致的 `width`/`height`，否则默认 1024×1024 会裁切竖图。
- 常用参数：steps 4、guidance 1.0、task_types `element,id`（换场景可加 `background`）。
- 编辑指令中文、同四段顺序：先锁定角色形象不变，再写对应场景，再写只改的内容与动作，最后写其余不变。模板见 `image-prompts.md`。
- 原型换脸流程（换装/新场景）：先 z-image-turbo 直生服装场景，再把原型脸部参考与直生图拼图，用 Qwen 把脸换成原型同一张脸并精修。模板见 `image-prompts.md`。

## 双 key 轮询（可选）

- 用户可准备两个模力方舟 key 分别接入为两个连接器，脚本在每次生图/改图时轮询使用，单个 key 返回 401/402/403/429/5xx 时自动切另一个重试一次。
- 用户特别指定用第几个 key 时从其指定；未指定一律轮询。
- 只有一个 key 时跳过本节，不影响使用。

## 失败处理

- 生图/改图失败时如实说明并交付文字部分；改图失败直接发没改的原图，不宣称已改好。
- 余额不足或 key 失效时提醒用户充值/更换 key，不要静默重试刷额度。
