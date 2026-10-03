#!/usr/bin/env python3
"""Import community ru_ru translations from published mod jars into our fork's source tree.

Many mods keep translations outside git (Crowdin at build time), so the published jar is the freshest source.
Only keys that exist in our en_us and whose format codes match our English are taken; our own translations win
unless --prefer-release. The merged file goes to src/main/resources/assets/<ns>/lang/ru_ru.json (or --target).

Usage:
  CF_API_KEY=... python3 scripts/lang_import.py REPO NAMESPACE (--modrinth SLUG | --curseforge SLUG | --jar PATH)
      [--mc 26.1.2 --mc 1.21.1] [--target PATH] [--prefer-release] [--dry-run]
"""
import argparse
import io
import json
import os
import re
import sys
import urllib.parse
import urllib.request
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lang_audit import find_lang_dirs, load, placeholders  # noqa: E402

UA = {"User-Agent": "MehanikTMYT-roadmap-lang-import"}


def http(url, headers=None):
    return urllib.request.urlopen(urllib.request.Request(url, headers={**UA, **(headers or {})}), timeout=120).read()


def jar_from_modrinth(slug, versions):
    for mc in versions:
        q = urllib.parse.urlencode({"loaders": json.dumps(["neoforge"]), "game_versions": json.dumps([mc])})
        found = json.loads(http(f"https://api.modrinth.com/v2/project/{slug}/version?{q}"))
        if found:
            f = next((x for x in found[0]["files"] if x["primary"]), found[0]["files"][0])
            return f"modrinth {found[0]['version_number']} ({mc})", http(f["url"])
    return None, None


def jar_from_curseforge(slug, versions):
    h = {"x-api-key": os.environ["CF_API_KEY"], "Accept": "application/json"}
    mods = json.loads(http("https://api.curseforge.com/v1/mods/search?" + urllib.parse.urlencode(
        {"gameId": 432, "classId": 6, "slug": slug}), h))["data"]
    if not mods:
        return None, None
    for mc in versions:
        files = json.loads(http(f"https://api.curseforge.com/v1/mods/{mods[0]['id']}/files?" + urllib.parse.urlencode(
            {"gameVersion": mc, "modLoaderType": 6, "pageSize": 5}), h))["data"]
        if files:
            f = files[0]
            url = f["downloadUrl"] or f"https://edge.forgecdn.net/files/{f['id'] // 1000}/{f['id'] % 1000:03d}/{urllib.parse.quote(f['fileName'])}"
            return f"curseforge {f['displayName']} ({mc})", http(url)
    return None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("namespace")
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--modrinth")
    src.add_argument("--curseforge")
    src.add_argument("--jar")
    ap.add_argument("--mc", action="append")
    ap.add_argument("--target")
    ap.add_argument("--prefer-release", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    versions = args.mc or ["26.1.2", "1.21.1"]

    if args.jar:
        origin, data = args.jar, open(args.jar, "rb").read()
    elif args.modrinth:
        origin, data = jar_from_modrinth(args.modrinth, versions)
    else:
        origin, data = jar_from_curseforge(args.curseforge, versions)
    if not data:
        sys.exit(f"{args.repo}/{args.namespace}: no published jar found")

    with zipfile.ZipFile(io.BytesIO(data)) as z:
        name = f"assets/{args.namespace}/lang/ru_ru.json"
        if name not in z.namelist():
            sys.exit(f"{args.repo}/{args.namespace}: {origin} has no {name}")
        release = json.loads(z.read(name).decode("utf-8-sig"))

    dirs = find_lang_dirs(args.repo).get(args.namespace, [])
    en, ours = {}, {}
    for d in dirs:
        en.update(load(os.path.join(d, "en_us.json")) or {})
        ours.update(load(os.path.join(d, "ru_ru.json")) or {})
    existing_ru = [os.path.join(d, "ru_ru.json") for d in dirs if os.path.exists(os.path.join(d, "ru_ru.json")) and "generated" not in d]
    target = args.target or (existing_ru[0] if existing_ru else
                             os.path.join(args.repo, "src/main/resources/assets", args.namespace, "lang/ru_ru.json"))
    existing = load(target) or {}

    def fits(key, text):
        return placeholders(en[key]) == placeholders(text)

    merged = dict(existing)
    taken = skipped = 0
    for key in en:
        mine = ours.get(key)
        theirs = release.get(key)
        candidates = [theirs, mine] if args.prefer_release else [mine, theirs]
        for text in candidates:
            if text is None or not fits(key, text):
                continue
            if text == en[key] and re.search(r"[A-Za-z]{3}", text) and not re.search(r"[А-Яа-яЁё]", text):
                continue
            if merged.get(key) != text:
                merged[key] = text
                taken += text is theirs
            break
        else:
            if theirs is not None:
                skipped += 1

    left = [k for k in en if k not in merged]
    print(f"{args.repo}/{args.namespace}: {origin}; release keys {len(release)}, taken {taken}, "
          f"format-rejected {skipped}, still missing {len(left)} -> {os.path.relpath(target, args.repo)}")
    if not args.dry_run:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            json.dump(merged, f, ensure_ascii=False, indent=2)
            f.write("\n")


if __name__ == "__main__":
    main()
