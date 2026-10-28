# Задание агенту NL

Работа ведётся в `/root/home/forks` (Graphify workspace доступен: `/root/home/forks/.graphify-workspace`,
CLI `/root/.local/bin/graphify`).

## Состояние на 2026-10-28 (PC OpenCode сессия 1)

1. **Silent Gear — сделано (PC-агент, подтверждено runtime):**
   - дефект применения к локальной копии — `5cd2bdd4` на `fleet/26.1.x`;
   - no-op апгрейды (дубликат части, невалидный input) проходили `matches()` и молча съедали
     ингредиенты — исправлено `2f47afd7` (`matches()` требует применимости через `canApplyTo`,
     `assemble()` возвращает EMPTY при no-op, re-coat легален);
   - **SGQA runServer: 13/13 PASS + SGQA COMPLETE** — probe5 (`silentgear-runserver-probe5.log`).
   Как запускать probe (qa-мод подключается jar-ом, НЕ modSource — см. BLOCKERS.md):
   ```
   cd /root/home/forks/silent-stack/Silent-Gear
   cp build/libs/*-qa.jar runs/server/mods/
   timeout 900 ./gradlew runServer --console=plain \
     > /root/home/agent-work/ports-audit-20261027/silentgear-runserver-probe.nl.log 2>&1
   grep -E "SGQA (PASS|COMPLETE|FAIL)" /root/home/agent-work/ports-audit-20261027/silentgear-runserver-probe.nl.log
   ```
   Все 13 `SGQA PASS` + `SGQA COMPLETE` = контракт smithing-рецептов подтверждён. `SGQA FAIL`
   печатает расшифровку прямо в лог.

2. **Beheading — сделано (PC-агент):** коммит `d98b6c7` на `main` в `/root/home/forks/beheading`.
   compileJava + JUnit (7/7) PASS на NeoForge 26.1.2.122 / Java 25. Мод: data-driven зачарование
   + один global loot modifier + карта heads/*.json + серверный конфиг + optional Silent Gear
   интеграция (трейт, guard через `ModList`). API-факты 26.1.2, использованные в коде:
   `apply(T, ResourceManager, ProfilerFiller)`, `ModList.get()`, `NeoForge.EVENT_BUS` (import
   `net.neoforged.neoforge.common.NeoForge`), `ModConfigEvent.Loading/Reloading`,
   `ModContainer.registerConfig(...)` в конструкторе мода.

## Задачи NL (см. также TASKS.md)

- **N1:** если SGQA probe от PC не завершён — выполнить команду выше и занести результат в QA.md.
- **N2 (Beheading):** `cd /root/home/forks/beheading && ./gradlew build`; затем runServer smoke
  (мод в modSource, `silentgear_jar`/`silentlib_jar` уже прописаны в gradle.properties).
  Проверки: мод загружается, конфиг читается, один дроп от одного убийства, при луте с уже
  выпавшим head — второй бросок не выполняется. Ошибки сборки фиксировать в
  `/root/home/agent-work/ports-audit-20261027/` и в QA.md.
- **N3 (Mekanism Extras):** сверка незакоммиченной работы другого агента (только git-чтение,
  без перезаписи): `git status`, `git diff`, сверить с SOURCE_PROVENANCE_NL.md, отчёт в AUDIT.
  Сборку Extra запускать только в одиночку, когда N1/N2 завершены.
- **N4/N5:** см. TASKS.md (после освобождения ресурсов NL).

Не запускать runServer и сборки разных репозиториев одновременно на NL (RAM 5.8 Ги) —
соблюдать очередь. gradle.properties dirty во многих репо (обновления NeoForge .122 от другого
агента) — не коммитить и не откатывать.
