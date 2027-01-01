# Changelog

本项目的所有重要变更按日期倒序记录。格式：`日期 · 地区/模块 · 变更内容（核实日期）`。
**金额调整通常不单独记录**——本仓库不写死会过期的金额，具体数字一律指向官网。

---

## 2027-01-01 · 地区扩张 + 双语化

### 新增

- 🌍 **地区专区**（全新板块 `docs/regions/`）
  - `README.md` 地区索引（中英双语，含覆盖状态与维护者名单）
  - `_模板.md` 地区页模板（含提交前自检清单）
  - `国际通用.md` 跨国通用：GitHub 学生包、JetBrains、Autodesk、Azure for Students、Microsoft 365、Apple/Adobe/Figma/Notion/MATLAB 教育价、ISIC、认证材料与代认证风险
  - `美国.md` FAFSA、教育抵税 AOTC/LLC、IRS Pub.519、免费报税、CPT/OPT、SHIP/Marketplace/Medicaid、州级资助（CA/NY/TX）、SNAP、学签与 SEVIS
  - `英国.md` Student Finance、2027 新政提示、Council Tax 全日制学生豁免、16–19 Bursary、硕博贷款、Student visa 与 IHS、Chevening
  - `加拿大.md` 联邦助学金/贷款、各省入口（OSAP/BC/QC/AB）、T2202 学费抵免、学签与 PAL、校外打工上限、PGWP、SIN
  - `澳大利亚.md` Youth Allowance/Austudy、HECS-HELP/FEE-HELP、OSHC、学签 500 工时上限、TFN 报税、Australia Awards
  - `新加坡.md` Tuition Grant（3 年服务期 + 2 名担保人）、MOE 助学金、HESL、学生准证与打工限制
  - `中国香港.md` WFSFAA（TSFS/NLSFT/车船津贴）、NMTSS、非本地生签证与打工限制、IANG
  - `日本.md` JASSO 学习奖励费、MEXT、授业料减免、国民健康保险学生减免、资格外活动许可（28 小时）
- 🇬🇧 **英文文档**（`docs/en/`）
  - `README.md` 英文文档索引（如实标注翻译状态）
  - `regions/global.md` 跨国通用（英文全量）
  - `regions/united-states.md` 美国页（英文全量）
- 🛠️ **维护自动化**
  - `scripts/check_freshness.py` 扫描各页 `核实日期`，超过 365 天自动标记超期；`--strict` 供 CI 使用
  - `.github/workflows/link-check.yml` 每周自动链接检查（lychee，不阻塞合并）
  - `.github/workflows/freshness.yml` 每月内容时效检查
  - `.github/ISSUE_TEMPLATE/` 纠错与失效反馈、新增地区或内容 两个模板 + config
  - `.github/PULL_REQUEST_TEMPLATE.md` PR 检查清单
- 📘 `MAINTAINING.md` 维护手册：角色、季度复核清单、PR 合并口径、变更记录规范、接手 checklist
- 📄 `CHANGELOG.md` 本文件

### 修改

- `README.md` 重写：顶部语言切换（简体中文 · English）、新增「按地区导航」、地区徽章、维护机制表、Roadmap 更新到 2027 年、更新日期徽章 2027.01
- `README.en.md` 新增：英文主页，与中文版互相切换
- `docs/README.md` 重写：置顶「按地区」导航，补充文档规范
- `CONTRIBUTING.md` 重写：新增地区认领流程、地区页模板指引、三条硬规矩、英文版说明

### 核实

- 各页统一核实日期 **2027-01-01**
- 本轮核对的官方入口：studentaid.gov、irs.gov、studyinthestates.dhs.gov、travel.state.gov、gov.uk（student-finance / council-tax / 1619-bursary-fund）、canada.ca（student-aid）、servicesaustralia.gov.au、moe.gov.sg（tuition-grant-scheme 及其申请/担保人/服务期子页）、wfsfaa.gov.hk、jasso.go.jp、studyinjapan.go.jp

### 修复

- 新加坡教育部旧入口 `moe.gov.sg/financial-matters/financial-aid` 已失效，改用 `moe.gov.sg/financial-matters` 与 `moe.gov.sg/financial-matters/tuition-grant-scheme`

---

## 2026-10-12 · 早期内容

- `docs/官方查询入口大全.md` 上线（中国大陆官方入口，逐条核实）
- `docs/竞赛白名单-2025-2028学年.md` 上线（47 项白名单）
- `docs/学生免费权益清单.md` 上线（GitHub 学生包 / JetBrains / Autodesk）
- `README.md` 首版：内容标准、板块规划、贡献方式
