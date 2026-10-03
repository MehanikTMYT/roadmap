#!/usr/bin/env python3
"""Russian localization coverage of mod source trees.

For every assets/<namespace>/lang/en_us.json under the given roots (sources and datagen output, not build/run dirs)
compares it with ru_ru.json next to it: missing keys, keys left identical to English, and format-code mismatches
(%s, %1$s, %d, §x) that would break or crash a translated string.

Usage: python3 scripts/lang_audit.py ROOT [ROOT ...] [--missing-dir DIR]
  --missing-dir  write <repo>__<namespace>.missing.json (key -> English text) for every gap, ready to translate
"""
import argparse
import json
import os
import re
import sys

SKIP_DIRS = {"build", "run", "runs", ".gradle", ".git", "node_modules", "out", "bin"}
FORMAT = re.compile(r"%(?:\d+\$)?[sdf]", re.I)


def placeholders(text):
    """Argument placeholders only (%s, %d, %1$s...). Positional and plain forms are equivalent for one argument;
    § colour codes and %% are cosmetic and may legitimately differ between languages."""
    found = FORMAT.findall(text)
    return sorted(re.sub(r"\d+\$", "", p).lower() for p in found)


def load(path):
    try:
        with open(path, encoding="utf-8-sig") as f:
            data = json.load(f)
        return {k: v for k, v in data.items() if isinstance(v, str)}
    except FileNotFoundError:
        return None
    except Exception as e:
        print(f"! {path}: {e}", file=sys.stderr)
        return {}


def find_lang_dirs(root):
    """namespace -> every lang dir of it in the repo (datagen output and hand-written files often live apart)."""
    found = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not (d == "test" and "src" in dirpath)]
        if os.path.basename(dirpath) == "lang" and ("en_us.json" in filenames or "ru_ru.json" in filenames):
            found.setdefault(os.path.basename(os.path.dirname(dirpath)), []).append(dirpath)
    return found


def latin_only(text):
    return bool(re.search(r"[A-Za-z]{3}", text)) and not re.search(r"[А-Яа-яЁё]", text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("roots", nargs="+")
    ap.add_argument("--missing-dir")
    args = ap.parse_args()

    rows = []
    for root in args.roots:
        repo = os.path.basename(os.path.normpath(root))
        for namespace, dirs in sorted(find_lang_dirs(root).items()):
            en, ru = {}, {}
            for d in dirs:
                en.update(load(os.path.join(d, "en_us.json")) or {})
                ru.update(load(os.path.join(d, "ru_ru.json")) or {})
            if not en:
                continue
            lang_dir = dirs[0]
            missing = {k: v for k, v in en.items() if k not in ru}
            untranslated = [k for k, v in en.items() if k in ru and ru[k] == v and latin_only(v)]
            broken = [k for k in en if k in ru and placeholders(en[k]) != placeholders(ru[k])]
            rows.append((repo, namespace, ", ".join(os.path.relpath(d, root) for d in dirs), len(en), len(missing), len(untranslated), len(broken)))
            if args.missing_dir and (missing or untranslated):
                os.makedirs(args.missing_dir, exist_ok=True)
                gap = dict(missing)
                gap.update({k: en[k] for k in untranslated})
                with open(os.path.join(args.missing_dir, f"{repo}__{namespace}.missing.json"), "w", encoding="utf-8") as f:
                    json.dump(gap, f, ensure_ascii=False, indent=2)

    print("| Репозиторий | Namespace | Файл | Ключей en | Нет в ru | = английскому | Сломан формат | Покрытие |")
    print("|---|---|---|---|---|---|---|---|")
    for repo, ns, path, total, missing, same, broken in rows:
        cover = 100 * (total - missing - same) / total if total else 100
        print(f"| {repo} | {ns} | `{path}` | {total} | {missing} | {same} | {broken} | {cover:.0f}% |")


if __name__ == "__main__":
    main()
