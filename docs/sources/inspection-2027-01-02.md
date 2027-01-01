# 巡检记录 2027-01-02

## 像素画素材（均未在 index.json 中出现过）

| 名称 | 链接 | 内容 | 借鉴点 |
|---|---|---|---|
| iso-pixie | https://github.com/frosthecker/iso-pixie | 2:1 等距 cozy farm 地形包（plains/rivers/sands/waterfalls + spritesheets）+ Pillow 生成器 | 等距地形接缝处理、统一光源方向；道具沿 2:1 网格摆放不出错 |
| folklore-sprite-grids | https://github.com/0xuezhang985/folklore-sprite-grids | 27 只民俗生物精灵，3×3 网格 PNG + 批次 JSON + 校验清单 | 网格化批量出图 + JSON 校验图集规格，正好对上山海经批量铺开的流程 |
| free-cc0-pixel-game-kits | https://github.com/spriteai-org/free-cc0-pixel-game-kits | 三套 CC0 2D kit，237 件资产 + 17 音效，含 catalog.csv | 用 catalog.csv 管理资产清单；注意：画是 AI 生成的，只能当基线不能当范本 |
| awesome-free-game-assets | https://github.com/loocnguyn/awesome-free-game-assets | 600+ 免费素材索引，每条标 license 与来源 | **每件都带 license 字段**——我们 index.json 当前缺这一列，应补 |

## Agent 变现（2027-01 在跑的）

| 项目 | 收钱方式 | 收入证据（等级） | 可借鉴一步 | 主要风险 |
|---|---|---|---|---|
| SEOBOT | 49 美元/月的"AI SEO 代理"，替用户做完整链路 | TrustMRR 读 Stripe API：$36,634/月（2026-10-16）**第三方验证** | 定位从"工具"改成"替你干活的代理"，定价锚点对比雇人成本 | API 成本随用量走，毛利受挤压；7 月到 10 月数字在回落 |
| Heyron | 49 美元/月订阅，个人 AI agent + 创作者社群 | TrustMRR/Stripe：累计 $326,618，近 30 天 $15,282（**第三方验证**） | 上线前 $10 预售筛真需求：617 人付费 → 270 转化，43.8% | 留存崩：峰值 $62,946 后连跌 7 个月；低价竞品（Agent37 $4.76/月）压价 |
| AgentaOS | merchant of record 抽成 + 订阅，1 人 + AI agent 团队 | $9.5K MRR **当事人自述**（Indie Hackers 访谈，未独立验证） | 第一天就收费 + 收入与用户销售额挂钩；AI 接管 onboarding/客服/运营 | 涉及他人资金，支付与账本代码必须留人工复核；抽成模式合规成本高 |

结论：能跑出钱的都不是"更聪明的 agent"，而是**把一条已经跑通的人工流程整段接过来收月费**；留存比拉新先崩，是这类项目的共性。
