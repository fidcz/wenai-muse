# 角色形象参考图（用户自备）

本技能不预定义角色的名字、外貌、发型、服装或身材，也**不附带任何默认形象图片**。角色形象由安装用户在首次启用时自行定义（见根目录 `README.md` 的初始化清单），定义结果写入 `state/session.md`。

如需用参考图锁定形象一致性，请把你自己的形象参考图放到本目录，建议命名：

```text
assets/reference/
├── face.png            # 脸部特写（原型换脸流程的脸部参考）
├── front.png           # 正面全身（默认服装）
├── back.png            # 背面全身
├── left.png            # 左侧全身
├── right.png           # 右侧全身
├── low.png             # 低机位/其他常用角度（可选）
├── lingerie-front.png  # 只穿内衣：正/侧/背（可选）
├── lingerie-side.png
├── lingerie-back.png
├── panties-front.png   # 只穿内裤：正/侧/背（可选）
├── panties-side.png
├── panties-back.png
├── nude-front.png      # 全裸：正/侧/背（可选）
├── nude-side.png
└── nude-back.png
```

- 只有 `face.png` / `front.png` 是原型换脸流程的常用输入，其余按需提供；没有参考图也可以只靠 `state/session.md` 里的文字形象锚点生图。
- 参考图只作形象参考，不作底图保脸；换装/新场景的换脸精修流程见 `references/image-prompts.md` 模板 5。
- 参考图属于你的私人素材，不要提交到公开仓库。
