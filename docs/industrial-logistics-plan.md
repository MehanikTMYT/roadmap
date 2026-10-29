# Промышленная логистика: ThermaDucts, энергетические сети, Cryo-Stabilized, Compact Industry

Статус: план (2026-10-29). Проверяющий факт-аудит: Modrinth API, CurseForge (файлы/cfwidget), GitHub-репозитории.
Инструментальные факты — в `data/availability.json` (обновляются `scripts/refresh.py`); план — в `data/mods.yaml`.

Контекст: целевая платформа — **Minecraft 26.1.2 / NeoForge 26.1.2.x / Java 25**; NeoForge-сборка на
**26.1.2.122**. Сборка есть только на NeoForge — совместимость с 26.1/1.21.x сама по себе недостаточна.

## 0. Решения (кратко)

| Решение | Содержание |
|---|---|
| ThermaDucts | основной кандидат «Thermal Dynamics» под 26.1.2: NeoForge-only 1.0.2 (2026-10-10), код MIT, ассеты CC BY-NC-SA 4.0. `plan USE`, `status USE_READY` — нужен QA + проверка баланса Cryo-Stabilized |
| DynamiDucts | upstream-оригинал ThermaDucts (`OPTIONAL/WAIT`): альтернатива для сравнения, в пачку с ThermaDucts не ставится |
| Another Dynamics / Modern Dynamics / Pipez | резервы-альтернативы (`OPTIONAL`), одновременно с ThermaDucts не устанавливаются |
| Официальная Thermal Series (CoFH) | стоп на 1.20.1/11.x, веток 26.x нет → `REF` для всех девяти модов; самостоятельный порт — не приоритет |
| Oritech | `USE/USE_READY` (26.1.2 exp-ветка) — уникальные механики в дополнение к MI, не вторая основная ветка |
| Compact Industry | наш мод (`PORT/PORT`) — компактные ниши Thermal Expansion; реализация только после утверждения спецификации |
| Just Dire Things | `USE/USE_READY` — нетипичная автоматизация с обязательными ограничениями баланса (см. матрицу) |

## 1. Что проверено (2026-10-28/29)

- Modrinth API по slug: `thermaducts`, `oritech`, `oracle-index`, `kjs-oritech`, `geckolib`, `athena-ctm`,
  `another-dynamics`, `modern-dynamics`, `pipez`, `modular-drones`, `ac-drones` — версии/лоадеры/лицензии читаны
  напрямую; зависимость-модели Oritech (required: `8BmcQJ2H`=GeckoLib, `b1ZV3DIJ`=Athena; optional:
  `J8MMsNrL`=Oracle Index) резолвлены по ID версий.
- Thermal Series — по Modrinth API (сборок neoforge 26.1.2 нет ни у одного) и GitHub org `CoFH`
  (TeamCoFH → 404, org переименован; ветки 1.20.x, release-файлов после июня 2024 нет; CoFHCore пушнут
  2026-10-27 в ветку 1.20.x).
- Thermal 1.12 legacy — лицензионный аудит ресурсов (см. `docs/cofh-assets-license-audit.md`).
- ThermaDucts/DynamiDucts — происхождение ассетов проверено сравнением md5 против репозиториев
  `CoFH/*-1.12-Legacy` (совпадения подтверждены на выборке; пофайловый аудит — в лицензионном документе).
- CurseForge-файлы (JDT, Dyna, Applied Automata, Cobblegen Galore, Haven, Expanded Logistics) проверены
  через снимки страниц/cfwidget: прямые страницы CF заблокированы (403), данные таких источников
  помечены. CF-запросы в `refresh.py` выполняются только при `CF_API_KEY`.

**Не проверено (правила не позволяют считать это фактами):** поведение ThermaDucts в рантайме 26.1.2.122,
значения FE/t на живой сети, старт выделенного сервера Oritech (Athena client_only), качество сборок
CurseForge-only модов в запуске. Всё это — обязательные QA-сценарии из
`docs/industrial-balance-matrix.md`.

## 2. ThermaDucts — основная универсальная система труб

**Проект:** [Modrinth iPz0KUii](https://modrinth.com/project/thermaducts) ·
[GitHub ImEden6/ThermaDucts, ветка `26.1.2`](https://github.com/ImEden6/ThermaDucts) · CF id 1590868.
**Версии:** 1.0.0 (2026-06-28, alpha) → 1.0.1 → **1.0.2 release (2026-10-10)**, все NeoForge 26.1.2
(требует NeoForge ≥ 26.1.2.76; наша базовая платформа .122 — совместимо по диапазону).
**Лицензия:** `MIT AND CC-BY-NC-SA-4.0` (код MIT, clean-room; ассеты — производные от Thermal Foundation /
Thermal Dynamics 1.12 под CC BY-NC-SA 4.0). **Зависимости: не объявлены** (standalone).
**Происхождение:** форк DynamiDucts (Leclowndu93150), перецелен с 1.21.x на 26.1.2 (только NeoForge).

Функции (по описанию проекта и changelog 1.0.0–1.0.2):

- **Флюсдукты (Energy Ducts): 6 тиров Leadstone → Cryo-Stabilized**;
- **Fluidducts:** Basic, Hardened (температурный), Super-Laminar, Signalum-Plated; сеть как один общий танк;
- **Itemducts:** Basic, Dense, Impulse, Vacuum, Flux-Plated; маршрутизация nearest/furthest/random/round-robin;
- **Сервоприводы, ретриверы, фильтры — по 5 тиров**; whitelist/blacklist, сортировка по моду, component-match;
- Редстоун-управление (Disabled/Low/High) на приводах, 16-канальные redstone-реле;
- **Transport Ducts (viaducts)** — перенос игроков; Structural Ducts; Lux Ducts; Covers;
- 9 сплавов с отдельными рецептами (Lead, Tin, Silver, Invar, Electrum, Bronze, **Signalum, Enderium, Lumium**).

Служебное (для QA): в 1.0.2 закрыт многопользовательский exploit (телепорт в чужую транспортную сеть и
дистанционная правка чужих каналов обойдённым клиентом). Security-регресс проверять с подключением
второго клиента.

### 2.1. Уровни флюсдуков

По чтению кода 26.1.2 (конфиг-модуль ThermaDucts; значения конфигурируемые):

| Тир | FE/t (по коду) | Прогрессия |
|---|---|---|
| Leadstone | 1 000 | ранняя промышленность |
| Hardened | 4 000 | начальные улучшенные сети |
| Redstone Energy | 9 000 | средняя промышленность |
| Signalum | 16 000 | средняя/развитая |
| Resonant | 25 000 | развитая промышленность |
| **Cryo-Stabilized** | `Integer.MAX_VALUE` (по коду `SUPERCONDUCTOR`) | поздняя игра |

Эти значения — **предварительный факт, требующий подтверждающего теста**: перед формированием баланса
прочитать фактические значения конфига в живом jar (не по пересказам). Остальные
числовые характеристики ёмкостей, излучения TPS, пиковые отклики — проверяются в тестах матрицы.

### 2.2. Числовая точность и «бесконечность»

Требования задачи: «почти неограниченная пропускная способность, но не бесконечная генерация».
Внутренний `Integer.MAX_VALUE` FE/t у Cryo-Stabilized — формально «бесконечный поток на один duct».
План ограничений:

1. **Не менять класс** ThermaDucts. Ограничение делается поверх: конфиг (`config`-ключ ThermaDucts, если
   живой) или собственным мостом из Compact Industry: `CryoGate` — обёртка EnergyStorage между сетью
   и/или storage-узлами (лимит, конфигурируемый KubeJS или конфиг-ключом).
2. Обязательная проверка переполнения числовых типов: сеть на нескольких Cryo-каналах от многоуровневых
   FE-источников (MI reactor / Mekanism reactor / Draconic) с Spark-профилированием.
3. Endgame-рецепт должен быть дорогим и требовать поздних материалов (см. `docs/compact-industry-design.md` §1 и
   `docs/industrial-balance-matrix.md`).

### 2.3. Cryo-Stabilized: необходимые условия

- **Есть** в ThermaDucts (внутреннее имя `SUPERCONDUCTOR`, рендер с криотеумом внутри) — живой тир.
- Прогрессия тиров (как запрошено): Leadstone → Hardened → Redstone/Signalum → Resonant → Cryo-Stabilized.
  Названия и скорости сверить с фактической реализацией (см. выше; значения по коду, не официальные).
- Рецепт: проверяется при QA. Если криотеум недоступен без CoFH (ThermaDucts включает 9 сплавов standalone;
  наличие «cryotheum» в наборе — сверить), предложить **наш рецепт через Resource Unification / KubeJS**:
  поздние материалы (на экономике MI/Mekanism/Ender IO, эндериум-подобные), дорогой состав, гейт
  Progression Core. Не вводить новую руду.

## 3. Энергетические сети сборки

| Слой | Владелец | Комментарий |
|---|---|---|
| FE-магистраль | **ThermaDucts** (6 тиров) | основной перенос FE между машинами |
| Подключение машин | ThermaDucts servos/ducts ↔ capabilities модов | IEnergyStorage (FE) у MI, Mek, EIO, Oritech, Compact Industry |
| MI внутренняя сеть | собственные cables MI | не заменять; ThermaDucts НЕ ставится вместо кабелей MI |
| Mekanism | Mekanism (наш порт, `QA`): universal cables в переписи модуля Mek-conduits | концентрация химии и heat — отдельно |
| Create | SU, без прямых конверсий | мост только через наш Hybrid Kinetics |
| ME-запас | AE2 (FE-in-ME = транспорт, не генерация) | правило уже закреплено (`docs/architecture.md`) |
| Конверсия FE↔EU↔Joules | Hybrid Kinetics / отдельные мосты | не встраивать в ThermaDucts |

Прогрессия энергетики: Leadstone (раннее) → Hardened → Redstone/Signalum (среднее) → Resonant (развитое)
→ **Cryo-Stabilized с дорогим рецептом (поздняя игра)**; каждое отклонение оформляется как balance-правка
в матрице, а не как «по ощущению».

## 4. Сервоприводы, фильтры, направления

Контракт с машинами-донорами/приёмниками (MI/Mekanism/EnderIO/Create/Oritech/Compact Industry):

- сторона/направление (Extract/Insert/None) выставляется **на живом канале** (по модели Thermal Dynamics);
- приоритет маршрутов — nearest/round-robin и др.; редстоун-режим на приводе;
- фильтры 5 тиров и ретриверы с дистанцией — от младшего тира; проверка отсутствия exploit'ов (создание/уничтожение блоков);
- интеграционный тест для каждого донора из матрицы: extract→insert, keep in machine, redstone toggle,
  авто-выгрузка в трубы при незанятых слотах.

## 5. Compact Industry — роль и границы

Спецификация — `docs/compact-industry-design.md` (P0: генератор камня, водный аккумулятор; P1: льдогенератор,
фитогенная установка, экстрактор древесных жидкостей, плавка в жидкости, наполнение опустошение
контейнеров; P2: сборщик области, универсальное зарядное). Границы: Compact Industry НЕ дублирует
Pulverizer/Redstone Furnace/Induction Smelter/Alloy Smelter и «стандартные фабрики» — эти ниши закрыты
MI/Mekanism/EnderIO/Create. Согласование ключевых значений и QA — в `docs/industrial-balance-matrix.md`.

Энергоинтерфейс Compact Industry — FE; отдельная проверяемая совместимость с EU — через правильный мост
(Hybrid Kinetics / предусмотренный адаптер), не через прямой EU-встроенный капабилити.

## 6. Альтернативы труб (сравнение, не совместная установка)

| Проект | 26.1.2 NeoForge | Лицензия | Оценка |
|---|---|---|---|
| **ThermaDucts 1.0.2** | да (1.0.2, 2026-10-10) | MIT + CC BY-NC-SA 4.0 | **основной**: полный TD-набор, Cryo-Stabilized, 5 тиров приводов |
| DynamiDucts 1.2.0 | да (CF, 2026-10-28, по данным cfwidget — подтвердить прямым скачиванием) | MIT + CC BY-NC-SA 4.0 | upstream ThermaDucts; multiversion (1.21.1 – 26.1+) — жизнеспособнее долгосрочно; сравнить сборку и качество |
| Another Dynamics 1.3.0.0.0 | да (CF, 2026-09-10) | MIT | иная модель («умные» per-face каналы + датапак-объявления), Mekanism-функции на 26.1.2 выгружены |
| Modern Dynamics 0.9.6 (1.21.1) | нет (26.1-snapshot alpha) | LGPL-3.0 + CC BY-NC-SA 4.0 | ждать 26.1.2; integration с MI-кабелями — релевантно для гипотез унификации |
| Pipez (26.1–26.3 официально) | да | ARR | резерв для ниш, которые ThermaDucts не покроет (например передача химии Mekanism на 26.1.2) |

Правило: **одна универсальная трубо-система в пачке** (ThermaDucts, при провале QA — DynamiDucts);
Ender IO conduits остаются отдельной нишей (компактная многоканальность), MI/Mekanism — внутри их экосистем.

## 7. Согласование с собственными системами

- **Resource Unification**: канонизация тиров Leadstone/Hardened… и 9 сплавов ThermaDucts (signalum, lumium,
  enderium — «CoFH-материалы»), проверка тегов `c:`-общих (слитки/пыли/пластины: create/mek resolver’ы);
  известная проблема: некоторые форки вводят `#c:ingots/steel` (есть грунтовый форк Oritech) — ввести
  одну каноническую категорию во всем сетях.
- **Progression Core**: вектора `Compact` и `Logistics`-тира (Leadstone→Cryo) в общую векторную модель;
  гейты рецептов: Cryo-Stabilized, Compact Industry P1-P2, «strong»-механики JDT — по матрице.
- **EMI Compendium**: категории новых машин/каналов (Compact Industry EMI-plugin — внутри собственного
  компендиум-модуля; рецепты ThermaDucts — собственные категории ThermaDucts).
- **AE Compendium**: только небольшие AE-интеграции; Applied Oritech **не существует** (проверка 2026-10-28/29:
  поиск Modrinth — 0 результатов; AE2-совместимость уже внутри самого Oritech («pattern providers work
  out of the box») — отдельный модуль AE Compendium для Oritech не создаётся без специальной потребности.
- **GuideME / Modpack Guide Integration**: книги встроек JDT (Patchouli) и Oritech (Oracle Index) —
  не дублировать GuideME; события в аудите адаптеров.
- **KubeJS**: балансировка ThermaDucts-конфигов, рецепты Oritech через `kjs-oritech` (ARR), рецепты
  Compact Industry через собственные serializers.
- **MineColonies**: снабжение колонии (Volcanic Mason — существующая колониальная генерация камня;
  Compact Industry генератор камня обоих источников сонастраивается под общий тег).
- **Applied Mekanistics / Mekanism**: мост химии через модуль Mek-conduits Ender IO (перепись в активной
  очереди) — НЕ через ThermaDucts (у той химии нет на 26.1.2).

## 8. Порядок работ (не в активной очереди портов)

1. **QA ThermaDucts 1.0.2** (см. тест-матрицу): выделяемый сервер, сети, servos к машинам, Cryo-проверка.
2. Проверка лицензии/атрибуции ThermaDucts при включении в сборку: jar распространяется целиком, ссылки на его `LICENSE`/`CREDITS` — в документации сборки.
3. Только после: план балансировки Cryo (конфиг/мост), сетевая интеграция в пачку (Pack Compendium
   очередной набор), recipe-гейты Progression Core.
4. Compact Industry — только после утверждения спецификации (документ C) и на отдельном дереве; P0-релиз —
   сначала отдельный jar, не модуль Compendium-сборки.

## 9. Ссылки

- Факты: `data/availability.json` (записи `thermaducts`, `oritech`, …), статусы в `STATUS.md`.
- Спецификация собственного мода: `docs/compact-industry-design.md`.
- Дроны/роботы: `docs/drones-and-robotics.md`.
- Лицензии CoFH: `docs/cofh-assets-license-audit.md`.
- Баланс и тесты: `docs/industrial-balance-matrix.md`.
- Общая архитектура/прогрессия: `docs/architecture.md`, `docs/progression.md`.
