# Дроны и роботика: кандидаты, роли, безопасность (2026-10-29)

Статус: план. Факты — из Modrinth API / CurseForge-снимков / GitHub (26.10–28.10.2026).
Аудит фактов выполнен независимо: данные в `data/availability.json`, статусы — `data/mods.yaml`, секции
«33b. Дроны, роботы и автоматизация», «5b. Just Dire Things», «4b. Oritech».

## 1. Классы механик (не путать)

| Класс | Что это | В сборке |
|---|---|---|
| Курьерские дроны / посылки | доставка предметов по адресам (Create packagers, Oritech drone ports) | сеть Create отложена; Oritech — транспортные порты |
| Программируемые роботы | Lua-управление инвентарём/действиями (turtles, OC-роботы, AC-Drones) | CC: Tweaked — база; OC: Modernized — WAIT |
| Строительные рои | автоматическая установка блоков по схемам (Applied Automata, Building Gadgets) | Applied Automata — WAIT до проверки лицензии; Building Gadgets 2 уже в системе |
| Личные дроны-спутники | боевые/шахтёрские компаньоны (Modular Drones, Buddy Drones, Robit) | Modular Drones — кандидат |
| Мини-роботы-компаньоны | Robit (Mekanism), turtles CC:T | присутствуют в существующих модах |

Robit (Mekanism), CC:T turtles и летающие программируемые дроны — разные классы: Robit — компаньон,
turtle — наземный Lua-исполнитель, AC-Drones/OC — летающие программируемые агенты.

## 2. Кандидаты: сравнение (факты)

| Мод | Существует | 26.1.2 NeoForge | Лицензия | Источник кода | Статус/план |
|---|---|---|---|---|---|
| Create: Mobile Packages | да (Modrinth `create-mobile-packages`, Timplay33) | нет (1.20.1/1.21.1; 0.7.8 от 05.10.2026) | MIT | GitHub timplay33/Create-Mobile-Packages | `WAIT/WAIT` |
| Create: Expanded Logistics | да (только CF, id 1527977, OGTEnzoHD) | нет (1.21.1, 1.2.1) | MIT | **не найден** | `WAIT/WAIT` |
| Create: Bumblebot | **не подтверждён** (Modrinth/web — 0 релевантных) | — | — | — | нет записи; см. §4 |
| Create: Beyond the Belt | да (Modrinth `YqvybHxK`, 1.21.1) | нет | **ARR**, disclosure ai_content (код/текст), нет source | нет | `OPTIONAL/BLOCKED_LICENSE` |
| Applied Automata | да (только CF, id 1725336, Travelboy22) | **да** (1.0.0-neoforge-26.1.2, 10.10.2026; 1.0.1 — 1.21.1) | не найдена | не найден | `OPTIONAL/WAIT` до лицензии |
| Modular Drones | да (Modrinth `modular-drones`, KesslerCascade) | **да** (1.3.2, 25.06.2026) | CC-BY-4.0 | GitHub KesslerCascade/modular-drones | `OPTIONAL/USE_READY` |
| OpenComputers: Modernized | да (GitHub-only, habzg) | нет (1.21.1: 1.10.7, 20.09.2026) | MIT | habzg/OpenComputers-Modernized | `WAIT/WAIT` |
| AC-Drones | да (Modrinth `ac-drones`, qrmcat) | нет (Fabric 1.20.1/1.21) | LGPL-2.1+ | GitHub ApioCraft/ac-drones | `REF/REF` |
| CC: Tweaked | да (в сборке, `USE_READY`) | да (26.1.2: 1.120.0 alpha; ветки mc-26.1/26.2/26.3 активны) | MIT | cc-tweaked/CC-Tweaked | в сборке |
| Advanced Peripherals | да | нет (1.21.1: 0.8.2a) | Apache-2.0 | IntelligenceModding/AdvancedPeripherals | `OPTIONAL/PORT` (запись существовала) |

Oritech — drone ports (транспорт посылок, с exp8 работает **между измерениями**) — входит с самим Oritech;
отдельного «промышленного дрона-рабочего» в публичном описании Oritech нет.
JDT Time Accelerators (26.1.2) — автоматизация Time Wand; AE2-карта ускорения пока 1.21.1 → `WAIT`.

## 3. Доставка посылок (Create-экосистема)

Обе живые системы — **1.21.1 only**: Create без официальной 26.1.2-сборки, и оба аддона требуют
Create ≥ 6.0.9 API. Наш Create — собственный порт для 26.1.2 (`QA`). Порядок:

1. Ждать официальные 26.1.2-сборки Mobile Packages / Expanded Logistics ИЛИ сверить API против наших сборок Create;
2. выбрать **одну** систему доставки (обоснованно, после QA):
   - Mobile Packages — MIT, открытый код, Robo Bee + адресные посылки + логистические сети;
   - Expanded Logistics — MIT, только CF, исходники не найдены; при наличии репозитория — сравнить
     функциональность (Delivery Drones, Freight Scanner, CC:T-периферия нужна для программируемой логистики);
3. Beyond the Belt — исключён (LICENSE ARR + заявленный ai_content + нет исходников);
4. «Bumblebot» — не подтверждён отказ; функционально ниша закрыта п. 1–2.

Oritech drone ports (межизмеримая отправка) — «тяжёлая» промышленная доставка; никоим образом не
вторая универсальная курьерская сеть после выбор Create-системы.

## 4. Программируемая роботика

- **CC: Tweaked** — уже в сборке (`USE_READY`); 26.1.2 сборки есть (1.120.0, alpha-канал), upstream ветки
  mc-26.1/26.2/26.3 активны. Основание для программируемой автоматизации.
- **Advanced Peripherals** — 26.1.2 сборки нет (1.21.1) → порт ждём, запись существовала (`OPTIONAL/PORT`);
  блокер для периферии AE2 (дистанционный stock, ME-bridges) — временная замена: colony4cc (уже в
  системе) и собственные peripherals.
- **OpenComputers: Modernized** — 1.21.1 (NeoForge), 26.x нет → `WAIT`; портирование этой задачи не входит.
  Альтернатива для сравнения: OpenComputers II (Sangar, 1.21.1, MIT) — рассмотреть при выборе платформы.
- **AC-Drones** — только донор (автор прямо предупреждает: «NOT ready for public multiplayer», проверка
  прав частична). В сборку не ставить.
- Нужные свойства своей базы роботов (CC:T + свои периферии): программирование агентов, координация
  нескольких исполнителей, распределение задач, управление инвентарями, интеграции с AE2 и MineColonies
  (colony4cc/AE2 Colony Exporter-идеи).

## 5. Строительство дронами

- **Applied Automata** (26.1.2 есть): схемы Litematica → рои строительных дронов из ME-сети, авто-craft,
  Destruction Drones, совместимость с FTB Chunks (установка блока считается действием владельца).
  Блокер: **лицензия и исходники не найдены** — WAIT; в пачку не включать пока лицензия не ясна.
- Альтернатива уже в системе: **Building Gadgets 2** (наш порт, `QA`) + модуль AE Compendium
  («Building Gadgets ↔ AE2») — покрывает большую часть строительного использования без лицензионных
  рисков; если Applied Automata очистит лицензию — сравнить.

## 6. Личные/вспомогательные дроны

- **Modular Drones** (26.1.2 есть, CC-BY-4.0, открытый код): сборка дрона игроком из блоков определяет
  способности (стрельба/шахтёрство/сбор/луч), пересборка меняет способности; «программирование» —
  конфигурация, а не Lua. Зависимость Architectury (обязана быть на 26.1.2 — проверить при QA);
  несовместим с Buddy Drones (в пачку брать ОДИН).
- Buddy Drones (rearth) — предок, на Modrinth `5NYdYLm1`, 1.21.1; включение отдельно не требуется.
- Robit (Mekanism) — компаньон: остаётся у Mekanism, роль не пересекается.

## 7. Требования серверной безопасности (обязательные для любого дрона/робота)

1. Лимиты на агента и на глобально: количество одновременных агентов сервера (config), rate-limit
   действий/тик, запрет координационного «спама» пакетов.
2. Подчинение защите территорий: FTB Chunks/Teams (у Applied Automata заявлено; проверять тестом),
   для программируемых — turtle/drone actions через защищённые claims запрещены.
3. Нет дублирования инвентарей: перемещение только с транзакционной записью; производственные снимки-
   состояния запрещены (см. Just Dire Things/Paradox Machine в `docs/industrial-balance-matrix.md` §5).
4. Anti-loop: для CC:T включить и закрепить серверные бюджеты (`computercraft-server.toml`:
   `max_main_computer_time`, `max_main_global_time`, `computer_threads`, `http.*` лимиты, топливо turtles);
   для портов дронов — тот же принцип (по элементам конфигов).
5. Crash-consistency: дрон/робот после рестарта сервера не должен «восстанавливаться с дублированием»
   содержимого; при неопределённом состоянии — сброс в инвентарь владельца, не into мир.
6. Кросс-измерения: любой межизмеренный перенос — только через собственные «дорогие» механики
   (drone ports Oritech: цена/пропускная способность exp8 не проверены — обязательный тест), без обхода загрузки чанков.
7. Обязательные QA-сценарии → `docs/industrial-balance-matrix.md` §7 (рои, 100/500/1000 машин,
   MSPT/TPS профилирование Spark).

## 8. Минимальный набор (композит решения)

| Роль | Мод (статус) |
|---|---|
| Программируемая база | **CC: Tweaked** (в сборке) |
| MP-периферия (AE2/MC) | Advanced Peripherals — после порта 26.1.2 (`WAIT`) |
| Строительство | Building Gadgets 2 (в системе) → заменить/дополнить Applied Automata, если лицензия проверена |
| Доставка посылок | Create: Mobile Packages ИЛИ Expanded Logistics — один после 26.1.2-статуса; Oritech ports как «промышленный канал» |
| Личные дроны-спутники | Modular Drones (после QA зависимостей) |
| Двойные/тяжёлые системы | Не ставить: Beyond the Belt (ARR), AC-Drones; Buddy Drones не ставить вместе с Modular Drones |

## 9. Ссылки

- Факты: `data/availability.json`; статусы: `STATUS.md` (секция «33b. Дроны, роботы и автоматизация»).
- Баланс/тесты: `docs/industrial-balance-matrix.md`; логистика: `docs/industrial-logistics-plan.md`.
- Колониальная роботика: `docs/architecture.md` (Colony Computers, colony4cc, AE2 Colony Exporter ideas).
