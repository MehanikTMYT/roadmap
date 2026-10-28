# Очередь оставшихся задач

Каждая задача должна иметь: описание, сервер, репозиторий, ветку, следующий конкретный шаг,
тесты подтверждения, критерии готовности, зависимости.

## ID-схема
- **Nn** — NL-агент, **Pn** — PL-агент, **Fn** — FI-агент, **PCn** — PC OpenCode.

## Выполняется PC-агентом (эта сессия)

| ID | Описание | Шаг | Готовность когда |
|---|---|---|---|
| PC1 | Silent Gear фикс рецепта upgrade/coating + SGQA | коммиты `5cd2bdd4` + `2f47afd7` (fleet/26.1.x); SGQA runServer **13/13 PASS + COMPLETE** (probe5) | DONE — следующий шаг за NL/портированием клиентского QA |
| PC2 | Beheading 0.2.0 мод | compileJava PASS; JUnit 7/7 PASS; коммиты `d98b6c7`, `df6e039`, `9885220` | DONE; run6 — GLM и конфиг чисты |
| PC3 | agent-handoff в roadmap repo | файлы публикуются в `docs/agent-handoff/` | коммит + push в roadmap |
| PC4 | Beheading GLM JSON fix + config timing fix | `060fef2` + `c218ce7` (main); run6 подтверждает | DONE |
| PC5 | SG Pack Materials 1.0.0 (data-only, 59 материалов для портированных модов) | `32e4e83` + `3bec2da` (main); run6: Materials loaded 131→190 | DONE; осталось: клиентская проверка SG GUI |
| PC6 | Ender IO upstream-клон + сверка материалов по веткам | upstream-refs/enderio (26.1 = база будущего порта); SG-материалы в PC5 | DONE; порт EO — отдельная задача |

## NL-агент

| ID | Описание | Репозиторий | Ветка | Конкретный следующий шаг | Критерий |
|---|---|---|---|---|---|
| N1 | ~~SGQA runServer подтверждение~~ | silent-stack/Silent-Gear | fleet/26.1.x | **DONE PC-агентом**: 13/13 PASS + SGQA COMPLETE (probe5), коммиты 5cd2bdd4 + 2f47afd7 | — |
| N2 | Beheading мод сборка + server run | beheading | main | **DONE PC-агентом**: build PASS, run6 — GLM загружен, конфиг чист, сервер поднялся | DONE |
| N3 | Mekanism Extras сверка незакоммиченных изменений | mekanism-stack/Mekanism-Extras | port/26.1-nl | `git status`, `git diff` → сверить с SOURCE_PROVENANCE_NL.md, оформить отчёт в AUDIT | отчёт о каждом незакоммиченном изменении: чьё, что делает, нужен ли build |
| N4 | Universal Resources тестовые сценарии | colonial-addons/MineColonies-Universal-Resources | port/26.1.2 | наполнить ресурс gameplay-сценариями (преобразования/строительство) | VALIDATION.md обновлён |
| N5 | Volcanic Mason: завершение сохранений (сохранение мира + клиент) | colonial-addons/VolcanicMason (см. worktree volcanicmason-26.1.2.81) | — | запускать только после завершения N1/N2 (одна gradle-задача за раз на NL) | колония сохраняется после reload |
| N6 | SG Pack Materials: инвентаризация тегов новых портированных модов | sg-pack-materials | main | при появлении новых портов добавить материалы по README (раздел «Как добавить материал») | счётчик Materials loaded растёт без ошибок декодинга |
| N7 | Ender IO: переписать Mek-модуль кондуитов (chemical+heat) | upstream-refs/enderio (port/26.1-nl) | port/26.1-nl | шаблон — AE2-модуль; кондуиты = ConduitType.builder + ConnectionConfigType + NodeDataType + ticker; chemicals через Mek 10.8 `Capabilities.CHEMICAL` (ResourceHandler<ChemicalResource>), heat через `Capabilities.HEAT`; фильтры/меню/экраны — вторым шагом; локальный jar homebaked Mek как compileOnly/localRuntime (паттерн silentgear_jar) | chemical-кондуиты тикают на дед. сервере с нашим Mek; gametest/smoke PASS; отдельные коммиты |
| N8 | Локализация: ручной backlog ru_ru (~4.6k строк) | деревья портов (см. lang-audit-full-20261028.txt) | — | порядок: Mekanism core 1289 → tools 477 → MI 353 → TFC firmavanilla 410 + mctfc 97 → Silent Gear 582 + SilentLib 5 → additions 145/generators 149 → mctradepost 52/MEGA 56/AE2WTLib 20/ae2colonies 24 → gacha-группа → мелкие (greenhouse 22, UEI 46, FastWorkbench 7, ParticleCore 29, colonylink 38 и т.д.); применять через lang_apply.py (валидация плейсхолдеров); на Mek-Extras/MoreMachine не трогать чужие незакоммиченные правки (только lang-файлы точечно, либо ждать) | каждый namespace: audit 100% (нет missing, нет сломанных форматов), отдельные коммиты |
| N9 | MineColonies/Structurize: валидация cherry-pick сборкой + push | MineColonies (port/26.1), Structurize (version/26.1.2---port) | — | compileJava уже запущен; затем jar + серверный смоук (одна тяжёлая задача за раз) | BUILD PASS обоих; коммиты остаются локально до push по команде владельца |
| N10 | Форк/push Ender IO | upstream-refs/enderio port/26.1-nl | — | gh repo fork Team-EnderIO/EnderIO → push port/26.1-nl (после N7 или по готовности базового слоя) | ветка на GitHub MehanikTMYT/EnderIO, mods.yaml fork: заполнен |
| N11 | Локализация: push lang-коммитов | 25+ репозиториев (см. STATE.md §13) | — | коммиты сделаны локально; пушить в origin по готовности владельца (или по одному репо за раз) | все ветки запушены |
| N12 | Локализация: ALI (1485 ключей) | emi-addons/AdvancedLootInfo | — | разобрать datagen-генерацию lang (код из данных), добавить ru-источник | audit ali/awi/alicompat/aci = 100% |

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
