# Задание агенту NL

Работа ведётся в `/root/home/forks` (Graphify workspace доступен: `/root/home/forks/.graphify-workspace`,
CLI `/root/.local/bin/graphify`).

## ThermaDucts исправления — состояние 2026-10-30 (QA-сессия, ЗАКРЫТО по §10.3)

- Ветка исходников: `/root/home/agent-work/thermaducts-qa-20261029/src-thermaducts`,
  `qa-fixes-2026-10-29` (upstream `8043845` + `1960e60` → `e0aa7cd` → `3f1921b` → `8ffb075`).
  Финальный jar: `thermaducts-1.0.2-qa-fixes-final.jar`, SHA-256
  `138bc99287556a24be7dbb6f87618e2ac080f16aa92d8743eacb106d98f5e1e5` (в
  `agent-work/thermaducts-qa-20261029/`, там же `qa-fixes-final-sha256.txt`).
- Все пункты §10.3 закрыты 2026-10-30: Super-Laminar halving найден и чинен
  (`FluidGridTank` — один персистентный `SnapshotJournal` вместо per-op; NeoForge FIFO
  close-order — мотивация описана в комментарии класса), fair-share на приёмниках ровно 50/50
  без потерь; item-flight persistence — два mid-flight рестарта вернули ровно 256 стиков;
  буфер Energy-сетей — `EnergyShare=125000` на диске, после reload донор не доливает (буфер полный).
  Стресс на fix jar (~2100 Super-Cryo + fluid/item): TPS 20,01, JFR в тике 9,9 %, RSS ~1,7 ГБ,
  исключений от мода нет. Unit-тесты 176/176.
- Полное описание: `docs/thermaducts-qa.md` §10. Остаток — только клиентская QA и решение
  владельца о включении ветки (fix-артефакт в пачку не ставится; ThermaDucts остаётся `QA`).
- ThermaDucts остаётся `QA`; roadmap-док обновлён (§10 + §12 сравнение с DynamiDucts). Контекст
  для Compact Industry: «трубы — транспорт, энергетика в машинах» и `INSERT_ONLY` на ввода — уже описаны в
  `compact-industry-design.md` §14/§19. DynamiDucts 1.2.0 скачан и сравнен (§12 QA-отчёта):
  большинство дефектов в dyna апстримные; решение «один из пары» — после клиентской QA.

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
