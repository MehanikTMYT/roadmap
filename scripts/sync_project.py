#!/usr/bin/env python3
"""Mirror data/mods.yaml (+ data/availability.json) onto a GitHub Projects board.

One draft item per mod, matched by the "ID" text field, so reruns update cards instead of duplicating them.
Board columns are the built-in Status field, whose options are replaced by our statuses on first run.
mods.yaml stays the source of truth: edit the plan there, not on the board.

Needs a token with the `project` scope (gh auth token, or PROJECT_TOKEN in Actions).
Usage: python3 scripts/sync_project.py [--owner MehanikTMYT] [--title "..."] [--dry-run]
"""
import argparse
import json
import os
import subprocess
import sys
import time

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from refresh import ROOT, SECTIONS, TARGET_MC, alerts, link, official_build  # noqa: E402

STATUSES = [  # (name, colour, description) — order is the column order on the board
    ("USE_READY", "GREEN", "официальная сборка 26.1.2 есть"),
    ("DONE", "GREEN", "наш порт готов и проверен"),
    ("USE_OURS", "GREEN", "используем нашу сборку"),
    ("QA", "YELLOW", "сборка или порт есть, идёт проверка"),
    ("REBASE", "ORANGE", "код под 26.1 уже есть — синхронизировать и довести"),
    ("PORT", "RED", "нужен перенос на 26.1.2 / NeoForge"),
    ("MERGE", "PURPLE", "поглощается нашим Compendium/Core"),
    ("REF", "BLUE", "донор идей"),
    ("WAIT", "GRAY", "ждём ветку, релиз или решение по зависимости"),
    ("BLOCKED_LICENSE", "PINK", "ARR, нестандартная или отсутствующая лицензия"),
    ("BLOCKED_DEPS", "PINK", "упирается в зависимости (Create)"),
    ("BLOCKED_SOURCE", "PINK", "нет исходников"),
    ("OPTIONAL", "GRAY", "необязательная ветка"),
    ("SKIP", "GRAY", "сознательно не используем"),
]
PLANS = ["USE", "PORT", "REBASE", "MERGE", "REF", "WAIT", "OPTIONAL", "QA", "SKIP"]
TEXT_FIELDS = ["ID", f"Сборка {TARGET_MC}", "Upstream", "Наш форк", "Заметки", "Расхождения"]


def gql(query, **variables):
    args = ["gh", "api", "graphql", "-f", f"query={query}"]
    for k, v in variables.items():
        args += ["-F" if isinstance(v, (int, bool)) else "-f", f"{k}={v}"]
    env = dict(os.environ)
    if os.environ.get("PROJECT_TOKEN"):
        env["GH_TOKEN"] = os.environ["PROJECT_TOKEN"]
    for attempt in range(5):
        r = subprocess.run(args, capture_output=True, text=True, env=env)
        if r.returncode == 0:
            return json.loads(r.stdout)["data"]
        if "rate limit" in r.stderr.lower() or "abuse" in r.stderr.lower() or "too quickly" in r.stderr.lower():
            time.sleep(60 * (attempt + 1))
            continue
        raise RuntimeError(r.stderr.strip() or r.stdout.strip())
    raise RuntimeError("rate limited: " + r.stderr.strip())


def gql_json(query, variables):
    """Variant for inputs that need real JSON (lists of options)."""
    env = dict(os.environ)
    if os.environ.get("PROJECT_TOKEN"):
        env["GH_TOKEN"] = os.environ["PROJECT_TOKEN"]
    r = subprocess.run(["gh", "api", "graphql", "--input", "-"], input=json.dumps({"query": query, "variables": variables}),
                       capture_output=True, text=True, env=env)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or r.stdout.strip())
    out = json.loads(r.stdout)
    if out.get("errors"):
        raise RuntimeError(json.dumps(out["errors"], ensure_ascii=False))
    return out["data"]


FIELDS_Q = """fields(first: 50) { nodes {
  ... on ProjectV2FieldCommon { id name dataType }
  ... on ProjectV2SingleSelectField { options { id name } } } }"""


def find_or_create_project(owner, title, repo):
    data = gql("query($login:String!){ user(login:$login){ id projectsV2(first:50){ nodes { id number title url } } } }", login=owner)
    for p in data["user"]["projectsV2"]["nodes"]:
        if p["title"] == title:
            return p
    p = gql("mutation($o:ID!,$t:String!){ createProjectV2(input:{ownerId:$o,title:$t}){ projectV2 { id number title url } } }",
            o=data["user"]["id"], t=title)["createProjectV2"]["projectV2"]
    rid = gql("query($o:String!,$n:String!){ repository(owner:$o,name:$n){ id } }", o=owner, n=repo)["repository"]["id"]
    gql("mutation($p:ID!,$r:ID!){ linkProjectV2ToRepository(input:{projectId:$p,repositoryId:$r}){ clientMutationId } }",
        p=p["id"], r=rid)
    gql("mutation($p:ID!,$d:String!,$r:String!){ updateProjectV2(input:{projectId:$p,shortDescription:$d,readme:$r}){ clientMutationId } }",
        p=p["id"], d=f"Порты и статусы модов Minecraft {TARGET_MC} / NeoForge",
        r=f"Доска генерируется из https://github.com/{owner}/{repo} (`data/mods.yaml`) скриптом `scripts/sync_project.py`.\n"
          "Меняйте план в mods.yaml — правки карточек на доске перезапишутся при следующей синхронизации.")
    print("created project", p["url"], file=sys.stderr)
    return p


def ensure_fields(project):
    pid = project["id"]
    fields = {f["name"]: f for f in gql("query($p:ID!){ node(id:$p){ ... on ProjectV2 { %s } } }" % FIELDS_Q, p=pid)["node"]["fields"]["nodes"] if f}

    def single_select(name, options, existing=None):
        want = [o[0] for o in options]
        if existing and [o["name"] for o in existing.get("options", [])] == want:
            return existing
        opts = [{"name": n, "color": c, "description": d} for n, c, d in options]
        if existing:
            q = "mutation($f:ID!,$o:[ProjectV2SingleSelectFieldOptionInput!]){ updateProjectV2Field(input:{fieldId:$f,singleSelectOptions:$o}){ projectV2Field { ... on ProjectV2SingleSelectField { id name options { id name } } } } }"
            return gql_json(q, {"f": existing["id"], "o": opts})["updateProjectV2Field"]["projectV2Field"]
        q = "mutation($p:ID!,$n:String!,$o:[ProjectV2SingleSelectFieldOptionInput!]){ createProjectV2Field(input:{projectId:$p,dataType:SINGLE_SELECT,name:$n,singleSelectOptions:$o}){ projectV2Field { ... on ProjectV2SingleSelectField { id name options { id name } } } } }"
        return gql_json(q, {"p": pid, "n": name, "o": opts})["createProjectV2Field"]["projectV2Field"]

    fields["Status"] = single_select("Status", STATUSES, fields.get("Status"))
    fields["Раздел"] = single_select("Раздел", [(t, "GRAY", k) for k, t in SECTIONS.items()], fields.get("Раздел"))
    fields["План"] = single_select("План", [(p, "BLUE", "") for p in PLANS], fields.get("План"))
    fields["In Progress"] = single_select("In Progress", [("work", "YELLOW", "работа идёт"), ("ready", "GREEN", "работа завершена"), ("todo", "GRAY", "не начат")], fields.get("In Progress"))
    for name in TEXT_FIELDS:
        if name not in fields:
            fields[name] = gql("mutation($p:ID!,$n:String!){ createProjectV2Field(input:{projectId:$p,dataType:TEXT,name:$n}){ projectV2Field { ... on ProjectV2Field { id name } } } }",
                               p=pid, n=name)["createProjectV2Field"]["projectV2Field"]
    return fields


def existing_items(project, id_field):
    items, cursor = {}, None
    while True:
        q = """query($p:ID!,$c:String){ node(id:$p){ ... on ProjectV2 { items(first:100, after:$c){ pageInfo { hasNextPage endCursor }
          nodes { id content { ... on DraftIssue { id title } }
                  fieldValueByName(name:"ID"){ ... on ProjectV2ItemFieldTextValue { text } } } } } } }"""
        page = gql(q, p=project["id"], **({"c": cursor} if cursor else {}))["node"]["items"]
        for n in page["nodes"]:
            key = (n.get("fieldValueByName") or {}).get("text")
            if key:
                items[key] = n
        if not page["pageInfo"]["hasNextPage"]:
            return items
        cursor = page["pageInfo"]["endCursor"]


def project_text(value):
    """Keep UTF-8 text fields within the Projects limit; full notes stay in the body."""
    return value.encode("utf-8")[:1000].decode("utf-8", errors="ignore")


def card(m, av):
    gh = av.get("github") or {}
    body = [f"**План:** {m['plan']} · **Статус:** {m['status']}", ""]
    if m.get("source"):
        body.append(f"- Upstream: {link(m['source'])}" + (f" (ветки 26.x: {', '.join(gh['port_branches'][:5])})" if gh.get("port_branches") else ""))
    if m.get("fork"):
        body.append(f"- Наш форк: {link(m['fork'])}")
    if m.get("modrinth"):
        body.append(f"- Modrinth: https://modrinth.com/mod/{m['modrinth']}")
    if m.get("curseforge"):
        body.append(f"- CurseForge: https://www.curseforge.com/minecraft/mc-mods/{m['curseforge']}")
    if gh.get("license"):
        body.append(f"- Лицензия upstream: {gh['license']}")
    if m.get("notes"):
        body += ["", m["notes"]]
    body += ["", f"_Синхронизировано из `data/mods.yaml` (id `{m['id']}`)._"]
    return m["name"], "\n".join(body)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--owner", default="MehanikTMYT")
    ap.add_argument("--repo", default="roadmap")
    ap.add_argument("--title", default=f"Minecraft {TARGET_MC} roadmap")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only", nargs="+", metavar="ID", help="sync only these mod IDs; leave other cards untouched")
    args = ap.parse_args()

    mods = yaml.safe_load(open(os.path.join(ROOT, "data", "mods.yaml")))
    if args.only:
        selected = set(args.only)
        unknown = selected - {m["id"] for m in mods}
        if unknown:
            ap.error("unknown mod IDs: " + ", ".join(sorted(unknown)))
        mods = [m for m in mods if m["id"] in selected]
    apath = os.path.join(ROOT, "data", "availability.json")
    avail = json.load(open(apath)) if os.path.exists(apath) else {}
    if args.dry_run:
        for m in mods:
            print(m["id"], m["status"], card(m, avail.get(m["id"], {}))[0])
        return

    project = find_or_create_project(args.owner, args.title, args.repo)
    fields = ensure_fields(project)
    have = existing_items(project, fields["ID"])
    opt = {name: {o["name"]: o["id"] for o in fields[name]["options"]} for name in ("Status", "Раздел", "План", "In Progress")}

    created = updated = 0
    for m in mods:
        av = avail.get(m["id"], {})
        title, body = card(m, av)
        item = have.get(m["id"])
        if item is None:
            res = gql("mutation($p:ID!,$t:String!,$b:String!){ addProjectV2DraftIssue(input:{projectId:$p,title:$t,body:$b}){ projectItem { id } } }",
                      p=project["id"], t=title, b=body)
            item_id = res["addProjectV2DraftIssue"]["projectItem"]["id"]
            created += 1
        else:
            item_id = item["id"]
            gql("mutation($d:ID!,$t:String!,$b:String!){ updateProjectV2DraftIssue(input:{draftIssueId:$d,title:$t,body:$b}){ draftIssue { id } } }",
                d=item["content"]["id"], t=title, b=body)
            updated += 1
        values = {
            "Status": {"singleSelectOptionId": opt["Status"].get(m["status"])},
            "Раздел": {"singleSelectOptionId": opt["Раздел"].get(SECTIONS.get(m["section"]))},
            "План": {"singleSelectOptionId": opt["План"].get(m["plan"])},
            "In Progress": {"singleSelectOptionId": opt["In Progress"].get(m.get("in_progress", "ready"))},
            "ID": {"text": m["id"]},
            f"Сборка {TARGET_MC}": {"text": official_build(av) or ""},
            "Upstream": {"text": m.get("source") or ""},
            "Наш форк": {"text": m.get("fork") or ""},
            "Заметки": {"text": (m.get("notes") or "")[:1000]},
            "Расхождения": {"text": "; ".join(alerts(m, av))},
        }
        parts, variables = [], {"p": project["id"], "i": item_id}
        for n, (name, value) in enumerate(values.items()):
            if value.get("singleSelectOptionId", "") is None:
                continue
            if "text" in value:
                value = {"text": project_text(value["text"])}
            variables[f"v{n}"] = value
            parts.append(f'f{n}: updateProjectV2ItemFieldValue(input:{{projectId:$p,itemId:$i,fieldId:"{fields[name]["id"]}",value:$v{n}}}){{ clientMutationId }}')
        decl = "".join(f",$v{n}:ProjectV2FieldValue!" for n in range(len(values)) if f"v{n}" in variables)
        gql_json(f"mutation($p:ID!,$i:ID!{decl}){{ {' '.join(parts)} }}", variables)
        print(f"{'+' if item is None else '~'} {m['id']}", file=sys.stderr)
        time.sleep(0.7)

    print(f"{project['url']}  created={created} updated={updated}")


if __name__ == "__main__":
    main()
