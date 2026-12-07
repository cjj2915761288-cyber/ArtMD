# ArtMD 全量视觉提示词操控词典 (Prompt Dictionary v1.0 · 分支: `all`)

> 共 **12 大类 · 142 个原子操控词条**。AI 反推或改图时，直接按需抽取对应词条并按 `- **字段名**：`值`` 逐行输出；各版块分支仅做删减，严禁自造字段名。

## 1. 画幅与构图锁 (`canvas`)
- **画幅比例** (`canvas.aspect`)：1:1 方图 / 4:3 / 3:2 / 16:9 横幅 / 2.4:1 超宽 / 3:4 竖图 / 9:16 竖屏
- **画面方向** (`canvas.orientation`)：横向宽幅 / 竖向 / 正方形
- **构图法则** (`canvas.composition_rule`)：三分法 / 中心对称 / 对角线构图 / 黄金螺旋 / 框架构图 / 引导线构图
- **对称与平衡** (`canvas.symmetry`)：严格对称 / 局部平衡 / 偏心不对称留白
- **视觉重心** (`canvas.visual_weight`)：左上 / 正中 / 右中 / 右下偏心 / 对角双重心
- **主体画面占比** (`canvas.subject_area_pct`)：紧凑 10%-20% / 标准 25%-40% / 大特写 55%-80%
- **上边裁切** (`canvas.crop_top`)：完整留空 / 贴近顶边 / 裁切头顶或背景上部
- **下边裁切** (`canvas.crop_bottom`)：完整露出底座 / 裁切胸部以下 / 裁切桌面边缘 / 不露腰腿
- **左边裁切** (`canvas.crop_left`)：完整留白 / 裁切边桌一角 / 裁切配角半身
- **右边裁切** (`canvas.crop_right`)：完整留白 / 裁切椅背或人物肩臂 / 延伸出画
- **四边裁切总览** (`canvas.crop_edges`)：汇总上下左右四边切点与禁止入画元素
- **背景基底** (`canvas.backdrop`)：纯白无缝棚底 / 实景室内 / 户外自然 / 科技CGI阵列

## 2. 镜头与光学锁 (`camera`)
- **景别** (`camera.shot_scale`)：微距极近特写 / 紧致特写 / 近景胸像 / 半身中景 / 全身全景 / 远景
- **机位俯仰角** (`camera.camera_pitch`)：平视 0-10° / 略高 15-30° / 高机位俯拍 35-50° / 大俯拍 55-75° / 纯顶视 85-90° / 仰拍 -15°
- **机位水平角** (`camera.camera_yaw`)：正正面 / 前斜 30° / 45° 三分之四侧面 / 90° 纯侧面 / 背面斜侧
- **机位高度** (`camera.camera_height`)：贴地低机位 / 桌面齐平 / 眼平高度 / 站立俯视 / 高空俯拍
- **镜头焦段** (`camera.lens_focal`)：24mm 广角 / 35mm 人文 / 50mm 标准 / 85mm 人像 / 100mm 微距 / 135mm 长焦压缩
- **透视与畸变** (`camera.perspective_distortion`)：自然无畸变 / 轻微广角张力 / 近似正交等距轴测
- **光圈与景深** (`camera.aperture_dof`)：浅景深 f/1.8-2.8 / 中等景深 f/4-5.6 / 深景深全景清晰 f/8-11
- **焦点平面** (`camera.focus_plane`)：锁定在 {{product}} 正面 / 锁定在人物眼神与手部接触点 / 锁定在 [M1] 表面纹理
- **前景虚化** (`camera.foreground_blur`)：无前景遮挡 / 轻微柔焦 / 明显前景虚化框
- **背景虚化** (`camera.background_blur`)：清晰可辨 / 柔和自然虚化 / 奶油级大光斑散景
- **光斑形态** (`camera.bokeh_shape`)：无光斑 / 圆形柔和光斑 / 椭圆形电影光斑
- **动态模糊** (`camera.motion_blur`)：高速快门完全凝固 / 轻微运动拖影

## 3. 空间与景层分布 (`spatial`)
- **前中后景层次** (`spatial.depth_layers`)：前景元素 -> 中景核心 -> 后景远端
- **前景层内容** (`spatial.foreground_zone`)：底部边缘道具 / 桌面近端 / 虚化遮挡物
- **中景层内容** (`spatial.midground_zone`)：[O1] 核心主体与 [P1] 人物交互区
- **背景层内容** (`spatial.background_zone`)：建筑墙面 / 窗景 / 阵列延伸 / 虚化环境
- **空间透视类型** (`spatial.perspective_type`)：一点透视 / 两点透视 / 轴测斜向网格 / 平面正交俯拍
- **主轴线条角度** (`spatial.axis_angles`)：水平垂直 0°/90° / 双斜向 ±28° 轴测 / 单斜向 45°
- **主导视觉动线** (`spatial.leading_lines`)：桌边、线缆、手臂或几何阵列引导视线汇向主体
- **实景留白与疏密** (`spatial.negative_space`)：实拍空间内的疏密对比（非平面留白）
- **空间封闭度** (`spatial.space_enclosure`)：紧凑私密室内 / 开阔明亮客厅 / 开放户外 / 无边界深暗空间

## 4. 物品本体与场景阵列锁 (`objects`)
### [O1] 核心主体
- **落位与占比** (`objects.subject_placement`)：{{product}} 或 {{subject}} 在画面中的精确坐标与占比
- **摆放与朝向** (`objects.product_pose`)：直立 / 平放 / 倾斜 15° / 露出顶面与窄侧面
- **承托与接触面** (`objects.support`)：浅灰哑光桌面 / 木质边桌 / 悬浮微距底座 / 手掌托持
- **体量包围盒** (`objects.proportions`)：大致占格体量（紧凑直立小家电/扁平盒体，禁抄原品外观专利细节）
- **主体光影衔接** (`objects.material_finish`)：主体在当前光线下泛用高光与阴影衔接（禁写品牌特征）
- **物理状态与动态** (`objects.physical_state`)：静止稳放 / 开启工作状态 / 指示灯微亮 / 正在充电连接
- **材质载体贴合** (`objects.carrier_fit`)：材质纹理随 {{subject}} 曲面法线自然连续流动
- **与周边道具衔接** (`objects.interaction`)：紧贴/压着/连接哪些道具
### [O2] 场景道具与背景结构
- **场景空间类型** (`objects.setting`)：现代家居客厅 / 阳光办公桌 / 户外露台 / 暗调科技实验室 / 纯色棚拍
- **环境道具清单** (`objects.props`)：逐件列出类别、材质、颜色、位置（零品牌）
- **台面与环境材质** (`objects.surfaces`)：桌面、墙面、织物、地板的材质与纹理
- **重复单元形态** (`objects.unit_form`)：薄平板 / 厚方块 / 金属散热片 / 微电路走线 / 格栅
- **阵列几何排布** (`objects.module_pattern`)：双斜向 ±28° 阶梯矩阵 / 正交网格 / 放射排布 / 自然散落
- **多级尺寸层级** (`objects.scale_levels`)：大模块 / 中模块 / 发丝级细线 / 微米点阵嵌套比例
- **疏密与微细节密度** (`objects.density`)：极高密度微结构阵列 / 中等结构密度 / 极简干净留白
- **左上区域细节** (`objects.zone_tl`)：左上象限的具体物体、材质与明暗
- **右上区域细节** (`objects.zone_tr`)：右上象限的具体物体、材质与明暗
- **左下区域细节** (`objects.zone_bl`)：左下象限的具体物体、材质与明暗
- **右下区域细节** (`objects.zone_br`)：右下象限的具体物体、材质与明暗
- **分区微结构总览** (`objects.directional_details`)：各方向微观结构汇总
- **平铺排布规律** (`objects.layout`)：网格对齐 / 对角线排布 / 自然散落
- **平铺物品清单** (`objects.items`)：逐件物品颜色材质位置
- **间距与叠压关系** (`objects.spacing`)：均匀留白间距 / 局部自然叠压

## 5. 人物全身与手部动作锁 (`person_pose`)
### [P1] 人物主体
- **人物落位与裁切** (`person_pose.person_placement`)：画面方位占比及四边裁切位置
- **整体体姿** (`person_pose.body_posture`)：正面直立 / 坐姿前倾 / 仰躺靠枕 / 侧倚扶手椅 / 行走抓拍
- **躯干朝向与倾角** (`person_pose.torso_orientation`)：正对镜头 / 侧转 30° / 向左前倾 / 向后舒展仰靠
- **重心与支撑点** (`person_pose.weight_balance`)：双脚均匀受力 / 手肘撑桌 / 后背与头枕支撑
- **左臂姿态** (`person_pose.left_arm_pose`)：自然垂放体侧 / 屈肘撑桌面 / 抬起举过头顶呈 90°
- **左手手势与指节** (`person_pose.left_hand_action`)：自然微曲 / 左手托腮 / 五指稳握主体下缘
- **右臂姿态** (`person_pose.right_arm_pose`)：自然垂放体侧 / 屈肘绕过额头上方 / 前伸指向桌面
- **右手手势与指节** (`person_pose.right_hand_action`)：轻搭在 [O1] 顶部后缘 / 捏持数据线插头 / 握笔书写
- **双腿姿态** (`person_pose.legs_pose`)：自然并拢直立 / 盘腿 / 坐姿双腿在画框外
- **动作动态节奏** (`person_pose.action_tempo`)：完全静止放松 / 轻柔操作瞬间 / 自然生活抓拍
- **核心人物提示词** (`person_pose.prompt_core`)：兼容人物卡模英文核心词

## 6. 人-物-景交互与物理关系锁 (`relations`)
- **接触部位与接触点** (`relations.contact`)：哪只手/身体部位碰 [O1] 的哪个精确位置（顶面后缘/侧边/底部）
- **触碰力度与形变** (`relations.contact_force`)：轻搭无形变 / 稳固握持 / 头部压靠抱枕产生真实布料凹陷
- **相对位置与距离** (`relations.spatial`)：[O1] 在 [P1] 哪一侧、高低前后落差与间距
- **人-物体量对比** (`relations.scale`)：[O1] 与人头、手掌或肩宽的精确大小比例
- **遮挡与前后层次** (`relations.occlusion`)：谁在前、谁遮挡谁的哪一部分（严禁穿模）
- **视线与注意力** (`relations.attention`)：注视 [O1] / 闭眼享受 / 望向同伴 / 背对主体
- **使用情境叙事** (`relations.usage`)：正在发生的具体生活或工作动作
- **载体接触阴影与倒影** (`relations.surface_contact`)：底面贴合支撑面，带真实 AO 接触阴影或微弱镜面反射
- **流体/烟雾/粒子动态** (`relations.dynamic_fx`)：无特效 / 细缕热气上升 / 水滴飞溅定格 / 微尘光束

## 7. 人物身份与脸部锁 (`person_id`)
### [P1] 人物主体
- **人物名称** (`person_id.title`)：档案标题或角色标识
- **人群分类** (`person_id.cat_l1`)：写实女性 / 写实男性 / 儿童 / 其他人物
- **族群与外貌特征** (`person_id.ethnicity`)：欧美白人 / 地中海 / 东亚 / 南亚 / 非裔 / 拉丁 / 混血（必填防默认漂移）
- **性别与年龄段** (`person_id.gender_age`)：20-28岁年轻女性 / 30-40岁成熟男性 / 青少年
- **肤色明度与底调** (`person_id.skin_tone`)：白皙冷调 / 自然暖白 / 浅橄榄肤色 / 健康小麦色 / 深棕肤色
- **皮肤微观质感** (`person_id.skin_texture`)：自然真实毛孔与细微光泽 / 淡雀斑 / 杜绝过度磨皮塑料肌
- **脸型与骨相轮廓** (`person_id.face_shape`)：鹅蛋脸 / 立体颧骨与清晰下颌线 / 偏圆柔和脸型
- **眉眼特征** (`person_id.eyes_brows`)：深棕色眼眸 / 自然野生眉 / 清晰双眼皮 / 睫毛纤长
- **鼻唇特征** (`person_id.nose_lips`)：挺拔直鼻 / 自然红润唇形 / 唇部闭合或微启
- **体型体态** (`person_id.body_build`)：修长纤细 / 匀称健康 / 健硕运动体型
- **表情情绪** (`person_id.expression`)：平静放松 / 温和微笑 / 闭眼惬意聆听 / 专注思考
- **睁闭眼与视线** (`person_id.eye_state`)：双眼睁开平视镜头 / 视线看向 [O1] / 视线望向同伴 / 双眼轻闭
- **头部朝向与倾角** (`person_id.head_pose`)：正面平直 / 微侧 30° / 仰头斜靠 / 轻俯看桌面

## 8. 人物服装与配饰锁 (`person_outfit`)
### [P1] 人物主体
- **上装品类** (`person_outfit.top_type`)：修身打底衫 / 圆领T恤 / 宽松衬衫 / 针织毛衣 / 西装外套 / 运动夹克
- **上装版型与领口** (`person_outfit.top_fit_neck`)：修身贴合 / 宽松休闲；高领 / 半高领 / 圆领 / V领 / 翻领
- **袖长与袖口** (`person_outfit.top_sleeve`)：无袖 / 短袖 / 七分袖 / 长袖 / 卷起袖口
- **上装材质与颜色** (`person_outfit.top_material_color`)：白色罗纹针织 / 深灰纯棉 / 米白亚麻 / 浅橄榄棉布
- **下装品类与材质** (`person_outfit.bottom_outfit`)：深蓝直筒牛仔裤 / 灰粉背带裤 / 卡其休闲裤 / 画面外不入镜
- **鞋履** (`person_outfit.footwear`)：纯白极简板鞋 / 运动跑鞋 / 画面外不入镜
- **配饰与禁用限制** (`person_outfit.accessories`)：无任何配饰（严禁墨镜、帽子、首饰、手表、耳环、纹身及商标）
- **衣物褶皱与垂坠** (`person_outfit.fabric_drape`)：随肢体弯曲形成自然织物褶皱与受光起伏

## 9. 人物发型与妆容锁 (`person_hair`)
### [P1] 人物主体
- **发色与光泽** (`person_hair.hair_color`)：深棕色 / 自然黑 / 金棕色 / 亚麻棕，受光处带柔和发丝高光
- **发长** (`person_hair.hair_length`)：利落短发 / 齐肩中长发 / 过胸长发
- **发质卷直** (`person_hair.hair_texture`)：顺滑直发 / 自然微卷 / 浓密大卷 / 紧密卷发
- **发型结构** (`person_hair.hair_style`)：全部向后束起丸子头 / 低马尾 / 中分披肩 / 侧分碎发
- **刘海与碎发** (`person_hair.bangs_strands`)：无刘海露额头 / 空气刘海 / 脸侧零散自然碎发
- **妆容风格** (`person_hair.makeup`)：素颜自然 / 清透裸妆 / 精致商业淡妆 / 哑光红唇
- **手部与指甲细节** (`person_hair.hands_nails`)：自然修剪短甲 / 裸色淡粉美甲 / 酒红美甲 / 皮肤纹理清晰

## 10. 材质本体与微观表面锁 (`material`)
### [M1] 核心材质本体
- **材质分类** (`material.category`)：金属材质 / 玻璃与透明体 / 陶瓷与釉面 / 织物与皮革 / 木材与石材 / 复合材质
- **基底材料** (`material.base_material`)：阳极氧化铝 / 喷砂黑塑料 / 哑光粗陶 / 拉丝不锈钢 / 磨砂玻璃 / 天然橡木 / 编织亚麻
- **微观纹理类型** (`material.micro_texture`)：细密发丝拉丝 / 微颗粒磨砂 / 荔枝纹皮革 / 清晰木纹导管 / 织物经纬交错
- **纹理尺度与频次** (`material.texture_scale`)：超细微米级 / 细腻均匀 / 粗犷明显肌理
- **表面粗糙度** (`material.roughness`)：镜面极光滑 0.05 / 半哑缎面 0.3 / 哑光磨砂 0.65 / 粗糙质感 0.85
- **光泽与清漆层** (`material.clearcoat_gloss`)：无清漆纯哑光 / 柔润缎面光泽 / 高光釉面透明清漆
- **金属度** (`material.metallic`)：纯非金属 0.0 / 半金属珠光 0.4 / 纯金属导体 1.0
- **各向异性与拉丝方向** (`material.anisotropy`)：无方向性 / 线性单向拉丝 / 同心圆旋纹高光
- **透光与折射特性** (`material.translucency`)：完全不透明 / 半透明磨砂漫透 / 高透折射玻璃 / 次表面散射
- **真实微瑕疵** (`material.imperfections`)：极净无瑕 / 轻微自然织物绒毛 / 细微冷凝水珠 / 真实手工微起伏
- **边缘倒角与工艺** (`material.edge_bevel`)：锐利小倒角 / 精密切削高亮倒角 / 柔和圆角过渡 / 阶梯分层拼缝
- **综合光学与材质描述** (`material.optical_desc`)：完整中文材质复用描述
- **补充工艺说明** (`material.notes`)：额外工艺或复用注意事项

## 11. 布光、自发光与色彩影调锁 (`lighting`)
- **主光类型与方向** (`lighting.key_light`)：自然窗光 / 柔光箱 / 硬聚光；从左上方 ~45° 射入
- **主光软硬质地** (`lighting.key_hardness`)：极柔和漫射 / 半柔定向光 / 锐利硬光
- **辅光与明暗光比** (`lighting.fill_ratio`)：柔和补光 1:2 / 自然立体 1:4 / 戏剧高反差 1:8
- **轮廓光与逆光** (`lighting.rim_back`)：无轮廓光 / 冷钢蓝顶面轮廓高光 / 暖色侧逆发丝光
- **实景可见光源** (`lighting.practicals`)：无 / 窗外日光 / 台灯暖光 / 屏幕微光
- **自发光元件与色相** (`lighting.glow_sources`)：底座缝隙强琥珀橙光 / 密集微光点阵 / 无自发光
- **光晕扩散与衰减** (`lighting.glow_falloff`)：紧贴缝隙快速衰减 / 柔和局部微辉光
- **自发光周边反射** (`lighting.glow_reflection`)：在周围暗金属倒角与台面形成细腻暖色反光
- **阴影方向与软硬** (`lighting.shadows`)：向右下方投射柔和短影 / 浓重深暗接触压边影
- **高光形态与落点** (`lighting.highlights`)：棱边细腻线状高光 / 曲面柔和大面积漫反射高光
- **拍摄时段与色温** (`lighting.time_weather`)：上午明亮日光 5500K / 午后暖阳 4200K / 暗调棚拍冷暖对比
- **色板比例** (`lighting.palette`)：主色 50% + 辅色 30% + 点缀色 10%-20%（含实测 Hex）
- **影调与反差** (`lighting.tonal_key`)：高调明亮 / 中调均衡 / 低调深暗高对比
- **饱和度与白平衡** (`lighting.saturation`)：克制自然低饱和 / 真实标准色彩 / 高对比冷暖分明

## 12. 媒介质感、滤镜与红线约束锁 (`finish`)
- **视觉媒介** (`finish.medium`)：真实商业生活方式摄影 / 纪实数码抓拍 / 棚拍微距产品摄影 / 写实级 Octane CGI
- **滤镜与色彩风格** (`finish.filter_preset`)：无滤镜清透数码直出 / 冷中性工业抓拍 / 商业棚拍还原直出 / 富士清透青绿 / 柯达暖调胶片 / 电影青橙调 / 莫兰迪低饱和灰调 / 日系空气感
- **白平衡色偏** (`finish.white_balance_cast`)：精准中性白（严禁偏黄复古） / 轻微偏冷青 / 荧光灯冷白 / 轻微偏暖金
- **暗部偏色** (`finish.shadow_tint`)：中性纯黑灰 / 偏冷青蓝 / 偏暖棕褐 / 偏绿胶片暗部
- **高光偏色** (`finish.highlight_tint`)：中性纯白 / 偏冷白 / 偏暖奶油黄 / 柔和米白
- **黑位与灰阶曲线** (`finish.tone_curve`)：标准自然黑位 / 黑位微抬胶片雾感 / 暗部压实深沉 / 高光柔和滚落
- **颗粒与锐度** (`finish.texture`)：细腻自然胶片颗粒 / 极高微观锐度 / 真实材质纹理清晰
- **后期调色与禁滤镜说明** (`finish.color_grading`)：干净商业直出（严禁擅自加暖黄复古/电影暗调滤镜） / 暖调胶片质感 / 冷峻科技暗调
- **整体情绪氛围** (`finish.mood`)：松弛惬意 / 真实工作坊纪实 / 专业高效 / 高端精密科技 / 温暖治愈
- **防跑偏拦截清单** (`finish.avoid`)：针对本图最易跑偏的错误滤镜、错误结构或错误物件
- **平台通用红线** (`finish.hard_rules`)：严禁任何品牌文字、Logo、水印、白边留白区、圆角相框、海报边框、畸形手指或穿模
