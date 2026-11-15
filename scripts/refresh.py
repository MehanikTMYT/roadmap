#!/usr/bin/env python3
"""Refresh the roadmap: check every mod's availability and regenerate STATUS.md.

Sources (all read-only):
  * Modrinth  — is there a neoforge build for the target Minecraft version?
  * CurseForge — same, when CF_API_KEY is set (FTB mods and several others are CurseForge-only).
  * GitHub    — default branch, last push, licence and branches that look like 26.x ports
                (uses GITHUB_TOKEN / GH_TOKEN when set).

Writes data/availability.json and STATUS.md. data/mods.yaml (the plan) is never modified.

Usage: python3 scripts/refresh.py [--only <id> ...] [--offline]
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

import yaml

class UniqueKeyLoader(yaml.SafeLoader):
    """Reject duplicate keys rather than silently losing roadmap facts."""

    def construct_mapping(self, node, deep=False):
        seen = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=deep)
            if key in seen:
                raise yaml.constructor.ConstructorError(
                    "while reading roadmap", node.start_mark,
                    f"duplicate key: {key}", key_node.start_mark)
            seen.add(key)
        return super().construct_mapping(node, deep=deep)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET_MC = os.environ.get("TARGET_MC", "26.1.2")
UA = "MehanikTMYT-roadmap-refresh (+https://github.com/MehanikTMYT/roadmap)"

try:      # slug -> CurseForge projectId (harvest из curse.maven-координат в build.gradle других модов)
    CF_IDS = {k: int(v) for k, v in json.load(open(os.path.join(ROOT, "data", "curseforge-ids.json"))).items()}
except Exception:
    CF_IDS = {}

SECTIONS = {
    "core": "1. Базовое ядро",
    "create": "2. Create ecosystem",
    "food": "2a. Еда / Culinary Compendium",
    "compact": "3b. Compact Industry (наш мод)",
    "mi": "4. Modern Industrialization",
    "oritech": "4b. Oritech",
    "thermal": "4c. Thermal направление (ThermaDucts / CoFH)",
    "dire": "5b. Just Dire Things",
    "mekanism": "5. Mekanism",
    "enderio": "6. Ender IO",
    "ae2": "7. AE2",
    "minecolonies": "8–11. MineColonies",
    "draconic": "12. Draconic Evolution",
    "avaritia": "13. Avaritia",
    "combat": "14–16. Combat",
    "magic": "17. Magic",
    "world": "18–22. Ecology / worldgen / loot / navigation",
    "tools": "31–33. CC / QoL / performance",
    "drones": "33b. Дроны, роботы и автоматизация",
    "bootstrap": "33a. Startup / bootstrap и собственные performance-модули",
}

STATUS_ICON = {
    "DONE": "✅", "USE_READY": "🟢", "USE_OURS": "🟢", "QA": "🧪", "REBASE": "🔁", "PORT": "🛠️",
    "MERGE": "🧩", "REF": "📚", "WAIT": "⏳", "OPTIONAL": "➖", "SKIP": "⛔",
    "BLOCKED_LICENSE": "🔒", "BLOCKED_DEPS": "🧱", "BLOCKED_SOURCE": "❓",
}

# statuses that mean "we still have to build or port something ourselves"
NEEDS_WORK = {"PORT", "REBASE", "WAIT", "BLOCKED_LICENSE", "BLOCKED_DEPS", "BLOCKED_SOURCE"}


def http_json(url, headers=None, retries=3):
    h = {"User-Agent": UA, "Accept": "application/json"}
    h.update(headers or {})
    last = None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            last = e
            if e.code in (403, 429):
                time.sleep(10 * (attempt + 1))
        except Exception as e:  # network hiccup
            last = e
            time.sleep(2)
    raise RuntimeError(f"{url}: {last}")


def modrinth(slug):
    if not slug:
        return None
    q = urllib.parse.urlencode({"loaders": json.dumps(["neoforge"]), "game_versions": json.dumps([TARGET_MC])})
    versions = http_json(f"https://api.modrinth.com/v2/project/{urllib.parse.quote(slug)}/version?{q}")
    if versions is None:
        return {"error": "project not found"}
    return {"neoforge": bool(versions), "latest": versions[0]["version_number"] if versions else None,
            "date": versions[0]["date_published"][:10] if versions else None}


def curseforge(slug, key):
    if not slug or not key:
        return None
    mid = CF_IDS.get(slug)  # /v1/mods/search отдаёт 403 части ключей/регионам — ID добываются harvest'ом (curse.maven в build.gradle)
    if mid:
        mod = (http_json(f"https://api.curseforge.com/v1/mods/{mid}", {"x-api-key": key}) or {}).get("data") or {}
        if mod.get("slug") == slug:
            files = (http_json(f"https://api.curseforge.com/v1/mods/{mid}/files?" + urllib.parse.urlencode(
                {"gameVersion": TARGET_MC, "modLoaderType": 6, "pageSize": 1}), {"x-api-key": key}) or {}).get("data") or []
            return {"neoforge": bool(files), "latest": files[0]["displayName"] if files else None,
                    "date": files[0]["fileDate"][:10] if files else None, "url": (mod.get("links") or {}).get("websiteUrl")}
    try:
        found = http_json("https://api.curseforge.com/v1/mods/search?" + urllib.parse.urlencode(
            {"gameId": 432, "classId": 6, "slug": slug}), {"x-api-key": key}, retries=1)  # search у части ключей 403 — быстро фейлимся, ID приходят из CF_IDS
    except RuntimeError as e:
        return {"error": str(e)[:200]}
    mods = (found or {}).get("data") or []
    if not mods:
        return {"error": "project not found"}
    mod = mods[0]
    files = (http_json(f"https://api.curseforge.com/v1/mods/{mod['id']}/files?" + urllib.parse.urlencode(
        {"gameVersion": TARGET_MC, "modLoaderType": 6, "pageSize": 1}), {"x-api-key": key}) or {}).get("data") or []
    return {"neoforge": bool(files), "latest": files[0]["displayName"] if files else None,
            "date": files[0]["fileDate"][:10] if files else None, "url": (mod.get("links") or {}).get("websiteUrl")}


PORT_BRANCH = re.compile(r"(^|[^0-9.])26(\.|$|[^0-9])")


LOCAL_ROOTS = {"forks", "worktrees", "kubejs-addons", "colonial-addons", "mi-stack",
               "ae-stack", "upstream-refs", "compendium-donors", "yai-stack", "food-addons"}


def github(repo, token):
    if not repo or ":" in repo or "/" not in repo:
        return None
    # fork-поле часто содержит локальный путь или "Owner/Repo (путь)" — чиним до запроса
    repo = repo.split("(")[0].strip()
    segs = repo.split("/")
    if len(segs) != 2 or segs[0] in LOCAL_ROOTS:
        return None  # локальное дерево, а не GitHub-репозиторий
    h = {"Accept": "application/vnd.github+json"}
    if token:
        h["Authorization"] = f"Bearer {token}"
    info = http_json(f"https://api.github.com/repos/{repo}", h)
    if info is None:
        return {"error": "repository not found"}
    branches, page = [], 1
    while page <= 5:
        chunk = http_json(f"https://api.github.com/repos/{repo}/branches?per_page=100&page={page}", h) or []
        branches += [b["name"] for b in chunk]
        if len(chunk) < 100:
            break
        page += 1
    return {"default_branch": info.get("default_branch"), "pushed": (info.get("pushed_at") or "")[:10],
            "license": (info.get("license") or {}).get("spdx_id"), "archived": info.get("archived"),
            "port_branches": [b for b in branches if PORT_BRANCH.search(b) and "fabric" not in b.lower()][:8]}


def check(entry, cf_key, gh_token):
    result = {"checked": dt.date.today().isoformat()}
    for name, fn in (("modrinth", lambda: modrinth(entry.get("modrinth"))),
                     ("curseforge", lambda: curseforge(entry.get("curseforge"), cf_key)),
                     ("github", lambda: github(entry.get("source"), gh_token)),
                     ("fork", lambda: github(entry.get("fork"), gh_token))):
        try:
            value = fn()
        except Exception as e:
            value = {"error": str(e)[:200]}
        if value is not None:
            result[name] = value
    return result


def official_build(av):
    for src in ("modrinth", "curseforge"):
        v = av.get(src) or {}
        if v.get("neoforge"):
            return f"{src}: {v.get('latest')}"
    return None


def alerts(entry, av):
    """Facts that contradict the plan — the reason this roadmap is 'live'."""
    out = []
    build = official_build(av)
    if build and entry["status"] in ("PORT", "REBASE", "WAIT"):
        out.append(f"вышла сборка neoforge {TARGET_MC} ({build}) — возможно, хватит USE")
    if not build and entry["status"] == "USE_READY":
        cf_err = (av.get("curseforge") or {}).get("error")
        if cf_err and not entry.get("modrinth"):
            out.append(f"проверка CurseForge недоступна ({cf_err.split(':')[-1].strip()[:40]}) — сборку проверить вручную")
        elif not av.get("modrinth") and not av.get("curseforge"):
            out.append("ещё не проверялось — запустить refresh")
        else:
            out.append(f"сборка neoforge {TARGET_MC} не найдена — проверить")
    gh = av.get("github") or {}
    if gh.get("port_branches") and entry["status"] == "PORT":
        out.append("в upstream появились ветки 26.x: " + ", ".join(gh["port_branches"][:3]) + " — PORT→REBASE?")
    if gh.get("archived"):
        out.append("upstream архивирован")
    # private forks are invisible to the Actions token, so a 404 there means nothing
    if (av.get("fork") or {}).get("error") and entry.get("fork") and not entry.get("fork_private"):
        error = str(av["fork"]["error"])
        if "404" in error or error == "repository not found":
            out.append("наш форк не найден на GitHub")
        else:
            out.append("проверка нашего форка недоступна — существование не установлено")
    return out


def cell(text):
    return str(text or "").replace("|", "\\|").replace("\n", " ")


def link(repo):
    if not repo:
        return ""
    if repo.startswith("gitlab:"):
        return f"[{repo[7:]}](https://gitlab.com/{repo[7:]})"
    if "/" in repo and "." not in repo.split("/")[0]:
        return f"[{repo}](https://github.com/{repo})"
    return repo


def render(mods, avail):
    today = dt.date.today().isoformat()
    counts = {}
    for m in mods:
        counts[m["status"]] = counts.get(m["status"], 0) + 1
    lines = [f"# Статус сборки Minecraft {TARGET_MC}", "",
             f"Сгенерировано `scripts/refresh.py` — {today}. Не редактировать вручную: план живёт в "
             "`data/mods.yaml`, факты — в `data/availability.json`.", "",
             "## Сводка", "", "| Статус | Кол-во |", "|---|---|"]
    for status in STATUS_ICON:
        if counts.get(status):
            lines.append(f"| {STATUS_ICON[status]} {status} | {counts[status]} |")
    all_alerts = [(m, a) for m in mods for a in alerts(m, avail.get(m["id"], {}))]
    lines += ["", "## ⚠ Расхождения плана и фактов", ""]
    if all_alerts:
        lines += [f"- **{cell(m['name'])}** ({m['status']}): {cell(a)}" for m, a in all_alerts]
    else:
        lines.append("Нет.")
    for key, title in SECTIONS.items():
        rows = [m for m in mods if m["section"] == key]
        if not rows:
            continue
        lines += ["", f"## {title}", "", f"| Мод | План | Статус | In Progress | {TARGET_MC} neoforge | Upstream | Наш форк | Заметки |",
                  "|---|---|---|---|---|---|---|---|"]
        for m in rows:
            av = avail.get(m["id"], {})
            build = official_build(av) or ""
            gh = av.get("github") or {}
            up = link(m.get("source"))
            if gh.get("port_branches"):
                up += " · ветки: " + ", ".join(f"`{b}`" for b in gh["port_branches"][:3])
            lines.append("| " + " | ".join([cell(m["name"]), m["plan"], f"{STATUS_ICON.get(m['status'], '')} {m['status']}", m.get("in_progress", ""),
                                              cell(build), cell(up), cell(link(m.get("fork"))),
                                              cell(m.get("notes")) + (f" · профиль: `{m['profile']}`" if m.get("profile") else "")]) + " |")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*", help="ids to refresh (others keep their last result)")
    ap.add_argument("--offline", action="store_true", help="only re-render STATUS.md")
    args = ap.parse_args()

    mods = yaml.load(open(os.path.join(ROOT, "data", "mods.yaml")), Loader=UniqueKeyLoader)
    ids = [m["id"] for m in mods]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        sys.exit(f"duplicate ids in mods.yaml: {sorted(dupes)}")
    path = os.path.join(ROOT, "data", "availability.json")
    avail = json.load(open(path)) if os.path.exists(path) else {}

    if not args.offline:
        cf_key = os.environ.get("CF_API_KEY")
        gh_token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        if not cf_key:
            print("CF_API_KEY not set: CurseForge checks skipped", file=sys.stderr)
        for m in mods:
            if args.only and m["id"] not in args.only:
                continue
            avail[m["id"]] = check(m, cf_key, gh_token)
            print(f"{m['id']}: {official_build(avail[m['id']]) or '-'}", file=sys.stderr)
            time.sleep(0.3)
        avail = {k: v for k, v in avail.items() if k in ids}
        json.dump(avail, open(path, "w"), ensure_ascii=False, indent=1, sort_keys=True)
        open(path, "a").write("\n")

    open(os.path.join(ROOT, "STATUS.md"), "w").write(render(mods, avail))


if __name__ == "__main__":
    main()
