# Состояние модов (MOD_STATUS) — 2026-10-28

Полный план: roadmap `data/mods.yaml` (278 модов) → человека-читаемый разрез: roadmap `STATUS.md`. Здесь — проверенное состояние значимых модов и точки внимания. Все SHA/логи — в EVIDENCE_INDEX.md.

## Сводка по категориям (кол-во)

| Категория | Кол-во | Комментарий |
|---|---|---|
| Готовые к использованию (DONE+USE_OURS+USE_READY) | 70 | релизы 26.1.2 на modrinth/cf либо наши сборки |
| QA (серверные пробы пройдены, клиентский QA нет) | 76 | большинство «наши порты» |
| PORT (в работе) | 32 | Ender IO REBASE→PORT-база готова |
| MERGE (слить механики/донорство) | 27 | Compendium-модули |
| REF (справочные) | 14, OPTIONAL 13, WAIT 18, SKIP 9, BLOCKED_LICENSE 14 | см. STATUS.md |

## Значимые моды — фактическое состояние

| Мод | Roadmap-статус | Компиляция | Server | Клиент | Ключевой комментарий |
|---|---|---|---|---|---|
| Ender IO | REBASE (вверх: «возможно хватит USE») | PASS ×2 (baseline, .122) | PASS (smoke+gametests 114/0+rcon) | NOT_RUN | Official 9.0.6-alpha без ME-кондуитов → REBASE обоснован; Мех-кондуиты N7; форк N10 |
| Silent Gear | PORT | PASS (compileJava+qa) | SGQA 13/13 (probe5) | NOT_RUN (GUI) | build.gradle/src-qa dirty — включить или закоммитить (см. BLOCKERS) |
| Silent Lib | PORT | PASS | runtime в SGQA-моде | NOT_RUN | ru ru 100 % (7f7a27c) |
| Beheading | (новый, наш) | PASS | run6 smoke PASS | NOT_RUN (в игре) | SG-адаптер не опубликован; реальные дропы не проверены |
| SG Pack Materials | (новый, наш) | PASS (data-only) | run6: MOD loaded; tag-ERROR изол. runtime | NOT_RUN (SG GUI) | проверить на полном модпаке |
| MineColonies | PORT | **full build PASS 3м05с** (opcScript-обход) | ранее PASS (1.1.1397) | частично (визуальная колония ✓ ранее) | ahead 13 → опубликовано (ebd515a132) |
| Structurize | PORT | **full build PASS 4м42с** (wrapper 9.4.0 + opcScript) | ранее PASS | NOT_RUN | ahead 5 → опубликовано (1312edb81) |
| EMI Compendium | QA | PASS + SHA 361c07ce | packaged server PASS (Done, exit 0) | NOT_RUN | 0.2.0 = наш `forks/EMI-Compendium` 4627b1f |
| Universal Resources | QA | PASS | PASS (universal-build*.log) | NOT_RUN | сценарии N4 |
| Volcanic Mason | QA | PASS + qaJar | PASS (colony packet before/after) | NOT_RUN | сохранения колонии — N5 |
| warehouseWorkshop | QA | PASS | PASS (smoke) | NOT_RUN | 4 JUnit PASS |
| greenhousegardener | QA | PASS (fix 496d82d) | PASS (dedicated) | NOT_RUN | 32 tests PASS |
| ExpandedAE | QA | PASS (± WTLib) | PASS (регрессия как объект) | NOT_RUN | f088488 — guard WTLib |
| Applied Mekanistics | (наш порт) | PASS | 1051 assertions + runtime | NOT_RUN | jar в exports, ahead 1 |
| Mekanism-Extras | IN PROGRESS | PASS ранее | NOT_RUN (provenance-сверка сделана) | NOT_RUN | 18 dirty-файлов = работа другого NL-агента: основа `7e07b3d` (Version-Locked), provenance `SOURCE_PROVENANCE_NL.md` (в корне репо): Gradle 9.6.1/MDG 2.0.146/NF .122, Mek 10.8 homebaked mavenLocal, SEMI 1.1.24; 17 M-файлов (463+/559−) — чистка Windows-paths и локальные конфиги; изменения Mek/AE2/MoreMachine — НЕ внесены (по provenance). Push/merge — задача владельца. |
| Mekanism-MoreMachine | IN PROGRESS | PASS (rebase/26.1-nl) | PASS ранее? — EMI off | NOT_RUN | ahead 1 |
| Mekanism (стек) | USE_OURS | PASS | PASS (10.8.0 homebaked) | частично | lang 100 % (4 ns); ветка fleet/backport-26.3 dirty 65 файлов (интегр.) |
| Modern Industrialization | USE_OURS | PASS | PASS (mi-stack port) | визуальный QA ✓ 10-10 | lang 100 %; KubeJS 8 восстановлен |
| YAI | PORT | NOT RUN (Kotlin→Java незаверш.) | — | — | port/26.1-pl 9aaa462; dirty 7 |
| KubeJS Delight | QA | PASS | PASS (QA ✓ roadmap) | NOT_RUN | 26.1.2-8.0.7, FD 1.3.3-fix7 |
| AE2 (наш) | USE_OURS | PASS (26.1.12-SNAPSHOT) | PASS (пары сборки) | частично | бэкпорт 26.1 ветки; AE2-WTLib compat |
| EMI / SEMI | USE_OURS | PASS (1.1.24) | PASS | ✓ (главный рецептирий) | политика: JEI/REI удалены во всех портах |
| Ponder / Create / Flywheel / Registrate | USE_OURS/QA | PASS (create-deps-26.1.2) | PASS (create_srv PLAN node) | — | ru частично заполнены 10-28 |
| ModPack Guide (наш) | PLAN | build.py PASS (статический) | N/A (книга GuideME, клиентская функция) | NOT_RUN (клиент) | 5 тем ru/en; Java-адаптеры не реализованы |

## Аудиторские находки (моды без QA / расхождения)

- Моды без клиентского QA: см. QA_MATRIX «NOT_RUN» колонку (крупная волна).
- Моды без серверного QA (wait/optional/REF — статусы из roadmap STATUS).
- Отсутствие форков/push: Beheading, sg-pack-materials, EO (port), MineColonies, Structurize, SG, MI, ~25 lang-репо.
- «Fork not found on GitHub» предупреждения из STATUS: EMI Compendium/Advanced Loot Info/Universal Enchantment Info/Just Enough Breeding/Smithing Template Viewer/Collapsible Groups/Just Enough Filters/AE2Colonies/KubeJS Delight/Polymorph/Building Gadgets 2/AE Compendium/AE2WTLib/MineColonies Tweaks/Silent Gear/Beheading — планы форков (для USE_READY-набора достаточно релизов; для QA-портов нужны наши GitHub-форки).
- SGPM: TagLoader-ERROR (изолированный run6) — см. QA_MATRIX; на полном модпаке перепроверить.
- silentgear datapack: `silentgear:sapling/netherwood` парс-FALL из-за отсутствия bonsaitrees2 serializer — рассмотрен в TECHNOLOGY_INTEGRATION.
