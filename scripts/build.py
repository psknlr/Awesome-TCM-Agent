"""Render the two catalogues and the flat export. Python 3.10+, standard library."""
from __future__ import annotations
import argparse
import csv
import io
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/resources.json"
GROUPS = {
    "research": ("科研与证据综合", "Research and evidence synthesis"),
    "classics": ("古籍与医案", "Classical texts and historical cases"),
    "dialogue": ("交互问诊与辨证", "Interactive consultation and syndrome reasoning"),
    "specialty": ("针灸与多模态", "Acupuncture and multimodal agents"),
    "tools": ("检索工具与技能", "Retrieval, MCP and skills"),
    "benchmarks": ("评测基准", "Benchmarks"),
    "infrastructure": ("评测工具与基础模型", "Evaluation tools and base models"),
}
ACCESS = {
    "source": ("源码", "Code"), "partial": ("部分实现", "Partial code"),
    "archive": ("存档", "Archive"), "service": ("在线服务", "Service"),
    "paper": ("期刊或会议", "Publication"), "preprint": ("预印本", "Preprint"),
    "docs": ("仓库仅文档", "Docs only"), "sample": ("样例与申请", "Samples + request"),
    "data": ("数据", "Data"), "gated": ("协作评分", "Team scoring"),
    "model": ("模型", "Model"), "skill": ("技能", "Skill")
}
LABEL = {
    "paper": ("论文", "Paper"), "preprint": ("预印本", "Preprint"),
    "data": ("数据", "Data"), "site": ("官网", "Site"),
    "org": ("机构说明", "Institute"), "lab": ("工作台", "Studio"),
    "terms": ("语料来源", "Sources"), "models": ("权重", "Weights"),
    "doi": ("DOI", "DOI"), "docs": ("文档", "Docs"),
    "retriever": ("检索器", "Retriever"), "rubric": ("量表", "Rubric"),
    "baseline": ("回归结果", "Regression results"), "notice": ("使用说明", "Use terms")
}
PRIMARY = ["paper", "preprint", "data", "site", "models", "docs", "doi"]
REQUIRED = {"id", "group", "name", "access", "repository", "links", "license",
            "zh", "en", "checked", "evidence"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def url_check(url):
    parts = urlsplit(url)
    require(parts.scheme == "https" and parts.hostname and not parts.username
            and not re.search(r"[\s<>|()\[\]]", url), f"Invalid URL: {url}")


def primary(row):
    if row["repository"]:
        return row["repository"]
    return next(row["links"][k] for k in PRIMARY if k in row["links"])


def validate(rows):
    ids, urls, names = set(), set(), set()
    for row in rows:
        require(set(row) - {"name_zh"} == REQUIRED, f"Check fields: {row.get('id')}")
        key = row["id"]
        require(re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", key) and key not in ids, key)
        require(row["group"] in GROUPS and row["access"] in ACCESS, key)
        require(date.fromisoformat(row["checked"]).isoformat() == row["checked"], key)
        require(set(row["links"]) <= LABEL.keys(), key)
        require(row["repository"] or set(PRIMARY).intersection(row["links"]), key)
        name = row["name"].casefold()
        require(name not in names, f"Repeated name {name}")
        names.add(name)
        if row["repository"]:
            require(re.fullmatch(r"https://github.com/[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+",
                                 row["repository"]), key)
            require(any(f["role"] == "readme" for f in row["evidence"]), key)
        if row["access"] in {"source", "partial", "skill"}:
            require(any(f["role"] == "file" for f in row["evidence"]), key)
        for l in ("zh", "en"):
            require(len(row[l]) == 2, key)
        for s in [row["name"], row.get("name_zh", row["name"]), *row["zh"], *row["en"], row["license"] or "unknown"]:
            require(s.strip() and not re.search(r"[|<>\n\r\[\]]", s), key)
        if row["license"]:
            require(any(f["role"] == "license" for f in row["evidence"]), key)
        for f in row["evidence"]:
            url_check(f["url"])
            require(f["role"] in {"file", "readme", "license", "companion"}, key)
            require(re.fullmatch("[0-9a-f]{40}", f["blob_sha"]), key)
            if f["role"] != "companion":
                require(f["url"].startswith(row["repository"] + "/blob/"), key)
        for url in [*row["links"].values(), *([row["repository"]] if row["repository"] else [])]:
            url_check(url)
            norm = url.casefold().rstrip("/")
            require(norm not in urls, f"Duplicate URL: {url}")
            urls.add(norm)
        ids.add(key)
    require({r["group"] for r in rows} == set(GROUPS), "Missing section")
    return {r["id"]: r for r in rows}


def link(label, url):
    return f"[{label}]({url})"


def display_name(row, zh):
    return row.get("name_zh", row["name"]) if zh else row["name"]


def format_row(row, i):
    zh = i == 0
    name = link(display_name(row, zh), primary(row))
    refs = [link(LABEL[k][i], u) for k, u in row["links"].items() if u != primary(row)]
    for f in row["evidence"]:
        if f["role"] == "file":
            refs.append(link("文件" if zh else "File", f["url"]))
            break
    if row["license"]:
        license_url = next(f["url"] for f in row["evidence"] if f["role"] == "license")
        refs.append(link(row["license"], license_url))
    badge = ACCESS[row["access"]][i]
    if refs:
        badge += " · " + " · ".join(refs)
    description, limit = row["zh" if zh else "en"]
    return f"| **{name}** | {description} | {badge}<br>{limit} |"


def render(rows, lang, standalone=False):
    zh = lang == "zh"
    i = 0 if zh else 1
    by_id = {r["id"]: r for r in rows}
    stamp = max(r["checked"] for r in rows)
    size = [sum(r["group"] in subset for r in rows) for subset in
            [list(GROUPS)[:4], ["tools"], ["benchmarks"], ["infrastructure"]]]
    counts = (["系统与工作流", "组件", "基准", "评测工具与模型"] if zh else
              ["systems and workflows", "components", "benchmarks", "evaluation tools and models"])
    total = f"**收录 {len(rows)} 项**" if zh else f"**{len(rows)} entries**"
    stats = total + "　·　" + "  /  ".join(f"{t} {n}" if zh else f"{n} {t}" for n, t in zip(size, counts))
    title = "# Awesome TCM Agent" + (" · 中医药智能体" if zh else "")
    description = ("按研究任务查找中医药智能体、可复用组件与评测基准。每项都说明能看到什么、还缺什么，以及如何核对来源。" if zh else
                   "Find agents, components and benchmarks for Traditional Chinese Medicine (TCM) by task. Each entry identifies the public artifact and its limits.")
    meta = (f"最近核查 {stamp}" if zh else f"Last checked {stamp}")
    parts = [title, description]
    if zh:
        parts += ["*A curated guide to Traditional Chinese Medicine agents, evidence sources and benchmarks.*"]
    if not standalone:
        parts += [("[English](README.en.md) · [选型与评测](docs/guide.zh.md) · [JSON](data/resources.json) · [CSV](data/resources.csv) · [贡献指南](CONTRIBUTING.md)" if zh else
                   "[简体中文](README.md) · [Study guide in Chinese](docs/guide.zh.md) · [JSON](data/resources.json) · [CSV](data/resources.csv) · [Contribute](CONTRIBUTING.md)")]
    parts += [stats + "　·　" + meta]
    toc = [link("倪海厦专题" if zh else "Ni Haixia", "#nihaixia")]
    toc.extend(link(n[i], "#" + key) for key, n in GROUPS.items())
    toc += [link("如何评估" if zh else "Evaluation", "#evaluation"),
            link("收录规则" if zh else "Curation", "#curation")]
    parts.append(" · ".join(toc))
    def template(key):
        body = (ROOT / f"docs/{key}.{lang}.md.in").read_text(encoding="utf-8").strip()
        def ref(m):
            row = by_id[m[1]]
            return link(m[2] or display_name(row, zh), primary(row))
        return re.sub(r"\{\{([a-z0-9-]+)(?:\|([^}]+))?\}\}", ref, body)
    parts += [template("start")]
    for group, heading in GROUPS.items():
        members = [r for r in rows if r["group"] == group]
        parts += [f'<a name="{group}"></a>', f"## {heading[i]}"]
        header = ("| 项目 | 可以研究什么 | 公开材料与限制 |" if zh else
                  "| Project | What to study | Access and limitations |")
        parts.append("\n".join([header, "| --- | --- | --- |"] + [format_row(r, i) for r in members]))
    parts += [template("end")]
    output = "\n\n".join(parts) + "\n"
    anchors = re.findall(r'<a name="([^"]+)">', output)
    require(len(set(anchors)) == len(anchors) and
            set(re.findall(r"\]\(#([^)]+)\)", output)) <= set(anchors), "Broken anchor")
    require("{{" not in output and "}}" not in output, "Unresolved reference")
    for url in re.findall(r"\]\(([^)]+)\)", output):
        if url.startswith("https://"):
            url_check(url)
        elif not url.startswith("#"):
            require(not standalone and (url in {"README.md", "README.en.md", "data/resources.csv"} or (ROOT / url).is_file()), f"Missing {url}")
    return output


def export(rows):
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["id", "group", "name", "name_zh", "access", "primary", "description_zh", "limit_zh",
                     "description_en", "limit_en", "license_hint", "checked", "links", "evidence_files"])
    for r in rows:
        values = [r["id"], r["group"], r["name"], r.get("name_zh", ""), r["access"], primary(r), *r["zh"], *r["en"],
                  r["license"] or "", r["checked"], " ".join(r["links"].values()),
                  " ".join(f["url"] for f in r["evidence"])]
        writer.writerow([("'" + x if x.lstrip().startswith(("=", "+", "-", "@")) else x) for x in values])
    return "\ufeff" + out.getvalue()


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true", help="Fail if committed outputs are stale")
    cli.add_argument("--standalone", choices=["zh", "en"], help="Print a portable README")
    args = cli.parse_args()
    rows = json.loads(SOURCE.read_text(encoding="utf-8"))
    validate(rows)
    if args.standalone:
        print(render(rows, args.standalone, standalone=True), end="")
        return
    outputs = {"data/resources.csv": export(rows)}
    outputs.update({"README.md": render(rows, "zh"), "README.en.md": render(rows, "en")})
    for name, body in outputs.items():
        path = ROOT / name
        if args.check:
            require(path.is_file() and path.read_bytes() == body.encode(), f"Regenerate {name}")
        else:
            path.write_bytes(body.encode())
    print(f"OK: {len(rows)} entries, {len(GROUPS)} groups, {sum(len(r['evidence']) for r in rows)} file references.")


if __name__ == "__main__":
    main()
