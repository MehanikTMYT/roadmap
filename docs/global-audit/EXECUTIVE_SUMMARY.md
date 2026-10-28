# Краткая сводка глобального аудита — 2026-10-28 (20:40 UTC+3)

## Основные числа (roadmap, проверено по `data/mods.yaml`, 278 записей)

| Статус | Кол-во |
|---|---|
| DONE | 1 |
| USE_READY | 67 |
| USE_OURS | 2 |
| QA | 76 |
| REBASE | 5 |
| PORT | 32 |
| MERGE | 27 |
| REF | 14 |
| WAIT | 18 |
| OPTIONAL | 13 |
| SKIP | 9 |
| BLOCKED_LICENSE | 14 |

- «Готово к использованию из релиза» = USE_READY (67) + USE_OURS (2) + DONE (1) = **70 имплементировано релизами/своими сборками**.
- В активной доработке: QA 76 + PORT 32 + REBASE 5 + MERGE 27 = 140; «не идут» (WAIT/OPTIONAL/SKIP/BLOCKED_LICENSE/REF) — 68.
- Источник: `scripts/refresh.py` → `STATUS.md` (данные подтвердлены прямым grep `data/mods.yaml`).

## Ключевые результаты последних ~24 hours (из git/сессий)

1. **Ender IO — порт фактически запущен и базово валидирован** (NL, ветка `port/26.1-nl`):
   - база `e0a4647f` (upstream 26.1) + `b2ff370b` (NeoForge → наш 26.1.2.122), правок кода не потребовалось;
   - build PASS ×2 (baseline 10m38s, .122 — 5m17s), **gameTestServer 114/0**, dedicated smoke PASS (STARTED+saved), rcon-пробы машин и персистентность BE-данных PASS;
   - факт: официальный Modrinth v9.0.6-alpha (26.1.2) **не содержит AE2 ME-кондуитов** (классы/JSON отсутствуют в jar) — основание REBASE;
   - осталось: N7 (переписать Mek-хим/heat-кондуиты), N10 (форк/push на GitHub).
2. **Локализация ru_ru: 21 089 en-ключей, 0 пропущенных** по 43 namespaces активных портов (аудит `final-audit2.txt`); закрыты Mekanism-стек, MI, Silent Gear+Lib, TFC-группа и ещё ~30 ns; **коммиты лежат локально в ~25 репозиториях — push не выполнен (N11, решение владельца)**.
3. **MineColonies +11 / Structurize +6 upstream-пикапов** (2026-10-27 таблица), compileJava PASS после пикапов; ветки ahead 13/5, не запушены.
4. **Beheading 0.2.0**: build PASS, JUnit 7/7, run6 server smoke PASS (GLM парсится, «Invalid Beheading config» отсутствует); open: SG upgrade-адаптер (PL работа не опубликована) и реальные протесты дропов (/kill, Looting, автоматизация).
5. **SG Pack Materials 1.0.0**: data-only, 59 материалов; в run6 мод загрузился, НО в изолированном рантайме видны TagLoader-ERROR для `sgpackmaterials:wood/<дерево>` (regions_unexplored/undergarden отсутствуют в этом run) — на полном модпаке нужно повторное подтверждение.
6. **Silent Gear**: smithing-фиксы `5cd2bdd4` + `2f47afd7`, SGQA runServer **13/13 PASS (probe5)**; ru_ru 100%.
7. **Roadmap публикуется**: cc18e36 → d2a178d (19:43) — «enderio port base + upstream sync + lang audit + handoff», «lang: ru_ru complete».
8. **Graphify**: enderio зарегистрирован; self 9865/38676, with-deps 34516/129923 узлов/рёбер; план-граф +3 шага (eio_base/eio_conduits/eio_qa); опубликован `/var/www/graph` (90 файлов) + зеркало на PL.

## Дата-расхождения, найденные аудитом (важно)

- `data/availability.json` (обновлён 2026-10-26) отстаёт от `data/mods.yaml` (2026-10-28) — требуется перезапуск `scripts/refresh.py`.
- QA-журнал по sg-pack-materials run6 «все 59 декодированы» не учитывает TagLoader-ERROR в изолированном рантайме (см. QA_MATRIX).
- PL-сессия завершилась без итоговой сводки; её работа по SG-адаптеру Beheading остаётся **только** в `/tmp/opencode/beheading-sg-adapter` на PL и не принадлежит ни одной ветке; там же NL `pack-libs/compat/silent-gear-*.jar` модифицирован вне Git (см. DUPLICATES_AND_CONFLICTS).

## Главные блокеры (полный список — BLOCKERS.md)

1. Незапушенные локальные коммиты в ~25 репо + отсутствующие форки (EO) — публикация и клиентский QA блокируются на решение владельца.
2. Координация «gradle.properties dirty (.122)» между агентами (правило уже сформулировано; риск повторного затирания).
3. PL-SG-адаптер Beheading не опубликован и не разрешён с NL-версией (две альтернативные реализации).
4. Клиентский QA волна на Windows ПК (EMI Compendium, Universal Resources, Volcanic Mason, warehouseWorkshop, greenhousegardener, SG GUI + SGPM, Beheading in-game, Ender IO база).
5. N7 Mek-кондуиты Ender IO — следующий большой шаг EO.

## Приоритеты ближайших работ (NEXT_ACTIONS.md)

- NL: N10/N11 (push), N7 (Mek conduits), N3 (Mek-Extras сверка), refresh.py.
- PL: оформить и опубликовать SG-адаптер (безопасно, в отдельной ветке), inventory head-drop систем.
- FI: F1 (GuideME 26.1.15-beta артефакт-дифф), F2 (Ponder bridge — продолжить по открытому API-ограничению), F3 (EMI bridge).
- PC: волна клиентского QA (PC7) поверх опубликованных JAR.

## Прогноз

При опубликованных коммитах и одной волне клиентского QA сборка выходит на статус: 70 готовых + ~15–20 портов, переходящих из QA в клиента-валидацию; критический путь сейчас — публикация (пуш) и Windows QA, а не новые порты.
