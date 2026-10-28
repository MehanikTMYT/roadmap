# Очередь оставшихся задач

Каждая задача должна иметь: описание, сервер, репозиторий, ветку, следующий конкретный шаг,
тесты подтверждения, критерии готовности, зависимости.

## ID-схема
- **Nn** — NL-агент, **Pn** — PL-агент, **Fn** — FI-агент, **PCn** — PC OpenCode.

## Выполняется PC-агентом (эта сессия)

| ID | Описание | Шаг | Готовность когда |
|---|---|---|---|
| PC1 | Silent Gear фикс рецепта upgrade/coating + SGQA | коммиты `5cd2bdd4` + `2f47afd7` (fleet/26.1.x); SGQA runServer **13/13 PASS + COMPLETE** (probe5) | DONE — следующий шаг за NL/портированием клиентского QA |
| PC2 | Beheading 0.2.0 мод | compileJava PASS; JUnit 7/7 PASS; коммит `d98b6c7` (`main`). Осталось: `./gradlew build` + runServer smoke | jar собран; в server-логе "beheading" загружен, один дроп = одна точка |
| PC3 | agent-handoff в roadmap repo | файлы публикуются в `docs/agent-handoff/` | коммит + push в roadmap |

## NL-агент

| ID | Описание | Репозиторий | Ветка | Конкретный следующий шаг | Критерий |
|---|---|---|---|---|---|
| N1 | ~~SGQA runServer подтверждение~~ | silent-stack/Silent-Gear | fleet/26.1.x | **DONE PC-агентом**: 13/13 PASS + SGQA COMPLETE (probe5), коммиты 5cd2bdd4 + 2f47afd7 | — |
| N2 | Beheading мод сборка + server run | beheading | main | `./gradlew build`; затем runServer с модом (sgqa-способ: копировать jar в mods/) | jar собран; сервер стартует; один дроп = одна точка |
| N3 | Mekanism Extras сверка незакоммиченных изменений | mekanism-stack/Mekanism-Extras | port/26.1-nl | `git status`, `git diff` → сверить с SOURCE_PROVENANCE_NL.md, оформить отчёт в AUDIT | отчёт о каждом незакоммиченном изменении: чьё, что делает, нужен ли build |
| N4 | Universal Resources тестовые сценарии | colonial-addons/MineColonies-Universal-Resources | port/26.1.2 | наполнить ресурс gameplay-сценариями (преобразования/строительство) | VALIDATION.md обновлён |
| N5 | Volcanic Mason: завершение сохранений (сохранение мира + клиент) | colonial-addons/VolcanicMason (см. worktree volcanicmason-26.1.2.81) | — | запускать только после завершения N1/N2 (одна gradle-задача за раз на NL) | колония сохраняется после reload |

## PL-агент

| ID | Описание | Шаг | Критерий |
|---|---|---|---|
| P1 | Инвентаризация head-drop-систем в модпаке (без запусков) | по jar-файлам в mods/: таблица модов, дающих head/черепа-дропы | отчёт: конфликтные head-системы для beheading |

## FI-агент

| ID | Описание | Шаг | Критерий |
|---|---|---|---|
| F1 | GuideME 26.1.15-beta diff API | взять артефакт официального maven, сравнить с портом | отчёт об изменениях публичного API |
| F2 | Ponder bridge прототип | по docs/modpack-guide-integration.md | работающий переход книга→Ponder scène (клиентский QA на Windows ПК) |
| F3 | EMI bridge (быстрые рецепты) | документ моста GuideME↔EMI в modpack-guide docs | готовые integration docs |

## Рекомендуемый порядок на NL (одна тяжёлая gradle-задача за раз, RAM 5.8 Ги)

1. N1 (SGQA probe) — быстрое доказательство исправления Silent Gear.
2. N2 (Beheading build + server smoke).
3. N3 (Mekanism Extras сверка — только чтение git, без сборки).
4. N4/N5 — когда ресурсы свободны.
