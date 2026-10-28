# PC — handoff записи (обновлено 2026-10-28 ~22:35)

## Среда PC (Windows 11)

- JDK: `C:\Program Files\Eclipse Adoptium\jdk-25.0.4.101-hotspot` (JDK 25.0.4.1).JAVA_HOME остался на JDK 21 — глобально НЕ менять; JDK25 указывать точечно (Prism/Launcher).
- Квированный набр QA (PC7): `C:\Users\Pitte\AppData\Local\Temp\opencode\mcqa-2612\mods\` — 20 jar + SHA256SUMS (источник nl/exports/NL build/lib: NeoForge см. list); инструкция `PC7_INSTRUCTIONS.md` в той же папке.
- Роль PC: Windows GUI/клиентский QA (JDK25), координация, автоматизация ssh-процедур.

## Выполнено 2026-10-28 (PC OpenCode session 2 — вторая волна)

1. **N13/публикация — ВЫПОЛНЕНА (33 push'а):**
   - 26 репо запушено в origin (см. `docs/global-audit/EVIDENCE_INDEX.md` → «Push-партии 2026-10-28»);
   - 6 новых форков созданы штатно и ветки опубликованы: SilentLib, FastWorkbench, Mekanism-MoreMachine, Applied-Mekanistics, UniversalEnchantmentInfo, The-Hordes;
   - `beheading`: репо `MehanikTMYT/beheading` создано (main + `feature/sg-upgrade-adapter`);
   - `EnderIO`: форк `MehanikTMYT/EnderIO` создан (N10/N17), `port/26.1-nl` (`b2ff370b`) опубликована (ls-remote-подтверждение);
   - force-push не использовался; pre-push секрет-скан (regex `api_key|token|BEGIN (RSA|OPENSSH|EC) PRIVATE`) — хиты 0 во всех партиях;
   - flywheel-26 (upstream IThundxr/Flywheel, Create-стек) — **НЕ пушится** по правилу EXTERNAL/DO_NOT_TOUCH.
2. **PL-адаптер — спасён в Git** (см. `docs/global-audit/DUPLICATES_AND_CONFLICTS.md` D1): ветка `feature/sg-upgrade-adapter` (`0219788` + `a32d948`), `compileJava` PASS, `qaJar` PASS (пустой qa-jar — 261 B). Оригинал PL: `nl:/root/home/agent-work/sg-adapter-20261028.tar.gz` (sha256 `95f35067…`). Демо-Push выполнен после compile PASS.
3. **N15 — PASS:** Structurize full build 4м42с (wrapper 9.4.0), MineColonies full build 3м05с (wrapper 9.2.1); обе с `-PopcScript=/root/home/forks/OperaPublicaCreator/gradle/mod.gradle`; без обхода — кодовой groovy-cache FAILURE (`getDisablePropertyName`).
4. **N18 — сверка Mekanism-Extras выполнена (read-only):** 17 M-файлов + untracked `SOURCE_PROVENANCE_NL.md` в корне репо. Provenance: база `7e07b3d` (victor0hxz/MekanismExtras-Version-Locked), upstream lostmyself8 (MIT); Gradle 9.6.1 / ModDevGradle 2.0.146 / NF 26.1.2.122; Mekanism `26.1.2-10.8.0.homebaked` mavenLocal; SEMI `1.1.24-semi151a6c88`; JEI — compileOnly; Evolved Mekanism — compileOnly (не в runtime). Заглушки API не добавлены, «Windows H:/» пути удалены. В `Mekanism`/`AE2`/`MoreMachine` изменений НЕ внесено. Push/merge — за владельцем.
5. **Graph A** — `data/graphs/mods-graph.json`: 278 узлов / 316 рёбер (см. `docs/global-audit/DEPENDENCY_GRAPH.md`).
6. **N14 refresh** — `scripts/refresh.py` выполняется в фоне (PID 176990, лог `/tmp/refresh-20261028.log`); CurseForge пропущен (CF_API_KEY не задан); GenMod-номенклатуры Modrinth стабильны; после завершения — commit `data/availability.json` + `STATUS.md` (автогенерация, ручных правок нет).

## НЕ выполнено (незакрытые задачи)

- **N16** — EO Mek-кондуиты (~1.9k строк, переписать против ResourceHandler/HEAT): не начата, план готов (шаблон AE2-модуля).
- **P3** — серверный probe 4 уровней адаптера (SG parts + Looting/автоматизация/config reload) — требует runServer (PL/NL очередь).
- **PC7 GUI-волна** — требует ручного запуска через PrismLauncher (JDK25 инструментов GUI-автоматизации нет у PC-агента).
- **F4/F5/F6** (FI modpack-guide) — не начаты в этой волне.
- **N19** — «.122-dirty»-сверка per-repo: частично перенесена в N18-логику (для Mek-Extras); для остальных репо — требует координации с «other agent».

## Кто владелец задач дальше

- **NL** — следить за refresh (лог же), потом коммить `data/availability.json` + `STATUS.md`; N16 после освобождения);
- **PL** — P3 серверный probe (runServer, 4 уровня, без rsync-refresh поверх dirty); P5 jar-surgery легализация.
- **FI** — F4 diff GuideME 26.1.15-beta → F5 Ponder bridge → F6 EMI bridge.
- **PC** — PC7 GUI-волна (manual) поверх QA-Set A после N14 commit и новой сборки SG/EO.

Активные working trees NR (лочн): `gradle.properties (.122)` — НЕ откатывать, НЕ коммитить (работа «other agent», правило BLOCKERS §2).
