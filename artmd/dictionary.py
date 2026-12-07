"""ArtMD Master Visual Prompt Dictionary (v1.0) — Single Source of Truth.

Design:
  - 12 canonical visual domains, 142 atomic one-line keys (`domain.key`), each carrying:
      * key: stable machine identifier
      * label: canonical Chinese display label
      * subblock: optional entity header (`[P1]`, `[M1]`, `[O1]`, `[O2]`)
      * options: controlled vocabulary / standard value hints for AI extraction
  - Every module branch (`product`, `product_no_person`, `material`, `character`) ONLY prunes
    domains/keys from this single dictionary — never invents new keys or renames fields.
"""

from __future__ import annotations

from typing import Any

DICT_VERSION = "1.0"

# Each domain: (domain_key, domain_title, [(field_key, label, subblock_or_None, options_hint)])
PROMPT_DICTIONARY: list[tuple[str, str, list[tuple[str, str, str | None, str]]]] = [
    ("canvas", "1. 画幅与构图锁", [
        ("aspect", "画幅比例", None, "1:1 方图 / 4:3 / 3:2 / 16:9 横幅 / 2.4:1 超宽 / 3:4 竖图 / 9:16 竖屏"),
        ("orientation", "画面方向", None, "横向宽幅 / 竖向 / 正方形"),
        ("composition_rule", "构图法则", None, "三分法 / 中心对称 / 对角线构图 / 黄金螺旋 / 框架构图 / 引导线构图"),
        ("symmetry", "对称与平衡", None, "严格对称 / 局部平衡 / 偏心不对称留白"),
        ("visual_weight", "视觉重心", None, "左上 / 正中 / 右中 / 右下偏心 / 对角双重心"),
        ("subject_area_pct", "主体画面占比", None, "紧凑 10%-20% / 标准 25%-40% / 大特写 55%-80%"),
        ("crop_top", "上边裁切", None, "完整留空 / 贴近顶边 / 裁切头顶或背景上部"),
        ("crop_bottom", "下边裁切", None, "完整露出底座 / 裁切胸部以下 / 裁切桌面边缘 / 不露腰腿"),
        ("crop_left", "左边裁切", None, "完整留白 / 裁切边桌一角 / 裁切配角半身"),
        ("crop_right", "右边裁切", None, "完整留白 / 裁切椅背或人物肩臂 / 延伸出画"),
        ("crop_edges", "四边裁切总览", None, "汇总上下左右四边切点与禁止入画元素"),
        ("backdrop", "背景基底", None, "纯白无缝棚底 / 实景室内 / 户外自然 / 科技CGI阵列"),
    ]),
    ("camera", "2. 镜头与光学锁", [
        ("shot_scale", "景别", None, "微距极近特写 / 紧致特写 / 近景胸像 / 半身中景 / 全身全景 / 远景"),
        ("camera_pitch", "机位俯仰角", None, "平视 0-10° / 略高 15-30° / 高机位俯拍 35-50° / 大俯拍 55-75° / 纯顶视 85-90° / 仰拍 -15°"),
        ("camera_yaw", "机位水平角", None, "正正面 / 前斜 30° / 45° 三分之四侧面 / 90° 纯侧面 / 背面斜侧"),
        ("camera_height", "机位高度", None, "贴地低机位 / 桌面齐平 / 眼平高度 / 站立俯视 / 高空俯拍"),
        ("lens_focal", "镜头焦段", None, "24mm 广角 / 35mm 人文 / 50mm 标准 / 85mm 人像 / 100mm 微距 / 135mm 长焦压缩"),
        ("perspective_distortion", "透视与畸变", None, "自然无畸变 / 轻微广角张力 / 近似正交等距轴测"),
        ("aperture_dof", "光圈与景深", None, "浅景深 f/1.8-2.8 / 中等景深 f/4-5.6 / 深景深全景清晰 f/8-11"),
        ("focus_plane", "焦点平面", None, "锁定在 {{product}} 正面 / 锁定在人物眼神与手部接触点 / 锁定在 [M1] 表面纹理"),
        ("foreground_blur", "前景虚化", None, "无前景遮挡 / 轻微柔焦 / 明显前景虚化框"),
        ("background_blur", "背景虚化", None, "清晰可辨 / 柔和自然虚化 / 奶油级大光斑散景"),
        ("bokeh_shape", "光斑形态", None, "无光斑 / 圆形柔和光斑 / 椭圆形电影光斑"),
        ("motion_blur", "动态模糊", None, "高速快门完全凝固 / 轻微运动拖影"),
    ]),
    ("spatial", "3. 空间与景层分布", [
        ("depth_layers", "前中后景层次", None, "前景元素 -> 中景核心 -> 后景远端"),
        ("foreground_zone", "前景层内容", None, "底部边缘道具 / 桌面近端 / 虚化遮挡物"),
        ("midground_zone", "中景层内容", None, "[O1] 核心主体与 [P1] 人物交互区"),
        ("background_zone", "背景层内容", None, "建筑墙面 / 窗景 / 阵列延伸 / 虚化环境"),
        ("perspective_type", "空间透视类型", None, "一点透视 / 两点透视 / 轴测斜向网格 / 平面正交俯拍"),
        ("axis_angles", "主轴线条角度", None, "水平垂直 0°/90° / 双斜向 ±28° 轴测 / 单斜向 45°"),
        ("leading_lines", "主导视觉动线", None, "桌边、线缆、手臂或几何阵列引导视线汇向主体"),
        ("negative_space", "实景留白与疏密", None, "实拍空间内的疏密对比（非平面留白）"),
        ("space_enclosure", "空间封闭度", None, "紧凑私密室内 / 开阔明亮客厅 / 开放户外 / 无边界深暗空间"),
    ]),
    ("objects", "4. 物品本体与场景阵列锁", [
        ("subject_placement", "落位与占比", "[O1] 核心主体", "{{product}} 或 {{subject}} 在画面中的精确坐标与占比"),
        ("product_pose", "摆放与朝向", "[O1] 核心主体", "直立 / 平放 / 倾斜 15° / 露出顶面与窄侧面"),
        ("support", "承托与接触面", "[O1] 核心主体", "浅灰哑光桌面 / 木质边桌 / 悬浮微距底座 / 手掌托持"),
        ("proportions", "体量包围盒", "[O1] 核心主体", "大致占格体量（紧凑直立小家电/扁平盒体，禁抄原品外观专利细节）"),
        ("material_finish", "主体光影衔接", "[O1] 核心主体", "主体在当前光线下泛用高光与阴影衔接（禁写品牌特征）"),
        ("physical_state", "物理状态与动态", "[O1] 核心主体", "静止稳放 / 开启工作状态 / 指示灯微亮 / 正在充电连接"),
        ("carrier_fit", "材质载体贴合", "[O1] 核心主体", "材质纹理随 {{subject}} 曲面法线自然连续流动"),
        ("interaction", "与周边道具衔接", "[O1] 核心主体", "紧贴/压着/连接哪些道具"),
        ("setting", "场景空间类型", "[O2] 场景道具与背景结构", "现代家居客厅 / 阳光办公桌 / 户外露台 / 暗调科技实验室 / 纯色棚拍"),
        ("props", "环境道具清单", "[O2] 场景道具与背景结构", "逐件列出类别、材质、颜色、位置（零品牌）"),
        ("surfaces", "台面与环境材质", "[O2] 场景道具与背景结构", "桌面、墙面、织物、地板的材质与纹理"),
        ("unit_form", "重复单元形态", "[O2] 场景道具与背景结构", "薄平板 / 厚方块 / 金属散热片 / 微电路走线 / 格栅"),
        ("module_pattern", "阵列几何排布", "[O2] 场景道具与背景结构", "双斜向 ±28° 阶梯矩阵 / 正交网格 / 放射排布 / 自然散落"),
        ("scale_levels", "多级尺寸层级", "[O2] 场景道具与背景结构", "大模块 / 中模块 / 发丝级细线 / 微米点阵嵌套比例"),
        ("density", "疏密与微细节密度", "[O2] 场景道具与背景结构", "极高密度微结构阵列 / 中等结构密度 / 极简干净留白"),
        ("zone_tl", "左上区域细节", "[O2] 场景道具与背景结构", "左上象限的具体物体、材质与明暗"),
        ("zone_tr", "右上区域细节", "[O2] 场景道具与背景结构", "右上象限的具体物体、材质与明暗"),
        ("zone_bl", "左下区域细节", "[O2] 场景道具与背景结构", "左下象限的具体物体、材质与明暗"),
        ("zone_br", "右下区域细节", "[O2] 场景道具与背景结构", "右下象限的具体物体、材质与明暗"),
        ("directional_details", "分区微结构总览", "[O2] 场景道具与背景结构", "各方向微观结构汇总"),
        ("layout", "平铺排布规律", "[O2] 场景道具与背景结构", "网格对齐 / 对角线排布 / 自然散落"),
        ("items", "平铺物品清单", "[O2] 场景道具与背景结构", "逐件物品颜色材质位置"),
        ("spacing", "间距与叠压关系", "[O2] 场景道具与背景结构", "均匀留白间距 / 局部自然叠压"),
    ]),
    ("person_pose", "5. 人物全身与手部动作锁", [
        ("person_placement", "人物落位与裁切", "[P1] 人物主体", "画面方位占比及四边裁切位置"),
        ("body_posture", "整体体姿", "[P1] 人物主体", "正面直立 / 坐姿前倾 / 仰躺靠枕 / 侧倚扶手椅 / 行走抓拍"),
        ("torso_orientation", "躯干朝向与倾角", "[P1] 人物主体", "正对镜头 / 侧转 30° / 向左前倾 / 向后舒展仰靠"),
        ("weight_balance", "重心与支撑点", "[P1] 人物主体", "双脚均匀受力 / 手肘撑桌 / 后背与头枕支撑"),
        ("left_arm_pose", "左臂姿态", "[P1] 人物主体", "自然垂放体侧 / 屈肘撑桌面 / 抬起举过头顶呈 90°"),
        ("left_hand_action", "左手手势与指节", "[P1] 人物主体", "自然微曲 / 左手托腮 / 五指稳握主体下缘"),
        ("right_arm_pose", "右臂姿态", "[P1] 人物主体", "自然垂放体侧 / 屈肘绕过额头上方 / 前伸指向桌面"),
        ("right_hand_action", "右手手势与指节", "[P1] 人物主体", "轻搭在 [O1] 顶部后缘 / 捏持数据线插头 / 握笔书写"),
        ("legs_pose", "双腿姿态", "[P1] 人物主体", "自然并拢直立 / 盘腿 / 坐姿双腿在画框外"),
        ("action_tempo", "动作动态节奏", "[P1] 人物主体", "完全静止放松 / 轻柔操作瞬间 / 自然生活抓拍"),
        ("prompt_core", "核心人物提示词", "[P1] 人物主体", "兼容人物卡模英文核心词"),
    ]),
    ("relations", "6. 人-物-景交互与物理关系锁", [
        ("contact", "接触部位与接触点", None, "哪只手/身体部位碰 [O1] 的哪个精确位置（顶面后缘/侧边/底部）"),
        ("contact_force", "触碰力度与形变", None, "轻搭无形变 / 稳固握持 / 头部压靠抱枕产生真实布料凹陷"),
        ("spatial", "相对位置与距离", None, "[O1] 在 [P1] 哪一侧、高低前后落差与间距"),
        ("scale", "人-物体量对比", None, "[O1] 与人头、手掌或肩宽的精确大小比例"),
        ("occlusion", "遮挡与前后层次", None, "谁在前、谁遮挡谁的哪一部分（严禁穿模）"),
        ("attention", "视线与注意力", None, "注视 [O1] / 闭眼享受 / 望向同伴 / 背对主体"),
        ("usage", "使用情境叙事", None, "正在发生的具体生活或工作动作"),
        ("surface_contact", "载体接触阴影与倒影", None, "底面贴合支撑面，带真实 AO 接触阴影或微弱镜面反射"),
        ("dynamic_fx", "流体/烟雾/粒子动态", None, "无特效 / 细缕热气上升 / 水滴飞溅定格 / 微尘光束"),
    ]),
    ("person_id", "7. 人物身份与脸部锁", [
        ("title", "人物名称", "[P1] 人物主体", "档案标题或角色标识"),
        ("cat_l1", "人群分类", "[P1] 人物主体", "写实女性 / 写实男性 / 儿童 / 其他人物"),
        ("ethnicity", "族群与外貌特征", "[P1] 人物主体", "欧美白人 / 地中海 / 东亚 / 南亚 / 非裔 / 拉丁 / 混血（必填防默认漂移）"),
        ("gender_age", "性别与年龄段", "[P1] 人物主体", "20-28岁年轻女性 / 30-40岁成熟男性 / 青少年"),
        ("skin_tone", "肤色明度与底调", "[P1] 人物主体", "白皙冷调 / 自然暖白 / 浅橄榄肤色 / 健康小麦色 / 深棕肤色"),
        ("skin_texture", "皮肤微观质感", "[P1] 人物主体", "自然真实毛孔与细微光泽 / 淡雀斑 / 杜绝过度磨皮塑料肌"),
        ("face_shape", "脸型与骨相轮廓", "[P1] 人物主体", "鹅蛋脸 / 立体颧骨与清晰下颌线 / 偏圆柔和脸型"),
        ("eyes_brows", "眉眼特征", "[P1] 人物主体", "深棕色眼眸 / 自然野生眉 / 清晰双眼皮 / 睫毛纤长"),
        ("nose_lips", "鼻唇特征", "[P1] 人物主体", "挺拔直鼻 / 自然红润唇形 / 唇部闭合或微启"),
        ("body_build", "体型体态", "[P1] 人物主体", "修长纤细 / 匀称健康 / 健硕运动体型"),
        ("expression", "表情情绪", "[P1] 人物主体", "平静放松 / 温和微笑 / 闭眼惬意聆听 / 专注思考"),
        ("eye_state", "睁闭眼与视线", "[P1] 人物主体", "双眼睁开平视镜头 / 视线看向 [O1] / 视线望向同伴 / 双眼轻闭"),
        ("head_pose", "头部朝向与倾角", "[P1] 人物主体", "正面平直 / 微侧 30° / 仰头斜靠 / 轻俯看桌面"),
    ]),
    ("person_outfit", "8. 人物服装与配饰锁", [
        ("top_type", "上装品类", "[P1] 人物主体", "修身打底衫 / 圆领T恤 / 宽松衬衫 / 针织毛衣 / 西装外套 / 运动夹克"),
        ("top_fit_neck", "上装版型与领口", "[P1] 人物主体", "修身贴合 / 宽松休闲；高领 / 半高领 / 圆领 / V领 / 翻领"),
        ("top_sleeve", "袖长与袖口", "[P1] 人物主体", "无袖 / 短袖 / 七分袖 / 长袖 / 卷起袖口"),
        ("top_material_color", "上装材质与颜色", "[P1] 人物主体", "白色罗纹针织 / 深灰纯棉 / 米白亚麻 / 浅橄榄棉布"),
        ("bottom_outfit", "下装品类与材质", "[P1] 人物主体", "深蓝直筒牛仔裤 / 灰粉背带裤 / 卡其休闲裤 / 画面外不入镜"),
        ("footwear", "鞋履", "[P1] 人物主体", "纯白极简板鞋 / 运动跑鞋 / 画面外不入镜"),
        ("accessories", "配饰与禁用限制", "[P1] 人物主体", "无任何配饰（严禁墨镜、帽子、首饰、手表、耳环、纹身及商标）"),
        ("fabric_drape", "衣物褶皱与垂坠", "[P1] 人物主体", "随肢体弯曲形成自然织物褶皱与受光起伏"),
    ]),
    ("person_hair", "9. 人物发型与妆容锁", [
        ("hair_color", "发色与光泽", "[P1] 人物主体", "深棕色 / 自然黑 / 金棕色 / 亚麻棕，受光处带柔和发丝高光"),
        ("hair_length", "发长", "[P1] 人物主体", "利落短发 / 齐肩中长发 / 过胸长发"),
        ("hair_texture", "发质卷直", "[P1] 人物主体", "顺滑直发 / 自然微卷 / 浓密大卷 / 紧密卷发"),
        ("hair_style", "发型结构", "[P1] 人物主体", "全部向后束起丸子头 / 低马尾 / 中分披肩 / 侧分碎发"),
        ("bangs_strands", "刘海与碎发", "[P1] 人物主体", "无刘海露额头 / 空气刘海 / 脸侧零散自然碎发"),
        ("makeup", "妆容风格", "[P1] 人物主体", "素颜自然 / 清透裸妆 / 精致商业淡妆 / 哑光红唇"),
        ("hands_nails", "手部与指甲细节", "[P1] 人物主体", "自然修剪短甲 / 裸色淡粉美甲 / 酒红美甲 / 皮肤纹理清晰"),
    ]),
    ("material", "10. 材质本体与微观表面锁", [
        ("category", "材质分类", "[M1] 核心材质本体", "金属材质 / 玻璃与透明体 / 陶瓷与釉面 / 织物与皮革 / 木材与石材 / 复合材质"),
        ("base_material", "基底材料", "[M1] 核心材质本体", "阳极氧化铝 / 喷砂黑塑料 / 哑光粗陶 / 拉丝不锈钢 / 磨砂玻璃 / 天然橡木 / 编织亚麻"),
        ("micro_texture", "微观纹理类型", "[M1] 核心材质本体", "细密发丝拉丝 / 微颗粒磨砂 / 荔枝纹皮革 / 清晰木纹导管 / 织物经纬交错"),
        ("texture_scale", "纹理尺度与频次", "[M1] 核心材质本体", "超细微米级 / 细腻均匀 / 粗犷明显肌理"),
        ("roughness", "表面粗糙度", "[M1] 核心材质本体", "镜面极光滑 0.05 / 半哑缎面 0.3 / 哑光磨砂 0.65 / 粗糙质感 0.85"),
        ("clearcoat_gloss", "光泽与清漆层", "[M1] 核心材质本体", "无清漆纯哑光 / 柔润缎面光泽 / 高光釉面透明清漆"),
        ("metallic", "金属度", "[M1] 核心材质本体", "纯非金属 0.0 / 半金属珠光 0.4 / 纯金属导体 1.0"),
        ("anisotropy", "各向异性与拉丝方向", "[M1] 核心材质本体", "无方向性 / 线性单向拉丝 / 同心圆旋纹高光"),
        ("translucency", "透光与折射特性", "[M1] 核心材质本体", "完全不透明 / 半透明磨砂漫透 / 高透折射玻璃 / 次表面散射"),
        ("imperfections", "真实微瑕疵", "[M1] 核心材质本体", "极净无瑕 / 轻微自然织物绒毛 / 细微冷凝水珠 / 真实手工微起伏"),
        ("edge_bevel", "边缘倒角与工艺", "[M1] 核心材质本体", "锐利小倒角 / 精密切削高亮倒角 / 柔和圆角过渡 / 阶梯分层拼缝"),
        ("optical_desc", "综合光学与材质描述", "[M1] 核心材质本体", "完整中文材质复用描述"),
        ("notes", "补充工艺说明", "[M1] 核心材质本体", "额外工艺或复用注意事项"),
    ]),
    ("lighting", "11. 布光、自发光与色彩影调锁", [
        ("key_light", "主光类型与方向", None, "自然窗光 / 柔光箱 / 硬聚光；从左上方 ~45° 射入"),
        ("key_hardness", "主光软硬质地", None, "极柔和漫射 / 半柔定向光 / 锐利硬光"),
        ("fill_ratio", "辅光与明暗光比", None, "柔和补光 1:2 / 自然立体 1:4 / 戏剧高反差 1:8"),
        ("rim_back", "轮廓光与逆光", None, "无轮廓光 / 冷钢蓝顶面轮廓高光 / 暖色侧逆发丝光"),
        ("practicals", "实景可见光源", None, "无 / 窗外日光 / 台灯暖光 / 屏幕微光"),
        ("glow_sources", "自发光元件与色相", None, "底座缝隙强琥珀橙光 / 密集微光点阵 / 无自发光"),
        ("glow_falloff", "光晕扩散与衰减", None, "紧贴缝隙快速衰减 / 柔和局部微辉光"),
        ("glow_reflection", "自发光周边反射", None, "在周围暗金属倒角与台面形成细腻暖色反光"),
        ("shadows", "阴影方向与软硬", None, "向右下方投射柔和短影 / 浓重深暗接触压边影"),
        ("highlights", "高光形态与落点", None, "棱边细腻线状高光 / 曲面柔和大面积漫反射高光"),
        ("time_weather", "拍摄时段与色温", None, "上午明亮日光 5500K / 午后暖阳 4200K / 暗调棚拍冷暖对比"),
        ("palette", "色板比例", None, "主色 50% + 辅色 30% + 点缀色 10%-20%（含实测 Hex）"),
        ("tonal_key", "影调与反差", None, "高调明亮 / 中调均衡 / 低调深暗高对比"),
        ("saturation", "饱和度与白平衡", None, "克制自然低饱和 / 真实标准色彩 / 高对比冷暖分明"),
    ]),
    ("finish", "12. 媒介质感、滤镜与红线约束锁", [
        ("medium", "视觉媒介", None, "真实商业生活方式摄影 / 纪实数码抓拍 / 棚拍微距产品摄影 / 写实级 Octane CGI"),
        ("filter_preset", "滤镜与色彩风格", None, "无滤镜清透数码直出 / 冷中性工业抓拍 / 商业棚拍还原直出 / 富士清透青绿 / 柯达暖调胶片 / 电影青橙调 / 莫兰迪低饱和灰调 / 日系空气感"),
        ("white_balance_cast", "白平衡色偏", None, "精准中性白（严禁偏黄复古） / 轻微偏冷青 / 荧光灯冷白 / 轻微偏暖金"),
        ("shadow_tint", "暗部偏色", None, "中性纯黑灰 / 偏冷青蓝 / 偏暖棕褐 / 偏绿胶片暗部"),
        ("highlight_tint", "高光偏色", None, "中性纯白 / 偏冷白 / 偏暖奶油黄 / 柔和米白"),
        ("tone_curve", "黑位与灰阶曲线", None, "标准自然黑位 / 黑位微抬胶片雾感 / 暗部压实深沉 / 高光柔和滚落"),
        ("texture", "颗粒与锐度", None, "细腻自然胶片颗粒 / 极高微观锐度 / 真实材质纹理清晰"),
        ("color_grading", "后期调色与禁滤镜说明", None, "干净商业直出（严禁擅自加暖黄复古/电影暗调滤镜） / 暖调胶片质感 / 冷峻科技暗调"),
        ("mood", "整体情绪氛围", None, "松弛惬意 / 真实工作坊纪实 / 专业高效 / 高端精密科技 / 温暖治愈"),
        ("avoid", "防跑偏拦截清单", None, "针对本图最易跑偏的错误滤镜、错误结构或错误物件"),
        ("hard_rules", "平台通用红线", None, "严禁任何品牌文字、Logo、水印、白边留白区、圆角相框、海报边框、畸形手指或穿模"),
    ]),
]

# =====================================================================
# BRANCH PRUNING (Branches ONLY prune domains/keys from PROMPT_DICTIONARY)
# =====================================================================
BRANCH_PRUNE: dict[str, dict[str, set[str]]] = {
    "all": {"drop_domains": set(), "drop_keys": set()},
    "product": {
        "drop_domains": {"material"},
        "drop_keys": {
            "canvas.backdrop", "person_id.title", "person_id.cat_l1", "person_pose.prompt_core",
            "objects.carrier_fit", "relations.surface_contact",
        },
    },
    "product_no_person": {
        "drop_domains": {"material", "person_id", "person_hair", "person_outfit", "person_pose"},
        "drop_keys": {
            "canvas.backdrop", "objects.carrier_fit",
            "relations.contact", "relations.contact_force", "relations.spatial",
            "relations.scale", "relations.occlusion", "relations.attention", "relations.usage",
        },
    },
    "material": {
        "drop_domains": {"spatial", "person_id", "person_hair", "person_outfit", "person_pose"},
        "drop_keys": {
            "canvas.aspect", "canvas.orientation", "canvas.crop_top", "canvas.crop_bottom",
            "canvas.crop_left", "canvas.crop_right", "canvas.crop_edges", "canvas.backdrop",
            "objects.product_pose", "objects.support", "objects.proportions", "objects.material_finish",
            "objects.physical_state", "objects.interaction", "objects.setting", "objects.props",
            "objects.surfaces", "objects.unit_form", "objects.module_pattern", "objects.scale_levels",
            "objects.density", "objects.zone_tl", "objects.zone_tr", "objects.zone_bl",
            "objects.zone_br", "objects.directional_details", "objects.layout", "objects.items", "objects.spacing",
            "relations.contact", "relations.contact_force", "relations.spatial", "relations.scale",
            "relations.occlusion", "relations.attention", "relations.usage", "relations.dynamic_fx",
        },
    },
    "character": {
        "drop_domains": {"spatial", "material", "objects", "relations"},
        "drop_keys": {
            "canvas.aspect", "canvas.orientation", "canvas.composition_rule", "canvas.symmetry",
            "canvas.visual_weight", "canvas.subject_area_pct", "canvas.crop_top", "canvas.crop_bottom",
            "canvas.crop_left", "canvas.crop_right", "canvas.crop_edges",
            "lighting.glow_sources", "lighting.glow_falloff", "lighting.glow_reflection",
        },
    },
}


def dictionary_stats() -> dict[str, Any]:
    """Return global dictionary counts and per-branch key counts."""
    domains = len(PROMPT_DICTIONARY)
    total_keys = sum(len(fields) for _, _, fields in PROMPT_DICTIONARY)
    branch_counts = {
        b: export_dictionary_json(b)["field_count"] for b in BRANCH_PRUNE
    }
    return {
        "version": DICT_VERSION,
        "domains": domains,
        "total_keys": total_keys,
        "branches": list(BRANCH_PRUNE.keys()),
        "branch_counts": branch_counts,
    }


def export_dictionary_json(branch: str = "all") -> dict[str, Any]:
    """Return structured JSON dictionary (optionally pruned for a branch) for AI / API consumption."""
    if branch not in BRANCH_PRUNE:
        raise ValueError(f"Unknown branch '{branch}'. Expected one of: {', '.join(BRANCH_PRUNE)}")
    prune = BRANCH_PRUNE[branch]
    d_doms = prune["drop_domains"]
    d_keys = prune["drop_keys"]
    out_domains = []
    count = 0
    for dkey, dtitle, fields in PROMPT_DICTIONARY:
        if dkey in d_doms:
            continue
        f_list = []
        for fkey, label, sub, opts in fields:
            full_k = f"{dkey}.{fkey}"
            if full_k in d_keys:
                continue
            f_list.append({
                "id": full_k,
                "key": fkey,
                "label": label,
                "entity": sub or "",
                "options": opts,
            })
            count += 1
        if f_list:
            out_domains.append({"domain": dkey, "title": dtitle, "fields": f_list})
    return {
        "spec": "ArtMD",
        "version": DICT_VERSION,
        "branch": branch,
        "domain_count": len(out_domains),
        "field_count": count,
        "domains": out_domains,
    }


def export_dictionary_markdown(branch: str = "all") -> str:
    """Render the complete dictionary (or branch-pruned subset) as a clean Markdown reference."""
    payload = export_dictionary_json(branch)
    lines: list[str] = [
        f"# ArtMD 全量视觉提示词操控词典 (Prompt Dictionary v{DICT_VERSION} · 分支: `{branch}`)",
        "",
        f"> 共 **{payload['domain_count']} 大类 · {payload['field_count']} 个原子操控词条**。"
        "AI 反推或改图时，直接按需抽取对应词条并按 `- **字段名**：`值`` 逐行输出；"
        "各版块分支仅做删减，严禁自造字段名。",
    ]
    for dom in payload["domains"]:
        lines += ["", f"## {dom['title']} (`{dom['domain']}`)"]
        last_ent = ""
        for f in dom["fields"]:
            if f["entity"] and f["entity"] != last_ent:
                lines.append(f"### {f['entity']}")
                last_ent = f["entity"]
            elif not f["entity"]:
                last_ent = ""
            lines.append(f"- **{f['label']}** (`{f['id']}`)：{f['options']}")
    return "\n".join(lines).strip() + "\n"


def format_compact_vocab_for_ai(branch: str = "all") -> str:
    """Compact controlled-vocabulary reference block injected directly into LLM system prompts."""
    payload = export_dictionary_json(branch)
    lines: list[str] = [
        f"【ArtMD 统一视觉词典 v{DICT_VERSION}（分支: {branch}，共 {payload['field_count']} 词条；"
        "反推或撰写描述时优先从以下标准术语与可选值域抽取，禁止笼统泛词）】"
    ]
    for dom in payload["domains"]:
        items = "；".join(f"{f['label']}({f['options']})" for f in dom["fields"])
        lines.append(f"- {dom['title']}：{items}")
    return "\n".join(lines)
