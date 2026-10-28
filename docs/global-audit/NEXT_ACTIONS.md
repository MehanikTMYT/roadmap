# Следующие действия (план) — 2026-10-28

## Обновление 2026-10-28 ~22:10 (PC-агент, вторая волна — фактические результаты)

- **N13/публикация — ВЫПОЛНЕНА.** 26 репо запушено в origin (см. EVIDENCE_INDEX «Push-партии 2026-10-28»); 7 репо с upstream-remote переведены в REQUIRES_FORK и их форки созданы штатно: SilentLib, FastWorkbench, Mekanism-MoreMachine, Applied-Mekanistics, UniversalEnchantmentInfo, The-Hordes (+ flywheel-26 — Create-стек, НЕ трогаем). `beheading`: репо создано (main `c218ce7` + ветка adapter).
- **N15 — ВЫПОЛНЕНО:** Structurize full `./gradlew build` **PASS (4м42с)** (wrapper 9.4.0 + `-PopcScript=<local>`); MineColonies full build **PASS (3м05с)** (wrapper 9.2.1 + тот же обход). Логи: `/tmp/stx-build2-20261028.log`, `/tmp/mc-build2-20261028.log`. Голые `build` без opcScript — FAIL (groovy-cache; зарегистрирован как известный блокер).
- **N10/N17 — ВЫПОЛНЕНО:** создан форк `MehanikTMYT/EnderIO`, ветка `port/26.1-nl` опубликована (`b2ff370b`, подтверждено `ls-remote`).
- **PL-адаптер — СПАСЁН В GIT:** `forks/beheading` ветка `feature/sg-upgrade-adapter` (коммиты `0219788` [25 файлов, +315/−17] и `a32d948` [build.gradle qa-sourceSet]); `compileJava` PASS (EXIT=0, только deprecation-note). Оригинал PL заархивирован: `nl:/root/home/agent-work/sg-adapter-20261028.tar.gz` (sha256 `95f35067…`); `SilentGearBonus.java`, тест и `neoforge.mods.toml` — идентичны main.
- **PC:** JDK 25 найден (`jdk-25.0.4.101-hotspot`); QA-набор A (20 jar + SHA256SUMS) доставлен в `mcqa-2612/mods`; PC7 GUI-проверки — NOT_RUN до ручного запуска.
- **N14 refresh:** `scripts/refresh.py` выполняется в фоне (PID 176990, лог `/tmp/refresh-20261028.log`; CurseForge пропущен — CF_API_KEY не задан).
- **Graph A:** `data/graphs/mods-graph.json` (278 узлов, 316 рёбер) создан из `mods.yaml`; коммит в roadmap — после завершения refresh.
- **N16 (EO-Mek-кондуиты)** — не начат по коду; остаётся крупнейшей открытой задачей.

Схема ID: Nn = NL, Pn = PL, Fn = FI, PCn = PC. Дубликаты существующих ID-задач из `docs/agent-handoff/TASKS.md` не используются повторно — существующие N1..N12/P1/F1..F3 сохраняют формулировки в source репозитории roadmap; здесь — новые/откорректированные.

## NL (ssh nl)

| ID | Приоритет | Репо/ветка | Стартовый коммит | Изменения | Зависимости | Критерий | Тесты | Артефакты | Риск | Сложность |
|---|---|---|---|---|---|---|---|---|---|---|
| N13 «push-lang» | P0 | ~25 репо (см. STATE §13) | HEAD каждой ветки | push в origin каждой ветки по одной, без force; pre-push diff-проверка секрета | решение владельца; NL агент свободен | все ветки запушены | git push + verify origin SHA | — | средний (незавершённые чужие ветки может содержать dirty) | низкая |
| N14 «refresh» | P0 | roadmap | d2a178d | python3 scripts/refresh.py; обновить availability.json; diff-ревью; commit+push | N13 частично | STATUS без «fork not found» для существующих форков | git diff + ls data | availability.json | низкий | низкая |
| N15 «MC/STX full-валидация» | P1 | MineColonies (port/26.1), Structurize | ebd515a132 / 1312edb81 | полный `./gradlew build` + server smoke (одна gradle-задача непрерывно) | не параллелить | BUILD PASS обоих; smoke STARTED+saved | build logs + smoke logs | exports jar | средний (RAM) | средняя |
| N16 «EO-Mek-conduits» (=N7) | P1 | upstream-refs/enderio (port/26.1-nl) | b2ff370b | переписать химич.+heat кондуит-модуль против Mek 10.8 (ResourceHandler/HEAT) | jar homebaked Mek compileOnly | gametest/smoke chem-кондуитов тикают | gameTestServer + smoke | eio-*.log | высокий (объём 1.9k строк) | высокая |
| N17 «EO fork/push» (=N10) | P2 | upstream-refs/enderio | по готовности N16 или base | gh repo fork Team-EnderIO/EnderIO → push port/26.1-nl → обновить mods.yaml fork | владелец | ветка на GitHub MehanikTMYT/EnderIO | git ls-remote | mods.yaml | низкий | низкая |
| N18 «Mek-Extras сверка» (N3) | P1 | mekanism-stack/Mekanism-Extras | 7e07b3d (dirty 18) | git status/diff → сравнить с SOURCE_PROVENANCE_NL.md; отчёт в AUDIT | ascii поля (без изменений файлов) | отчёт per-file: чьё/что/нужен ли build | git diff | AUDIT-extra.md | низкий | низкая |
| N19 «вычистка gradle.properties-dirty вопросов» | P1 | все домены | — | для каждого репо скомпоновать решение: коммит, отложить или revert — по правилам handoff | координация с «other agent» | документ per-repo в docs/global-audit/DUPLICATES_AND_CONFLICTS.md appendix | — | — | средней риск (churn) | средняя |

## PL (ssh pl → ssh nl)

| ID | Приоритет | «Репо» (локация) | Шаг | Зависимости | Критерий | Риск |
|---|---|---|---|---|---|---|
| P2 «SG adapter publish» | P0 | work: /tmp/opencode/beheading-sg-adapter → NL forks/beheading branch `feature/sg-upgrade-adapter` | перенести файлы (silentgear_parts ×4, SilentGearHeadBonus-split, SilentGearBonus, build.gradle diffs) в git-ветку; commit; НЕ merge в main автоматически | правило NL «одна тяжёлая задача» | ветка с коммитами; diff понятен; не затираются существующие правки main | rsync-инцидент — использовать scp/git, никогда rsync поверх dirty |
| P3 «SG adapter probe» | P1 | форки NL beheading (после P2) | runServer run7: 4 уровня parts, weapon traits, load/reload config | P2, очередь gradle | лог в ports-audit: SG bonus активен на уровнях 1-4; double-drop отсутствует (unify с run6) | средняя |
| P4 «head-drop inventory» (P1 оригинал) | P2 | разбор jars в NL pack dir | unzip-скан data/*/loot_tables на head-based дропы; таблица конфликтов с beheading | — | отчёт в handoff PL | низк. |
| P5 «jar-surgery оформление» | P1 | NL forks/pack-libs/compat | решение по silent-gear jar: либо non-shadowed build (fleet-задача) и регенерация, либо откат backup; оформить скриптом в git (не ручной jar-touch) | владелец | скрипт/заметка у NL builder; backup-файлы задокументированы | средн. |

## FI (ssh fi → ssh nl)

| ID | Приоритет | Репо | Шаг | Зависимости | Критерий | Сложность |
|---|---|---|---|---|---|---|
| F4 «Guideme diff 26.1.15-beta» (F1) | P1 | forks/modpack-guide + guide-integration-audit | получить официальный артефакт 26.1.15-beta (maven/modrinth), diff API-контракта; обновить docs | FI агент свободен | отчёт/API-дифф сохранён | низкая |
| F5 «Ponder bridge» (F2) | P1 | forks/modpack-guide | связка предмет→component-id, проверка через `PonderUI.of`; работа с существующими registered entries; строгий guard на dedicated server | Study: SceneRegistryAccess.doScenesExistForId | код + статический lint + серверная smoke-нить (без клиентских классов) | средняя |
| F6 «EMI bridge doc+proto» (F3) | P2 | forks/modpack-guide docs | рецепт→руководство и обратно на уровне документации + прототип-хук EMI (без правок ядра EMI) | EMI 1.1.24 | документ с шагами и API-ссылками | средняя |

## PC (Windows MEHTMYT)

| ID | Приоритет | Локация | Шаг | Зависимости | Критерий |
|---|---|---|---|---|---|
| PC7 «Клиент QA волна» | P0 | клиент Windows (jar из exports после N13) | QA-лист: (a) EMI Compendium 0.2.0 — GUI модулей; (b) Universal Resources — гейминг; (c) VolcanicMason — save/restore colony; (d) warehouseWorkshop — GUI складов; (e) greenhousegardener — GUI теплицы; (f) SG GUI + SGPM материалы в materials-станции; (g) Beheading in-game: 4 уровня, Looting, автоматизация, дубли-дропы отсутствуют, config reload; (h) EO: машины/кондуиты/капбанки/EU-UI (на базе port-сборки); (i) modpack-guide книга: открытие/ru/переходы | N13 push + клиентские jar | QA-отчёт per-mod со скринами/логами |
| PC8 «Windows Mek batch свера» | P2 | agent-work/windows-handoff | сверить том Windows PACK-QUEUE с roadmap (уже через аудиты) — отмечать касания | — | обновлённая таблица в roadmap или закрытием |
| PC9 «локальный проверка exports» | P2 | PC | прогона smoke на PC не будет (нет JDK25) — пропустить; только проверка SHA256SUMS | N13 | отчёт о соответствии артефактов |

## Порядок (соблюдая ресурс)

1. NL: N13 (push партиями) → N14 refresh → N18 (read-only) → очередь N15 builds.
2. PL: P2 (перенос в git-ветку — только файлы, без gradle-задач) → P5 решение по jar → P4 инвентаризация.
3. FI: F4 diff (не требует тяжёлых сборок); F5/F6 последовательно.
4. PC: PC7 волна поверх свежих JAR (после N13) — основной вклад в смену статусов.
5. NL: N16 EO-Mek-conduits — крупный объём работы (после N15 или параллельно, если RAM позволяет один gradle run).
