# Матрица QA — 2026-10-28

> Обновление ~22:10: N15 полные сборки PASS — Structurize build+test 4м42с (`/tmp/stx-build2-20261028.log`); MineColonies build+test 3м05с (`/tmp/mc-build2-20261028.log`); обе с `-PopcScript=<local>`; без него — FAIL (groovy-cache bug `getDisablePropertyName`). CI: при первом стрижке без обхода нет артефактов — чистые сборки требуют доп. слежения.

Статусы: PASS / FAIL / BLOCKED / NOT_RUN / N/A. PASS требует: команду/лог/дату/SHA. Результаты, полученные только по отчёту или на старте другого SHA — помечены (по коммиту X).

## Основные моды-порты

| Мод (SHA источника) | Компиляция | Unit | GameTest | Dedicated Server | GUI/клиент | Рендер | Рецепты | Межмод. совместимость |
|---|---|---|---|---|---|---|---|---|
| Ender IO `b2ff370b` | PASS (baseline 10м38с; neo122 5м17с) | N/A upstream | **PASS 114/0** (gameTestServer) | PASS (smoke-core STARTED+saved; persist setblock2/3) | NOT_RUN | NOT_RUN | PASS (3731 рецепта загружено) | PASS частично (AE2 26.1.6-alpha, RS 3.0.5 runtime); Mek-кондуиты BLOCKED (N7) |
| Silent Gear `2f47afd7→03da9e23` | PASS (compileJava+qaJar, EXIT=0) | PASS (SGQA 13/13 probe5 — интеграционные in-server assertions) | N/A | PASS (runServer probe5) | NOT_RUN (GUI core) | NOT_RUN | PASS (smithing контракт) | PASS (SGPM decoding; Beheading trait runtime) |
| Beheading `c218ce7` | PASS (compileJava 10 errors fixed) | PASS (JUnit 7/7) | N/A | PASS (run6: GLM parsed>0; «Invalid config» =0) | NOT_RUN | NOT_RUN | N/A (enchantment) | PARTIAL: SG/трейт декод PASS; бонус-ветка not verified |
| SG Pack Materials `3bec2da` | PASS (data-only) | N/A | N/A | PARTIAL (run6: мод загружен, 190 материалов; ⚠ TagLoader ERROR по wood-тегам RU/UG в изол. рантайме) | NOT_RUN (SG GUI видимость) | N/A | NOT_RUN (рецепты из материалов) | PARTIAL: optional_tag грузится (не-исходные моды ок), но tree-tags fail RU/UG |
| MineColonies `93f90d58ad+11` | PASS (compileJava после пиков) | N/A | N/A | PASS ранее 1.1.1397 (10-19) | PARTIAL (колония визуально ✓ 10-25) | — | — | EMI plugin ✓ (колониальные рецепты отображаются) |
| Structurize `1312edb81+6` | PASS (compileJava после пиков) | N/A | N/A | PASS ранее | NOT_RUN | — | — | — |
| EMI Compendium `4627b1f` (0.2.0) | PASS (clean build; audit-jar/tag) | N/A | N/A | PASS (packaged server, Done, exit 0) | NOT_RUN | NOT_RUN | PASS (модули типов) | PASS (EMI 1.1.24) |
| Universal Resources `35b34a8` | PASS | N/A | N/A | PASS (universal-build) | NOT_RUN | NOT_RUN | N/A | NOT_RUN |
| Volcanic Mason `1fb51af` | PASS (build+qaJar) | N/A | N/A | PASS (colony packet before/after) | NOT_RUN | NOT_RUN | N/A | PASS (MineColonies integration) |
| warehouseWorkshop `4e0490a` | PASS | PASS (4 JUnit) | N/A | PASS (smoke) | NOT_RUN | N/A | N/A | N/A |
| greenhousegardener `a574f42` | PASS (fix 496d82d) | PASS (32 tests) | N/A | PASS (dedicated) | NOT_RUN | NOT_RUN | N/A | N/A |
| ExpandedAE `f088488` | PASS (± WTLib оба) | N/A | N/A | PASS (регрессия object) | NOT_RUN | N/A | N/A | PASS guard optional WTLib |
| Applied Mekanistics `68e6dc6` | PASS | PASS (1051 functional assertions) | N/A | PASS (NL runtime) | NOT_RUN | NOT_RUN | N/A | PASS (Mek 10.8 transactions) |
| Mekanism-MoreMachine `48e51b90` | PASS (rebase) | N/A | N/A | PASS ранее | NOT_RUN | NOT_RUN | N/A | PARTIAL (EMI-интеграция отключена — повторно включать по плану) |
| Mekanism-Extras `7e07b3d` (dirty 18 файлов) | BLOCKED (проверка после отчёта другого агента — N3) | — | — | NOT_RUN (recheck заблокирован активным агентом) | — | — | — | — |
| YAI `9aaa462` (Kotlin→Java) | NOT_RUN (незаверш.) | — | — | — | — | — | — | — |
| KubeJS Delight `334d25e` | PASS | N/A | N/A | PASS (QA ✓ в roadmap) | NOT_RUN | NOT_RUN | PASS (KubeJS 8 скрипты) | PASS (KubeJS 8.0.7, FD) |
| Modern Industrialization `a8729d93a` | PASS | N/A | N/A | PASS (26.1.2) | PASS (визуальный QA 10-10, 8956 рецептов) | PASS (GUI в мире) | PASS | PASS (EMI плагины AE2/MI) |
| MineColonies аддоны (Tweaks / Compatibility / ColonyLink / AE2Colonies / ColonyPathing / Universal Resources / tfc) | PASS compile | — | — | PASS ранее или локально | NOT_RUN | — | — | — |

## Инфраструктура и вспомогательные

| Проверка | Статус | Доказательство |
|---|---|---|
| Roadmap handoff push | PASS | origin/main=d2a178d (19:43), дерево чистое |
| STATUS refresh | PASS частично (после последнего коммита не повторён) | STATUS.md «2026-10-28»; ⚠ availability.json остался от 10-26 |
| Локализация ru_ru аудит | PASS 21 089 en / 0 missing | final-audit2.txt (43 namespaces) |
| LDT opcScript | PASS WORKAROUND | mc-upstream-picks-build2 vs build3 |
| EMI Compendium SHA-фиксация | PASS | SHA256 361c07ce… (eq FI e1fcc2b) |
| Экспортные JAR | PASS | /root/home/exports/ports-audit-20261027/ + SHA256SUMS; Экспорт Меk — mekanism-port-queue/2026-10-27 |
| Graphify публикация | PASS | /var/www/graph (90 файлов) + PL зеркало |

## Проверки «NOT_RUN» (основной долг)

1. Клиентская (Windows): EMI Compendium 0.2.0, Universal Resources, Volcanic Mason, warehouseWorkshop, greenhousegardener, SG GUI+SGPM материалы, Beheading (в игре: 4 уровня, Looting, автоматизация, двойной дроп запрещён, config reload), Ender IO (машины/кондуиты/энергия/рецепты), система руководств (книга открывается, переходы).
2. Серверная: Beheading in-game поведение (/kill сценарии), EO Mek-кондуиты (после N7), EO fork: проверить ME-кондуит с AE2 26.1.12 (наш snapshot), MineColonies/Structurize полные builds после пиков (сейчас только compile), Save/Load vat и CapBank (BE-данные — только предварительные пробы).
3. Windows Mek-Port-Batch: Turrets / Factory Info / MoreModules / Neutron Activator / Extra Modules — сборок нет (NOT_RUN).
4. SGPM GameTest материал-пайплайн: crafting tools/armor из SGPM на серверной и клиентской стороне.

## PASS со сносками (важные оговорки)

- PASS Beheading run6 учитывает только загрузку и config; фактические head-drop-сценарии не включены.
- PASS SGPM зависит от полного мод-набора (run6 — изолированный runtime).
- MineColonies 1.1.1397 серверный PASS датирован ранее 10-19/10-27; после +11 пиков полный серверный прогон повторить (сейчас только compile).
