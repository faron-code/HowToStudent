# 如何贡献 HowToStudent · Contributing

[English](#english) · **简体中文**

感谢你愿意一起完善这份学生指南！一个人覆盖不了所有省份、所有学校和所有国家，这本手册需要每个人的补充。

---

## 你可以做什么

1. **认领一个地区**：成为该地区维护者，每季度复核一次（见 [`MAINTAINING.md`](./MAINTAINING.md)）
2. **补充你所在省份 / 学校 / 国家的政策**（资助、补贴、签证、打工限制等地方差异大的内容）
3. **补充官方入口**：某件事的正规办理网站 / 官方 App
4. **纠错**：过期信息、失效链接、不准确的描述
5. **翻译**：把地区页译成英文（或把英文页译成中文）
6. 修正错别字、排版、失效链接

哪怕只改一个错别字、补一个链接，都非常欢迎。

---

## 内容标准（必须遵守）

为了和营销号、AI 拼凑内容划清界限，**每一条内容都必须包含以下字段，缺项不予收录：**

- **适用人群**：学段（初中 / 高中 / 本科 / 研究生）+ 适用地区或学校
- **成本**：要花多少钱、多少时间、什么门槛
- **收益**：能拿到钱、加分、资格还是资源
- **时间节点**：报名 / 申请的起止时间
- **官方来源**：政府、考试院、学校、主办方官网的**原始链接**
- **证据等级**：`A=官方文件/官网` ＞ `B=学校或主办方通知` ＞ `C=权威媒体报道`（不收 C 级以下）
- **核实日期**：格式 `核实日期：YYYY-MM-DD`，超过一年会被 CI 标记「待复核」

### 三条硬规矩

1. **不写死金额**。资格、认证方式、官方入口可以写死；金额、额度、免费时长一律引导到官网原文（政策一年调几次，写死就整页失效）。
2. **不跨地区套用**。美国 FAFSA、英国 Student Finance、新加坡 Tuition Grant 的资格与义务完全不同。
3. **只收一手官方入口**。`.gov` / `.gov.cn` / `.edu` / `.edu.cn` / `.ac.uk` / `.gc.ca` / `.gov.au` / `.go.jp` 等官方域名；中介、代办、付费咨询、培训机构链接一律不收。

---

## 单条内容模板

```markdown
### 事项名称（例如：国家奖学金申请）

- **适用人群**：全日制本科 / 高职在校生（二年级以上）
- **适用地区**：全国（具体名额以学校为准）
- **成本**：免费，需提交申请材料
- **收益**：本专科生国家奖学金（金额以当年官方文件为准，不在本仓库写死）
- **时间节点**：每年秋季学期，具体以学校通知为准
- **官方来源**：[全国学生资助管理中心](https://www.xszz.edu.cn)
- **证据等级**：A
- **核实日期**：2027-01-01
- **备注 / 避坑**：不向学生收取任何费用，警惕"代写代评"骗局
```

## 新增一个地区页

1. 复制 [`docs/regions/_模板.md`](./docs/regions/_模板.md) → 新建 `docs/regions/<地区名>.md`；
2. 顶部写清「适用地区 / 适用学段 / 核实日期 / 证据等级」，并加语言切换链接；
3. 只填你能核到官方页面的内容，**填不出来就删掉，不要编**；
4. 英文版可选：`docs/en/regions/<region-name>.md`，参考 [`global.md`](./docs/en/regions/global.md)；
5. 在 [`docs/regions/README.md`](./docs/regions/README.md) 的表格里登记该地区（状态 + 维护者）；
6. 本地跑一次 `python3 scripts/check_freshness.py` 确认格式没问题。

---

## 提交方式

- **不会用 Git**：直接在仓库 [Issues](https://github.com/faron-code/HowToStudent/issues) 里贴出你要补充/纠错的内容和官方链接即可，维护者会帮你整理。已有模板：[纠错与失效反馈](./.github/ISSUE_TEMPLATE)、[新增地区或内容](./.github/ISSUE_TEMPLATE)。
- **会用 Git**：Fork → 新建分支 → 在对应 `docs/` 文件中按模板修改 → 提交 Pull Request（PR 模板会给检查清单）。

提交 PR 或 Issue 即表示你同意将内容以 [CC BY-NC-SA 4.0](./LICENSE) 协议共享。

---

## 不接受的内容

- 没有官方来源的"听说""我同学说"、内部消息、玄学经验
- 培训机构、中介、付费咨询、代报名、代认证的推广链接
- 焦虑营销、歧视性内容、与学生权益无关的广告
- 写死会很快过期的金额、额度、免费时长（请改为指向官网）

---

# English

Thanks for helping. No single person can cover every province, school, and country.

## What you can do

1. **Adopt a region** — become its maintainer and re-check quarterly (see [`MAINTAINING.md`](./MAINTAINING.md)).
2. **Add local rules** for your province / school / country (aid, subsidies, visas, work limits).
3. **Add official portals** — the real government/university site or official app for a task.
4. **Fix errors** — outdated info, dead links, inaccurate claims.
5. **Translate** a region page into English (or into Chinese).
6. Typo and formatting fixes are welcome too.

## Content standards (required)

Every entry must state: **who it applies to** (school level + region/institution), **cost**, **payoff**, **deadlines**, **official source link**, **evidence grade** (`A = official document/portal` > `B = institutional notice` > `C = reputable media`; nothing below C), and **date verified** as `核实日期 / date verified: YYYY-MM-DD` — CI flags anything older than 365 days.

### Three hard rules

1. **Never hard-code amounts.** Eligibility, verification steps, and portals can be fixed; figures always link to the live official page.
2. **Do not transfer policies across borders.** US FAFSA, UK Student Finance, and Singapore's Tuition Grant have entirely different obligations.
3. **Official portals only.** `.gov` / `.edu` / `.ac.uk` / `.gc.ca` / `.gov.au` / `.go.jp` and similar official domains. No agencies, agents, paid consultancies, or training providers.

## Adding a region page

1. Copy [`docs/regions/_模板.md`](./docs/regions/_模板.md) to `docs/regions/<region>.md` (Chinese is the primary language).
2. Header must include region, school levels, date verified, evidence grade, and a language switch link.
3. Only include what you can verify against an official page — **delete fields you can't fill, don't invent them**.
4. Optional English page: `docs/en/regions/<region-name>.md` (see [`global.md`](./docs/en/regions/global.md)).
5. Register it in the table in [`docs/regions/README.md`](./docs/regions/README.md) with status and maintainer.
6. Run `python3 scripts/check_freshness.py` locally before submitting.

## How to submit

- **No Git**: open an Issue with the content and official links; a maintainer will format it.
- **With Git**: fork → branch → edit the relevant file → open a PR (the PR template includes a checklist).

Submitting a PR or Issue means you agree to share your contribution under [CC BY-NC-SA 4.0](./LICENSE).

## Not accepted

- Unverified "I heard" claims, insider tips, or anecdotal experience.
- Links promoting agencies, paid consultancies, proxy verification, or training providers.
- Manufactured anxiety, discriminatory content, or unrelated advertising.
- Hard-coded amounts/quotas/free-trial lengths that go stale (link to the official page instead).
