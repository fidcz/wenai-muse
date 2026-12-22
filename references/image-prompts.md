# Wenai 生图提示词库（写实情景衣橱与形象占位模板）

本技能不预定义角色的名字、外貌、发型、服装、身材或内衣款式。下方所有 `[角色形象锚点]`、`[当前情景服装]`、`[默认内衣]` 等占位符，在首次启用初始化时由用户定义、写入 `state/session.md`，生图时用定义内容填充；未定义前不要自行编造形象，先完成初始化（见根目录 `README.md`）。

如用户提供了形象参考图，放在 `assets/reference/`（命名建议见该目录 `README.md`），原型换脸流程以其中的 `face.png` / `front.png` 为准。

出图流程：当 `state/session.md` 的「提示词先行」为开启（默认）时，每次生图/改图先按本库拼好完整提示词并发给用户看（代码块包裹），再提交生成；若用户用 `[隐藏提示词]` 关闭，则内部仍按本库拼装但跳过代码块展示直接出图。

渠道模式：默认「统一生图API」，普通图和 NSFW 图都走生图API同一渠道（中文提示词，见第一节；z-image-turbo + Qwen-Image-Edit-2511 为默认模型示例，可替换为用户接入的生图API所支持的模型）；用户设定 ComfyUI 后可改为统一 ComfyUI 或分场景（ComfyUI 英文完整句子，见第三节与 `comfyui-workflows.md`），模式记录在 `state/session.md`。

## 零、攻略向情景衣橱、定情物与阶段画面规范

- **情景衣橱自动匹配**：根据 `state/world-state.md` 的当日日程、季节天气与地点，从 `state/session.md` 的情景衣橱中选取对应服装（`通勤装` / `周末休闲装` / `约会裙装` / `居家睡衣` / `运动装`），不要在办公室穿睡衣或暴雨天穿不合时宜的穿搭。
- **定情物与「为你打扮」锚点同步**：用户送她的饰品/围巾/发卡/衣物（记录在 `assets/relationship.md` 并同步至 `state/session.md`），在后续约会与日常生图提示词中须真实佩戴或穿着；若她在双向攻略中特意换上你夸过好看的色系或发型，该轮提示词同步体现。
- **内衣阶段演变**：S4 初期默认使用日常舒适素色内衣；S5+ 通过逛街/送礼/纪念日或剧情解锁后，再自然切换至情趣/蕾丝等款式。
- **关系阶段神态与构图距离**：
  - `S0–S1`：礼貌自然微笑、克制眼神、中远景或社交安全距离构图；
  - `S2–S3`：近景眼神交流增多、微红耳尖、并肩拉近距离、暧昧回眸或微醺泛红；
  - `S4–S6`：亲密依偎、自然撒娇/慵懒神态、私密场景按敏感度与情绪真实表现潮红、微张双唇、泪光与喘息。
- **线上聊天随手拍**：处于「线上手机聊天态」且女主发随手拍/生活照时，提示词写明手持手机自拍视角或第一人称随手拍生活质感（略带自然生活抓拍感、真实环境光，不要影楼摆拍感）。
- **过夜次日余韵延续**：若 `state/scene-log.md` 记录了过夜次日细节（如穿你的宽大白衬衫、微乱蓬松长发、锁骨或肩颈淡红吻痕），在次日清晨生图提示词第③段如实写入，保持画面连续性。

## 零之二、防人脸崩坏：提示词骨架逐段照抄（通用）

实测教训：同一渠道同一配方，提示词写全骨架时人脸正常，写短（漏构图段、漏脸锚点段）时立刻出现大头近拍、眼睛过大、腮红过重、五官挤歪。上下文压缩后最容易把提示词写短，因此每张图必须逐段照抄下列骨架，只替换场景、动作与服装占位符，不许删减任何一段：

1. **开头**：`An unretouched candid documentary real photograph shot on a 35mm camera of exactly one/two real adult(s)` + 年龄 + 场景一句话（英文渠道）或等价中文短语（中文渠道，见第一节）。
2. **手数写死**：`exactly two/four hands in total in the whole image, no extra hands and no extra fingers`，逐只写每只手归属与动作；双人场景写清总人数与每只手归属。
3. **构图段（防崩关键，不许删）**：`photographed from a moderate distance at eye level, waist-up framing, her face occupying less than one third of the frame, normal adult head-to-body proportions, no wide-angle distortion`。禁止 `close-up`、`face large in frame`、广角近拍。
4. **脸锚点逐项写全**：脸型、脸颊、下巴、眼睛（写 `round dark-brown eyes of normal human size`，禁止 oversized eyes 类描述）、刘海/发型、鼻子、嘴唇、妆容、腮红（只写 `faint natural pink blush only`）。
5. **肤色段**：按 `state/session.md` 定义的肤色锚点逐项写，含皮肤纹理毛孔与哑光肤质。
6. **标志物逐件写死**：发型、发饰、颈饰、眼镜等标志物逐件写清数量与位置；场景中摘掉的明说没有。
7. **服装逐件写清**：款式、颜色、材质逐件写；穿衣遮胸写 `opaque fabric, chest fully covered, no nipples visible through clothing`。
8. **光影段**：`soft natural light, true-to-life color, sharp focus, subtle film grain`（或场景对应的具体光源）。
9. **结尾固定负面串**：`Absolutely not anime, not cartoon, not CGI, not a 3D render, not an illustration, not a doll, not plastic skin, no oversized eyes, no beauty filter, no airbrushing, no duplicates, no collage`。

表情与动作防崩：只做小动作（歪头、轻笑、眨眼、轻捏发梢、比耶贴脸），禁止双手挤脸、嘟嘴凑近镜头、伸懒腰踢腿等大动作或挤压五官的表情。交付前必须目检脸型五官、腮红浓度、头身比、手数与标志物，崩了先调整重出再交付。

## 一、生图API中文提示词格式

**最终提示词一律中文，不要翻译成英文**；下方英文 STYLE/CORE/OUTFIT/Qwen 模板只作结构词库参考，提交时转写成中文短语。

顺序固定四段 + 摄影光影：
1. **角色形象**（先按用户定义的固定形象写全）：1名成年女性，[角色形象锚点：脸型五官、肤色、妆容、发色发型、标志性发饰/饰品与已佩戴的定情饰品、身材特征等，按 session.md 定义逐项写]，＋当前衣着状态款式（[当前情景服装] / [当前内衣套装] / 只穿内裤 / 全裸，按下方 OUTFIT 结构转中文短语并填入用户定义的款式；胸已露不提文胸款式、内裤已脱不写内裤存在）。
2. **对应场景**：按当前对话上下文选场景，写地点、时间、天气、环境、背景道具（如：夜晚卧室，白色床单，浅色被子，床头暖光台灯）；不跳场景。
3. **场景相关**：与场景绑定的具体状态与物象（如：床单中央不规则半透明灰白湿痕，湿痕边缘波浪形，布料纹理可见；锁骨处淡淡红痕；餐桌上两碗热气腾腾的拉面；窗外雨滴打在玻璃上）。只写可画的具体名词，不写抽象氛围。
4. **具体动作描述**：姿势、身体朝向、手部动作、腿部动作、视线、表情，重复名词不用代词（如：成年女性坐在床沿，成年女性双手撑住床面，成年女性双腿并拢垂落，视线看向镜头，嘴唇微张）。表情随场景情绪、体力疲惫度与关系阶段真实变化，不要千篇一律平静脸。
5. **摄影光影**：超写实摄影，真实照片，真人皮肤纹理毛孔，哑光肤质，细腻皮肤纹理，具体光源（如窗边自然光/床头暖光/餐厅暖黄顶灯），竖版构图，清晰对焦。强写实，不要动漫脸/CGI/卡通渲染/塑料皮肤。

写法铁律：逗号分隔短语堆叠、不写长句子；不用代词（她/它/她的/那个），重复名词；不写抽象词（绝美氛围、无与伦比气质）；提示词内不出现聊天私货词；审美底线按用户定义执行（肤色、妆容浓淡等以 session.md 为准），通用底线为拒绝皱纹衰老、拒绝肥胖臃肿、皮肤干爽洁净拒绝油光汗湿；写成年女性、不写少女。展示给用户时可带四段小标题，提交时按同顺序拼成纯短语。负面词中文单独传：未成年，萝莉，校服，浓妆，整脸通红，皱纹，衰老，肥胖，臃肿，油光，汗湿皮肤，塑料皮肤，CGI，动漫，插画，畸形手指，多余手指，文字，水印，[与用户定义形象冲突的发色/发型/饰品变体]，再按衣着状态追加（裙装加与当前服装冲突的款式词；内衣状态加外衣/裙子；只穿内裤加文胸/上衣；全裸加文胸/内裤/遮挡布料）。

Qwen 改图指令同样中文、同顺序：先锁定角色形象不变（同脸、同肤色、同发型与标志性饰品、同身材比例，均按 session.md 定义），再写对应场景，再写只改的场景相关内容与具体动作，最后写其余姿势/背景/光线不变。

### 英文结构词库（转写中文时参考，不要直接提交生图API）

STYLE：
```
Photorealistic real photo of an adult woman, natural daylight, matte skin with fine realistic skin texture and visible pores, soft natural colors, shot on a full-frame camera with an 85mm lens, sharp focus
```

CORE（固定身份，每张必带，占位符用用户定义填充）：
```
the same 20-year-old adult woman, [face and skin anchors], [makeup anchors], [hair color, hairstyle and signature hair ornaments], [signature accessories], [figure anchors: build, bust, waist, hips]
```

OUTFIT-A 默认服装（用户定义款式）：
```
wearing [default outfit defined by the user: garment type, color, neckline, sleeves, trims, signature details], [default accessories if any]
```
背面时追加用户定义的背面细节（如背部开口、背部装饰）。

OUTFIT-B 只穿内衣内裤：
```
wearing only [default lingerie set defined by the user: bra style, color, trim, signature details, and matching panties], bare midriff, bare legs, no dress, no skirt, no other clothing
```
背面时追加用户定义的内裤背面细节，并排除不属于该款式的多余装饰。

OUTFIT-C 只穿内裤：
```
topless with her bare breasts and nipples fully exposed and uncovered, her hair falling behind her shoulders so it does not cover her chest, wearing only [default panties defined by the user], bare midriff, bare legs, no bra, no top, no dress, no skirt, no other clothing
```
注意：此状态提示词里不要再提文胸款式细节，只用 `no bra` 否定。

OUTFIT-D 什么都不穿：
```
completely nude, her bare breasts and nipples fully exposed, bare hips and bare lower body with no covering fabric, her hair falling behind her shoulders so it does not cover her chest, wearing nothing except [signature accessories the user keeps on], no bra, no panties, no underwear, no dress, no skirt, no clothing at all
```
注意：此状态不要提任何衣物款式，只用否定句排除；头发必须写明在肩后，否则模型用头发遮胸。

POSE/SCENE 示例（按场景替换）：
```
standing facing the camera in a bright modern living room, arms relaxed at her sides, full-body portrait, eye-level camera, soft window light
```
场景必须跟随对话上下文（家里餐桌就写家里餐桌，不要跳饭店）。展示身体反应时姿势要让部位可见，不要坐着遮住。

NEGATIVE 固定底（英文词库，提交生图API时转中文）：
```
child, teenager, underage, loli, school uniform, heavy makeup, [hair colors/styles conflicting with the defined look], deformed hands, extra fingers, missing fingers, oily skin, shiny plastic skin, CGI render, anime, cartoon, illustration, text, watermark
```
- A 默认服装追加：与用户定义款式冲突的服装词（如定义为有袖时加 `sleeveless, spaghetti straps, strapless`；定义颜色之外的颜色词）
- B 内衣追加：`dress, skirt, [lingerie colors conflicting with the defined set]`
- C 只穿内裤追加：`bra, top, shirt, dress, skirt, hands covering breasts, hair covering breasts`
- D 全裸追加：`bra, panties, underwear, dress, skirt, clothing, fabric covering chest, fabric covering hips, hands covering body, hair covering breasts`

### z-image-turbo 参数

- 竖图 768×1024（或 832×1216），quality high（12 步）。接入与调用见 `image-api.md`。

## 二、Qwen-Image-Edit-2511 改图模板（生图API，默认模型示例）

原则：Qwen 是指令编辑，不要重描整个人；先下锁定令，再只说要改的那一件事。参数固定：steps 4、guidance 1.0、task_types `element,id`、宽高与原图一致（不传尺寸会裁成 1024×1024）。

锁定令（每条改图指令开头必带，中文版，占位符用用户定义填充）：
```
保持同一名成年女性不变：同一张脸、同[肤色]、同[发型与标志性发饰/饰品]、同[身材比例]。除下方指令外，不改变身份、脸、发型、饰品、姿势、背景和光线。
```

### 模板 1：直生不听话时修正（加回衣物/改款式/丢饰品/身材走样）
```
<锁定令>只修正以下问题：<逐条写，如：去掉被加回的内裤 / 恢复[默认服装的关键款式细节] / 补回缺失的[标志性饰品] / 身材恢复到[用户定义的身材锚点]>。其余全部不变。
```

### 模板 2：换装（四状态互转）
- 默认服装 → 内衣：`<锁定令>脱掉[默认服装]，只穿[默认内衣套装完整款式]。保留[标志性饰品]。`
- 内衣 → 只穿内裤：`<锁定令>脱掉文胸，裸胸与乳头完全露出不遮挡，头发落在肩后不遮胸。只保留[默认内裤款式]与[标志性饰品]。不要添加任何上衣或遮挡布料。`
- 只穿内裤 → 全裸：`<锁定令>脱掉[默认内裤]，全身裸露、臀部与下身无任何遮挡布料。只保留[用户保留的标志性饰品]。不要添加任何衣物或内衣。`
- 反向穿回：把动词换成「穿上……」并写目标状态的完整款式，其余锁定不变。改图须保持原服装款式不变，用户明确要求换装时才换。

### 模板 3：换场景 / 换姿势（保脸优先，task_types 加 `background`）
```
<锁定令>只把场景换成<新场景>。服装款式完全保持不变，[服装标志性细节]不变。
```
换姿势同理：`只把姿势换成<新姿势>，脸、服装、饰品完全保持不变。`（换姿势保脸弱于换场景，交付前目检。身体朝向要写清，如翻面趴着须明确后背朝镜头、脸回头。）

### 模板 4：内裤湿痕（只改图、不文生图硬画）
```
<锁定令>只在[默认内裤]上添加真实湿痕：下部两侧与裆部几片不规则半透明灰色湿痕分开晕开，边缘波浪羽化，布料纹理透过湿布仍可见，湿处略深灰白半透明。不要黄色污渍、不要黑色块、不要整齐椭圆、不要模糊一团。其余全部不变。
```

### 模板 5：原型图换脸精修（换装/新场景默认流程，需用户提供参考图）

脸以用户提供的最原始原型图为准（`assets/reference/face.png`、`front.png`）。不要靠提示词抽脸，不要拿场景参考图当底图保脸。用户未提供参考图时跳过本流程，只靠文字形象锚点生图并目检。

1. 先直生对应服装/场景/动作（中文四段提示词，脸部身份段照常写，但不指望抽中原脸）。
2. 拼图：左侧放原型 face.png 脸部裁切（横向 18%–82%、纵向 0–72%，缩放到 512×1024），右侧放直生图（768×1024），拼成 1280×1024 输入图。
3. Qwen-Image-Edit-2511 编辑拼图，输出 768×1024、steps 4、guidance 1.0、task_types `element,id`，中文指令按此结构：

```
左侧成年女性是最原始原形象脸部参考，右侧成年女性是<当前服装>与<当前场景>，输出单张竖幅照片，只保留右侧服装场景构图，把右侧成年女性脸部换成左侧最原始原形象同一张脸，[用户定义的脸部锚点]，[用户定义的发型锚点]，[用户定义的身材锚点]，<当前服装完整款式保持不变>，<对应场景>，<具体动作>，精修服装细节，去除左侧参考图区域，去除拼图分界，其余姿势、背景、光线保持不变，超写实摄影，真实照片，哑光肤质，竖幅构图，焦点清晰
```

4. 当前服装不含[默认饰品]时，指令里加「去除[默认饰品]」；含则保留。动作没画对要在旁白里明说。

## 三、ComfyUI 渠道英文提示词（显式 NSFW）

ComfyUI 的 Krea2 类底模吃英文完整句子（自然语言段落），不要用中文逗号短语堆叠。结构：

- 开头写画风与人数：`Photorealistic candid photo of exactly two adults: one 20-year-old adult woman and one adult man.` 双人互动场景写清 `exactly two adults`、`single penis`，防多余器官/人物碎片。
- 形象段完整写：[用户定义的形象锚点英文版]（可用上方 CORE 结构填充）。
- 衣着状态段按当前场景写（OUTFIT-A/B/C/D 结构填充用户定义款式），胸已露不提文胸、内裤已脱不写内裤。
- 动作段写清姿势、身体朝向、插入/接触的具体状态（如 genitals joined、penis inserted inside her vagina），表情随情绪。
- 场景与光影段跟随上下文，强写实：matte realistic skin、film grain、natural window light，不要动漫/CGI。
- 尺寸与步数按所用底模/LoRA 的推荐值（Krea2 Turbo 类一般 640×960 或 832×1216、8–16 步、CFG 1），具体见 `comfyui-workflows.md`。

## 四、交付前目检清单

1. 脸：与用户定义的脸部锚点一致、成年感，与原型参考图（如有）一致。
2. 头发与标志性饰品：按用户定义齐全（侧/背面也不能丢），没有变成冲突的发型/饰品变体。
3. 身材：按用户定义的身材锚点，没缩水也没夸张失真；该露时没被头发/手/衣物遮挡。
4. 衣着状态与场景一致：默认服装款式细节完整；内衣为用户定义的成套款式；只穿内裤没被加回文胸；全裸没被加回内裤/遮挡布；没有多出不属于该款式的装饰。
5. 画风：真人写实照片感、哑光肤、无油腻 CGI/塑料感/卡通感；隔衣乳头与体液量真实克制。
6. 表情与动作对场景情绪，身体朝向与解剖位置正确。
7. 不合格先改图修正一遍；改图失败直接发原图并说明，不宣称已改好。检查只判断是否需要改图，不自行判断能不能交付。
