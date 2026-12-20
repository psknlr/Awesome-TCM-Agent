# 贡献指南 · Contributing

感谢补充原始项目、更新公开范围或纠正不准确的表述。只提供线索时，可以直接使用 Issue 模板。请披露与项目的关联，避免上传病历、密钥、受限数据或无权分发的全文。

Suggestions and corrections are welcome through Issues. Include a primary source, the action the agent performs and what is actually available. Disclose affiliations. Use synthetic examples and keep private records, credentials and restricted data out of the repository.

## 修改条目 · Edit an entry

1. 在 [data/resources.json](data/resources.json) 编辑对应对象，或复制一条结构相近的记录。各组内的数组顺序决定展示顺序。不要直接编辑生成的两份 README 或 CSV。
2. 为中英文分别写一句功能说明和一句使用限制。保留作者原始入口。不要将未经验证的营销数字写成对比结论。
3. 修改导言或评估说明时，编辑 `docs/start.*.md.in` 与 `docs/end.*.md.in`。其中双花括号引用记录 ID，竖线后可指定显示名称。
4. 在仓库根目录使用 Python 3.10 或更高版本运行以下命令。脚本只用标准库，不需要密钥或网络。
5. 提交数据源与重新生成的文件。若按当前版本更新了记录数量，请保留选型指南开头注明日期的历史统计，或明确补写新的日期。

Edit the catalog source and both languages. Run the generator and commit the generated files with your change. Python 3.10+ is sufficient.

```bash
python3 scripts/build.py
python3 scripts/build.py --check
```

## 字段 · Fields

| 字段 | 填写方法 |
| --- | --- |
| id | 稳定、唯一的小写英文短名，允许数字和连字符。Stable lowercase slug. |
| group | research、classics、dialogue、specialty、tools、benchmarks、infrastructure。Choose one. |
| name | 保留项目原名，同名项目加仓库所有者。Use the owner to disambiguate names. |
| name_zh | 可选的中文展示名。Optional Chinese display name. |
| repository | 公共 GitHub 仓库的 HTTPS 地址，没有则填 null。Public GitHub URL or null. |
| links | 原始链接对象。可用 paper、preprint、data、site、terms、models、org、lab、doi、docs、retriever、rubric、baseline、notice。Use direct primary sources. |
| access | source、partial、archive、service、paper、preprint、docs、sample、data、gated、model、skill。This describes access, not scientific quality. |
| license | 填已核实的许可名称或 null。提供对应文本链接，区分代码和数据。Confirmed scope only. |
| zh / en | 两个字符串的数组，依次描述任务和局限。A pair of strings for purpose and limitations. |
| checked | 实际核查日期，格式为 YYYY-MM-DD。Date actually checked. |
| evidence | 每份抽查文件保存 role、url、blob_sha。没有仓库时可用空数组。See roles below. |

仓库至少记录一份 readme。对 source、partial、skill，再记录一份 file。license 指向许可文本或明确的包声明。companion 记录配套仓库中的材料。保留 GitHub 文件页链接，优先使用固定提交链接。文件的 SHA 是 Git blob ID，不是提交哈希。

For a repository entry, include a readme record and, for code or skills, a representative file. Use license for explicit license evidence and companion for a related repository. Record a Git blob ID for the exact file, preferably alongside a commit-pinned URL.

在已检出的目标项目中，可通过以下方式取得当前提交的文件标识。将 README.md 替换为实际文件路径。

```bash
git rev-parse HEAD:README.md
```

## 审核 · Review

检查器负责字段、重复链接、锚点和中英文导出一致性。检查器不会联网，也不会判断原论文是否支持描述。合并前请人工打开原始来源，记录需要登录、另行申请、外部接口或未发布材料的情况。

The checker validates structure and generated output offline. Reviewers should still open the original source, verify the claim and check access restrictions. Inclusion grants no additional rights over third-party materials.
