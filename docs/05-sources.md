# 素材索引（148 条）

外部像素素材的沉淀：每条只留「画的是什么 + 能借什么」，不抄素材本身，不存图片。
全量结构化数据在 `docs/sources/index.json`，查询用 `tools/sources.py`。

> 2026-12-31：与本地巡检合并去重，117 → 148 条。

## 一、怎么用

1. 要画某只 → 先看下面「按角色反查」，直接跳到相关几条
2. 要画某个题材（水/雾/藤蔓/室内）→ `python3 tools/sources.py 水 光影`
3. 借的是**做法**不是**图**：写到对应角色档的「画法要点」里，再落成参数

## 二、按角色反查

| 角色 | 参考条目 | 借什么 |
|---|---|---|
| 蜗牛 | Snail Mail、16x16 Pigeon·Shrimp·Bee·Snail Pack、Animated Pixel Slug、Cute forest pixel art kit | 壳用两三圈同心色带旋进去；软体靠前后段错位蠕动，宽度不变只改弯曲 |
| 蝉 / 甲虫 | Ambient Pixel Art Insects、LPC beetle、gb funky fauna | 8×8 也能认种：触角/翅/腿挑两样画清；六足三点支撑交替，身体只起伏一格 |
| 螃蟹 / 寄居蟹 / 招潮蟹 | Horseshoe Crab and Coral、Horseshoe Crab Topdown、Assorted 32x32 creatures、Dull Aquatic | 甲壳是一整片硬壳＋中脊＋两侧提亮，腿藏壳下；限 4 色：暗部+主色+亮面+高光 |
| 老龟 | 16x16 Animated Turtle、Pond Pals Art Pack、Cute Pixel Animals | 壳占整体三分之二，头四鳍各 2~3 像素；四色下靠剪影分种 |
| 蛙 | Pond Pals Art Pack、gb funky fauna、SunnyLand Woods | 蛙是蹲姿宽嘴；同网格摆比例才统一 |
| 鱼 / 海马 / 扇贝 | Fish (DB32)、Coral Reef、Underwater Diving Pack、Seafoam | 真鱼靠体型比＋鳍位区分；水下远景整块灰蓝、越远越淡 |
| 松鼠 | Squirrels、Pixel Squirrel、2D Trees | 大尾弧线＋前爪抱；尾巴滞后一帧摆才有蓬松感；家族靠改比例扩列 |
| 刺猬 | Cute Pixel Animals、gb funky fauna | 刺有统一走向；小尺寸靠耳/尾/体型取两样 |
| 猫头鹰 / 乌鸦 | Owl and Raven Sprites、Animal Pack Redux | 圆脸盘＋耳簇＋短翅是鸮；长喙长尾单色是鸦 |
| 白鹭 / 水鸟 | LPC Birds、Pond Pals Art Pack、16x16 Duck | 长颈 S 形、腿细如线；水里移动身体几乎不动，尾摆头点两帧 |
| 萤火虫 | pixelfx、Fairydust 8、Moonlight 15、Particle Pack | 各自错拍的短脉冲；核亮黄→外圈橙→最外近背景，三阶不羽化 |
| 水母 | Primary Jellies、Coral Reef | 半透明靠隔格留空；伞盖只外缘一圈亮像素 |

## 三、按题材

### 动物与轮廓
- **Tiny Creatures**（OGA）：16×16 只做粗外轮廓＋一块主色＋一个高光
- **gb funky fauna**（OGA，CC0）：四色下靠图案不靠颜色分种，限色辨识的极限练习
- **Cute Pixel Animals**（OGA）：9×9~37×37 同一套，看小尺寸靠哪三样特征
- **Assorted 32x32 creatures**（OGA，CC0）：4 色分配＝暗部／主色／亮面／高光

### 植物与花草
- **Plant Tileset**（OGA，2025）：小角色视角把草做巨；茎-叶-花三段独立可拼
- **Drawing Jungle Vines**（OGA，CC0）：主藤一条曲线＋侧枝叶簇交替；轮廓用深一档同色不描黑
- **Bamboo Tiles**（OGA）：一列可重复竹竿＋换色换粗细造景深
- **Tree Collection v2.6** / **2D Trees**：树干两色；树冠色块组团不描叶
- **LPC Flowers / Plants / Fungi / Wood**：蘑菇奶油伞盖＋一条深色下沿就出体积
- **Lotus Flowers**（OGA，CC0）：瓣数 5~7 的形态，像素化后只留两层花瓣

### 水
- **Underwater Diving Pack**（OGA，CC0）：远景整块灰蓝，气泡小而稀竖直升
- **LPC Animated Water and Waterfalls**：水做成透明层叠在石/沙上；三套波光错开播
- **Pixel Art Lake Assets**：漂浮物只画顶面受光＋一条贴水线；涟漪两帧细线宽 1px
- **Moonlight 15** / **Benten Pond**（Lospec）：夜水反光只取最上两格青

### 雾与暗部
- **Fog Animation**（OGA，CC0）：大块低对比缓慢推移，不做颗粒；两层不同速
- **2D Modified Dark Forest Tileset**：树冠外缘渐隐进黑，不是贴在黑上
- **Moonlight 15**（Lospec）：阴影落深蓝不用黑

### 场景与构图
- **Magic Cliffs Environment**：远山/中景/近景三张分开出图
- **Forest Background** / **SunnyLand Woods**：层数固定，各层独立循环错速即视差
- **Zelda-like tilesets**：屋顶两级明度、墙面平色，体积靠阴影块
- **Classical Temple Tiles**：三像素一柱＋柱间留空＝列柱节奏
- **Asian Autumn - Environment**：石灯笼三段明度；雾是整片半透明不是颗粒

### 道具与室内
- **[LPC] House interior and decorations**：家具拆柜体＋柜顶两层可换
- **Various Containers**（OGA）：容器靠口沿/腰身/底足区分
- **candles, oil lamp…**：道具拆底座＋顶部做组合；火光只两三像素
- **Misc. Dark Fantasy Scenery Sprites**：链条按节做可拼单元

## 四、调色板

| 调色板 | 色数 | 用途 |
|---|---|---|
| Snail Mail | 15 | 自然系：奶白＋橄榄＋青灰 |
| golden-sunset | 5 | 黄昏明度顺序，最深偏紫 |
| Wheat Field | 10 | 麦田：金色两格，暗部深蓝 |
| Harvest | 14 | 秋林：暖色十格＋冷灰蓝两格压影 |
| Verdant Valley | 24 | 全天花光：一条梯度换时段 |
| Seafoam | 8 | 水下全层次，紫压阴影 |
| Moonlight 15 | 15 | 夜水：亮青只给反光 |
| Autumn Decay | 6 | 逆光树影，四暖两冷 |
| Brazilian Afternoon | 35 | 暖光金橙＋冷影青蓝，硬分界 |
| Daifuku Delights 24 | 24 | 柔和拟人小动物的粉紫 |
| magicolor 16 | 16 | 冷暖两阶在米白交汇，角色＋自然通吃 |

## 五、工具

```bash
python3 tools/sources.py --list          # 标签与数量
python3 tools/sources.py 蜗牛             # 按生物名（内置别名表）
python3 tools/sources.py 水 光影           # 交集
python3 tools/sources.py --tag 调色板
python3 tools/sources.py --id 12         # 单条原始记录
```
