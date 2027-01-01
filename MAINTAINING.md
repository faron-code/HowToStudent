# 🔧 维护手册 · Maintaining HowToStudent

> 这份文档写给**维护者**（含未来认领地区的志愿者）。目标：让内容不会悄悄过期，也让任何人都能接手。
> 最后更新：2027-01-01

---

## 1. 角色

| 角色 | 职责 | 工作量 |
|---|---|---|
| **核心维护者** | 合并 PR、处理 Issue、发布 CHANGELOG、跑季度复核 | 每月 1–2 小时 |
| **地区维护者** | 只负责 1 个地区页：季度复核链接与政策、处理该地区的 Issue | 每季度约 30 分钟 |
| **贡献者** | 提 PR / Issue，不需要任何承诺 | 按兴趣 |

认领地区：在 [`docs/regions/README.md`](./docs/regions/README.md) 的表格里把「待认领」改成你的 GitHub handle。

---

## 2. 复核节奏

| 频率 | 做什么 | 怎么做 |
|---|---|---|
| **每周（自动）** | 链接可用性检查 | GitHub Actions [`link-check.yml`](./.github/workflows/link-check.yml) 自动跑，结果看 Actions 日志与 artifact |
| **每季度** | 全量复核 1 次 | 按下面「季度清单」逐项过 |
| **每年** | 政策类页面至少复核 1 次 | 重点看金额、门槛、期限、签证规则 |
| **随时** | 处理 Issue / PR | 见第 4 节 |

内容超过 **365 天**未复核，会自动被标「待复核」：

```bash
python3 scripts/check_freshness.py            # 列出所有超期页面
python3 scripts/check_freshness.py --strict   # CI 用：有超期页面则退出码非 0
```

---

## 3. 季度复核清单（每地区约 30 分钟）

1. **打开本地区的官方入口主页**（如 studentaid.gov、gov.uk、canada.ca、moe.gov.sg），确认域名没换、页面没 404；
2. **逐条点开页面里的外部链接**，失效的替换或删除（不要保留「暂时打不开」的链接）；
3. **核对三条最容易变的内容**：
   - 申请/报名的**时间窗口**（是否还写的是上一年）；
   - **谁能申请**（资格条款有没有收紧，比如新增居住年限、新增 PAL）；
   - **义务性条款**（服务期、bond、打工上限、签证条件）——这类写错会害人；
4. **确认金额仍是「指向官网」而非写死**；若之前有人写死了数字，改成链接；
5. **更新该页 `核实日期：YYYY-MM-DD`**（改成今天）；
6. 若政策有实质变化，在 [`CHANGELOG.md`](./CHANGELOG.md) 加一行说明；
7. 提 PR，标题格式：`review(<地区>): 2027Q1 复核`。

---

## 4. 处理 Issue / PR

### PR 合并前检查

- [ ] 只改动了相关文件，没有顺手大改无关内容
- [ ] 新链接落在官方域名（`.gov` / `.edu` / `.ac.uk` / `.gc.ca` / `.gov.au` / `.go.jp` …）
- [ ] 没有写死会过期的金额、额度、免费时长
- [ ] 有 `核实日期：YYYY-MM-DD` 且是本次复核日期
- [ ] 中英文件若同时改动，内容一致（不一致要在 PR 里说明以哪版为准）
- [ ] 新增地区页已在 `docs/regions/README.md` 登记

### 常见 Issue 的处理口径

| Issue 类型 | 处理方式 |
|---|---|
| 链接失效 | 优先找官方新地址；找不到就删掉该条，**不保留死链** |
| 金额过时 | 改为「以官网为准」+ 官方链接，而不是换成新数字 |
| 政策变化 | 请贡献者附官方公告链接，核实后更新并记 CHANGELOG |
| 「代认证/代办」推广 | 直接关闭，不合并 |
| 争议性经验分享 | 无官方来源即关闭（内容标准第 5 条） |

---

## 5. 变更记录规范

每个合并的 PR 在 [`CHANGELOG.md`](./CHANGELOG.md) 顶部加一行：

```markdown
- 2027-01-01 · 🇺🇸 美国 · 新增 SHIP waiver 说明与 IRS Pub.519 链接（核实 2027-01-01）
```

格式：`日期 · 地区 · 变更内容（核实日期）`。**金额调整不单独记**，因为本仓库不写死金额。

---

## 6. 语言维护

- 中文是主语言；英文页为镜像/摘要，**允许先中文后英文**；
- 英文页若落后于中文，在页顶加 `> ⚠️ translation outdated (中文版已更新至 YYYY-MM-DD)`；
- 翻译不需要逐字对应：表格与官方链接必须一致，叙述可以更短。

---

## 7. 发布与自动化

| 文件 | 作用 |
|---|---|
| `.github/workflows/link-check.yml` | 每周一 02:00 UTC 跑 lychee 链接检查，报告设为 artifact；不阻塞合并（gov 站点常拦爬虫） |
| `.github/workflows/freshness.yml` | 每月 1 日跑内容时效检查，输出到 Step Summary |
| `scripts/check_freshness.py` | 扫描所有 md 的 `核实日期`，输出超期清单；`--strict` 供 CI 使用 |
| `.github/ISSUE_TEMPLATE/` | 两类 Issue：纠错/失效、新增地区或内容 |
| `.github/PULL_REQUEST_TEMPLATE.md` | PR 检查清单 |

手动跑链接检查（本地，需安装 lychee）：

```bash
lychee --no-progress --max-concurrency 8 README.md README.en.md 'docs/**/*.md'
```

> lychee 对政府站点偶发超时/403，属已知误报；只有确定 404 才需要改。

---

## 8. 接手 checklist（新维护者第一周）

1. 读 [`README.md`](./README.md)、[`CONTRIBUTING.md`](./CONTRIBUTING.md)、本文件；
2. 选一个地区，在 `docs/regions/README.md` 登记维护者；
3. 跑一次 `python3 scripts/check_freshness.py`，看哪些页面超期；
4. 挑最简单的一页做一次复核，提 PR（熟悉流程）；
5. 之后按季度清单执行即可。
