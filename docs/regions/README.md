# 🌍 地区索引 · Region Index

**简体中文** · [English](../en/README.md)

> 🕓 本页最后更新：2027-01-01 · 各地区页的核实日期见各自页顶

> 各地区政策彼此独立，**不要跨地区套用**。每人每页都标注核实日期，超过 365 天的会被自动标「待复核」。

## 覆盖地区 / Covered regions

| 地区 | 重点内容 | 学段 | 状态 | 维护者 |
|---|---|---|---|---|
| 🇨🇳 [中国大陆](../官方查询入口大全.md) | 学籍学历、强基/专项、竞赛白名单、助学贷款、医保征信、维权防骗 | 高中–研究生 | ✅ 已上线（内容最深） | @faron-code |
| 🇺🇸 [美国](./美国.md) · [EN](../en/regions/united-states.md) | FAFSA、教育抵税 AOTC/LLC、免费报税、CPT/OPT、SHIP/Medicaid、州级资助、SNAP、学签与 SEVIS | 高中–研究生 | ✅ 已上线 | @faron-code |
| 🇬🇧 [英国](./英国.md) | Student Finance（学费贷+生活费贷）、2027 新政提示、Council Tax 豁免、16–19 Bursary、硕博贷款、学生签证与 IHS | 16–19 · 本科–研究生 | ✅ 已上线 | 待认领 |
| 🇨🇦 [加拿大](./加拿大.md) | 联邦助学金/贷款、各省入口（OSAP/BC/QC/AB）、T2202 学费抵免、学签与 PAL、校外打工上限、PGWP | 学院–研究生 | ✅ 已上线 | 待认领 |
| 🇦🇺 [澳大利亚](./澳大利亚.md) | Youth Allowance/Austudy、HECS-HELP/FEE-HELP、OSHC、学签 500 工时上限、TFN 报税 | 中学–研究生 | ✅ 已上线 | 待认领 |
| 🇸🇬 [新加坡](./新加坡.md) | Tuition Grant（3 年服务期 + 2 名担保人）、MOE 助学金、HESL、学生准证 | 中学–本科 | ✅ 已上线 | 待认领 |
| 🇭🇰 [中国香港](./中国香港.md) | WFSFAA（TSFS/NLSFT/车船津贴）、NMTSS、非本地生签证与打工限制、IANG | 中小学–研究生 | ✅ 已上线 | 待认领 |
| 🇯🇵 [日本](./日本.md) | JASSO 学习奖励费、MEXT、授业料减免、国民健康保险学生减免、资格外活动许可（28 小时） | 高中–大学院 | ✅ 已上线 | 待认领 |
| 🌍 [跨国通用](./国际通用.md) · [EN](../en/regions/global.md) | GitHub 学生包、JetBrains、Autodesk、Microsoft/Azure、Apple/Adobe/Figma、ISIC、认证材料 | 全学段 | ✅ 已上线 | @faron-code |

**规划中**：德国、荷兰、北欧、马来西亚、韩国（欢迎认领，见下方流程）

---

## 怎么成为某地区维护者

1. 提一个 [新增地区 Issue](../../.github/ISSUE_TEMPLATE)，写明你想认领的地区；
2. 复制 [`_模板.md`](./_模板.md) 新建 `docs/regions/<地区名>.md`；
3. 只填你能**核到官方页面**的内容，每条都写清官方链接与核实日期；
4. 提交 PR，合并后你的名字会出现在上表「维护者」列；
5. 之后每季度按 [`MAINTAINING.md`](../../MAINTAINING.md) 的清单复核一次（约 30 分钟）。

---

## 收地区内容的三条硬规矩

1. **只收官方入口**：政府、考试院、学校、税务机关、移民局、厂商官方教育页。中介、代办、付费咨询一律不收。
2. **不写死金额**：资格、认证方式、入口可以写死；金额、额度、免费时长一律引导到官网原文。
3. **必须写核实日期**：格式 `核实日期：YYYY-MM-DD`，供 CI 自动检查时效。

---

# Region Index (English)

> Policies are region-specific — **never assume one country's rules apply in another**. Every page carries a "date verified"; pages older than 365 days are auto-flagged as "needs review".

| Region | Highlights | Status | Maintainer |
|---|---|---|---|
| 🇺🇸 [United States](../en/regions/united-states.md) (EN) · [中文](./美国.md) | FAFSA, AOTC/LLC education credits, free tax filing, CPT/OPT, SHIP/Medicaid, state aid, SNAP, student visa & SEVIS | ✅ Live | @faron-code |
| 🌍 [Global benefits](../en/regions/global.md) (EN) · [中文](./国际通用.md) | GitHub Student Pack, JetBrains, Autodesk, Microsoft/Azure, Apple/Adobe/Figma, ISIC | ✅ Live | @faron-code |
| 🇬🇧 UK · 🇨🇦 Canada · 🇦🇺 Australia · 🇸🇬 Singapore · 🇭🇰 Hong Kong · 🇯🇵 Japan · 🇨🇳 Mainland China | See the Chinese pages above (translation PRs welcome) | ✅ Live (Chinese) | Unclaimed |

**Want to maintain a region?** Open an Issue, copy [`_模板.md`](./_模板.md), fill in only what you can verify against official pages, and send a PR. After merging, your handle goes in the table above; then re-check quarterly using [`MAINTAINING.md`](../../MAINTAINING.md).

**Three hard rules for region content:** official portals only; never hard-code amounts; always include a `核实日期 / date verified`.
