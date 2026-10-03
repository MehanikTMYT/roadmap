#!/usr/bin/env python3
"""Merge a hand-made translation (key -> Russian) into a fork's ru_ru.json, rejecting format-code mismatches.

Usage: python3 scripts/lang_apply.py REPO NAMESPACE TRANSLATIONS.json [--target PATH]
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lang_audit import find_lang_dirs, load, placeholders  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("namespace")
    ap.add_argument("translations")
    ap.add_argument("--target")
    args = ap.parse_args()

    dirs = find_lang_dirs(args.repo).get(args.namespace, [])
    en = {}
    for d in dirs:
        en.update(load(os.path.join(d, "en_us.json")) or {})
    existing_ru = [os.path.join(d, "ru_ru.json") for d in dirs if os.path.exists(os.path.join(d, "ru_ru.json")) and "generated" not in d]
    target = args.target or (existing_ru[0] if existing_ru else
                             os.path.join(args.repo, "src/main/resources/assets", args.namespace, "lang/ru_ru.json"))
    merged = load(target) or {}
    new = json.load(open(args.translations, encoding="utf-8"))
    rejected = []
    for key, text in new.items():
        if key not in en:
            rejected.append((key, "нет в en_us"))
        elif placeholders(en[key]) != placeholders(text):
            rejected.append((key, f"формат: en {placeholders(en[key])} ru {placeholders(text)}"))
        else:
            merged[key] = text
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as f:
        json.dump(merged, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"{args.repo}/{args.namespace}: +{len(new) - len(rejected)} -> {os.path.relpath(target, args.repo)}; rejected {len(rejected)}")
    for key, why in rejected:
        print(f"  ! {key}: {why}")


if __name__ == "__main__":
    main()
