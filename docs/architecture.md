# Собственные системы

Перенесено из master-list от 2026-10-02 (разделы 3, 8–11, 23–35). Поштучные статусы модов — в
[`STATUS.md`](../STATUS.md).

## Modpack Core API

Общий API для всех Compendium/Core-модов: модель управления, telemetry, owner/team/access control, progression-хуки.

## Create Compendium

```
Create Compendium
├── Hybrid Kinetics
├── Power Loader-like chunkloading      ← MERGE Create: Power Loader
├── TFMG ↔ Mekanism compatibility       ← MERGE (⚠ запрет ИИ-работы с TFMG, см. docs/ai-policy.md)
├── generic energy adapters
├── AE2 bridge
├── CC:Tweaked bridge
├── train QoL
├── Train Perspective-like client       ← MERGE client-module
├── optional Trading Floor integration  ← optional MERGE после проверки экономики MineColonies
├── diagnostics
└── MineColonies transport hooks
```

Небольшие QoL/compat-модули Create поглощаются по результатам license/feature audit.

Доноры (REF):
- Create Crafts & Additions — идеи motor/alternator/CC → Hybrid Kinetics;
- Create New Age — отдельная электрическая progression сейчас избыточна;
- Create: Constellation — progression tree, recipe gating, machine/content unlocks, datapack-driven progression.

### Hybrid Kinetics

Требования: Create обязателен, плюс в рантайме нужен минимум один внешний energy provider.

Адаптеры: NeoForge Energy / FE · Mekanism · TFMG · Ender IO · Modern Industrialization · будущие providers.

Функции:
- transmitter → несколько receivers; общий power pool без дублирования мощности; dynamic load sharing;
- минимальный вклад Create и минимальный вклад внешней энергии;
- КПД и потери; защита от energy↔kinetic amplification loops;
- optional cross-dimensional late tier;
- owner/team/access control; общая API-модель управления и telemetry.

Опциональное управление — AE2 и CC:Tweaked. CC:Tweaked получает peripherals, telemetry, policies и events, но не
может обходить физические и балансовые ограничения системы.

## MI Compendium (возможный)

```
MI Compendium
├── tweaks              ← MERGE MI Tweaks
├── sound integration   ← MERGE MI Sound Addon после проверки assets/license
├── EMI integration
├── progression metadata
└── Create/energy compatibility  ← REF/MERGE MI Hand Crank Power
```

MI остаётся основной длинной промышленной веткой progression; Ender IO и Mekanism её не заменяют.

## AE Compendium

```
AE Compendium
├── Polymorph integration        ← Polymorphic Energistics
├── Construction Sticks          ← Applied Construction Sticks
├── Building Gadgets             ← Building Gadgets ↔ AE2
├── terminal QoL
├── progression info
├── Hybrid Kinetics controls
├── energy routing
└── optional integrations
```

Поздние кандидаты: Applied Sorting, AE2 Organizer, AE2 Import Export Card, AE2 No Byproduct, Pattern Encoding
Terminal Quick Math, Applied History-like history, Advanced Memory Card / P2P management.
Отложены: Applied Cooking, Applied Flux, Applied Generators.

Принцип: **FE-in-ME — это транспорт и инфраструктура, а не бесплатная генерация энергии.**

## EMI Compendium

Базовые функции:
- villagers, professions, workstations;
- breeding, beacons/conduits, archaeology;
- advancements, enchantments, mob drops, trades, ore distributions;
- Mekanism multiblock calculators.

Добавляем:
- progression tooltip, progression tree;
- FTB Quest links, alternative crafting paths;
- minimum tier, branch requirements, developer bypass diagnostics;
- Fusion Crafting info, MineColonies production info;
- функциональность Just Enough Archaeology;
- идеи Draconic Insight.

## MineColonies

Основная цепочка: `BlockUI → Domum Ornamentum → Structurize → Multi-Piston → MineColonies`. Существующие порты не
начинаем заново: sync → rebase → semantic compare → runtime → integration.

- **Colonial Industries**: Trade Post · Warehouse Workshop · Volcanic Mason · будущие production jobs.
- **Colonial Recipes**: MineColonies · Domum Ornamentum · Create · MI · Mekanism · Ender IO · AE/logistics recipes
  (+ Better With MineColonies, выбранные рецепты Extra Additions Revamped).
- **Colonial Integrations**:
  - JadeColonies, MineColonies Jade Crops;
  - colony4cc / ComputerCraft;
  - Civillis, JourneyMap, KubeJS, Curios, food, Hordes;
  - AE2, Create, MI, Mekanism, Ender IO.
- **Colonial Server Tools**: MineColonies Build Mode, Colony Limitation, ColonyRank-like функциональность,
  permissions, statistics, administration, export/API.
- **Colonial Transit / Infrastructure API**:
  - providers: Create trains, Steam 'n' Rails, Hypertubes, Ender IO anchors/teleport logistics, Mekanism Teleporter;
  - cost model: walk, wait, transit, energy, access, reliability;
  - Railways Navigator — reference для маршрутов и backend.

### Colonial Borders — расширение территории колонии (запрос 2026-10-03)

**Как сейчас (upstream и наш порт одинаково).**
- Территорию занимают ратуша и **любая** достроенная хижина (`AbstractBuilding.getClaimRadius`): уровни 1–3 → 1 чанк,
  уровни 4–5 → 2 чанка. Гвардейские башни, казармы и надвратная башня занимают больше.
- Новую хижину можно поставить только на уже занятой земле (`EventHandler.onBlockHutPlaced`). Поэтому граница растёт
  медленно и только «от застройки».
- Есть админская команда `CommandClaimChunks` (только для операторов). Конфиг: `initialColonySize`,
  `maxColonySize`, `minColonyDistance`.

**Что сделать** — отдельным модулем Colonial Suite, через API MineColonies и mixin, без правки ядра:
1. **Пограничный столб / межевой камень.** Блок или отдельная «хижина» с собственным `getClaimRadius`, ставится на
   краю территории. Стоимость и уровень растут по прогрессии (ресурсы, уровень ратуши, исследование).
2. **Покупка чанков на карте колонии.** Кнопка «присоединить чанк» в Town Map. Цена растёт с размером колонии.
   Списывается из склада колонии или из Trade Post-экономики.
3. **Конфиг радиусов по типам зданий.** `building id → радиус по уровню`, переопределяет `getClaimRadius`.
   Например, склад, ферма или шахта занимают больше.
4. **Исследование (research).** Ветка «Картография / Землеустройство»: +1 к радиусу всех зданий или к стартовому
   размеру.
5. **Мост с FTB Chunks** (часть Claims Bridge): колониальные чанки видны и защищены в FTB Chunks и наоборот, единые
   правила для команды.
6. **Серверные настройки:** верхний предел, минимальная дистанция между колониями, запрет захвата чужих FTB-claims.

Решение по набору вариантов — за владельцем. Предлагаемый минимум: 1 + 3 + 5.

### Логическая структура MineColonies suite

```
MINECOLONIES ECOSYSTEM
│
├── Core:  MineColonies · Structurize · BlockUI · Domum Ornamentum · Multi-Piston
├── Colonial Industries:  Trade Post · Warehouse Workshop · Volcanic Mason · будущие профессии
├── Colonial Logistics:  ColonyLink · AE2 autocrafting · Warehouse ↔ ME · Universal Resources · logistics providers
├── Colonial Construction:  Palette Swap · подмена материалов blueprint · интеграция Domum Ornamentum · progression-aware палитры
├── Colonial Computers:  colony4cc · CC:Tweaked API · совместимость с Advanced Peripherals · идеи AE2 Colony Exporter
├── Colonial Integrations:  JadeColonies · Jade Crops · MineColonies Compatibility · Civillis · JourneyMap · KubeJS · Hordes ·
│                           AE2 · Create · MI · Mekanism · Ender IO · Regions Unexplored · Oh The Biomes We've Gone (BYG) · FTB Chunks · FTB Quests
├── Colonial AI & Performance:  ColonyPathingEdition
├── Colonial Borders:  межевой столб · покупка чанков · радиусы по типам зданий · research · мост FTB Chunks
├── Colonial Server Tools:  Build Mode · Colony Limitation · рейтинги · права · статистика
├── Colonial Warfare:  War N Taxes · War 'n Nobility · Combat/IFF
├── Colonial Transit:  Create trains · Steam 'n' Rails · Hypertubes · Mekanism Teleporter · route-cost API
└── Content:  Byzantine · Shogun · Nile · прочие style packs
```

ColonialSuite — зонтичный репозиторий, а не один монолитный JAR. Крупные аддоны (ColonyLink, Pathfinding Edition) остаются
отдельными JAR. Совместимость с worldgen (Regions Unexplored, BYG/OTBWG) — это поддержка их блоков в стилях, Palette Swap
и рецептах колонии; с картой — JourneyMap (границы, жители, здания); с FTB Chunks — общий claims-слой (Colonial Borders).

Крупные аддоны:
- Pathfinding Edition — глубокий PORT после стабилизации core;
- War N Taxes — только при разрешённом license path;
- War 'n Nobility, Jade / Farmer's Delight Compatibility — All Rights Reserved: только с разрешения автора или своя реализация с нуля;
- MineColonies Tweaks — GPL-3.0: держать отдельным GPL-модулем (вливание делает модуль GPL), несовместим с MineColonies Gun Tweaks (MIT) — выбрать один из двух;
- War 'n Nobility — поверх War N Taxes;
- Talking Colonists — experimental;
- Compatibility/Tweaks addons — selective MERGE;
- EasyColony — низкий приоритет.

Стили (Byzantine, Shogun, Nile) — это content migration и QA, а не Java-порт.

## Culinary Compendium

Один общий мод совместимости для еды вместо россыпи мелких аддонов (решение 2026-10-03). Базой служит Farmer's
Delight (MIT, upstream-ветка `26.1`).

```
Culinary Compendium
├── Create ↔ FD              ← Central Kitchen (LGPL-3.0); Delightful Creators / Ratatouille — только идеи
├── worldgen ↔ FD            ← Farmer's Cutting: Regions Unexplored / Oh The Biomes We've Gone (/ BOP — опционально)
├── End                      ← End's Delight
├── Ars Nouveau ↔ FD         ← Ars Nouveau's Flavors & Delight (LGPL-2.1, после Ars 26.1.2)
├── Avaritia ↔ FD            ← Avaritia's Delight
├── Occultism ↔ FD           ← Occult Delight
├── Mekanism ↔ FD            ← MekanismDelight (1.20.1 → переписать)
├── MineColonies ↔ FD        ← FD × MineColonies patch (GPL-3.0 → переписать)
├── KubeJS / Jade / EMI      ← KubeJS Delight; Jade-провайдеры; EMI и progression metadata
└── «прочие»                 ← Ocean's Delight, Expanded Delight (утверждены); ARR (My Nether's, Miner's) — только с разрешения
```

Поштучные статусы — раздел «2a. Еда / Culinary Compendium» в STATUS.md и на доске.

**Лицензии.**
- MIT, LGPL: код переносим.
- GPL-3.0: прямой перенос кода сделал бы весь Compendium GPL — берём идеи и данные или переписываем.
- ARR или лицензия не указана: только с разрешения автора или своя реализация.

Правило: новый FD-аддон в сборку не берём. Нужная функциональность переносится сюда (MERGE) или пишется заново.
Лицензию проверяем до переноса кода.

## Modpack Unification Core

```
Modpack Unification Core
├── canonical resources
├── tag normalization
├── recipe-output normalization
├── duplicate detection / hiding
├── conflict index
├── progression bypass detection
└── Polymorph layer
```

| Категория | Что это | Действие |
|---|---|---|
| A | duplicate resource | AUTO UNIFY |
| B | equivalent recipe | AUTO NORMALIZE |
| C | genuine collision | KEEP BOTH + POLYMORPH |
| D | progression bypass | recipe/gating override |

Polymorph-слой: Polymorph/Polymorph+-совместимый conflict engine; поведение Polymorphic Energistics (→ AE
Compendium), Polymorphic Extended Crafting и Polymorphic Occultism. Refined Storage — только если войдёт в сборку.

**Resource Unification ≠ Polymorph**: дубликаты ресурсов канонизируются автоматически, а Polymorph нужен для
настоящих разных рецептов.

## Progression Core

```
Modpack Progression Core
├── progression tiers / branch levels
├── recipe gating / machine gating
├── research / team state
├── FTB Quests · EMI · KubeJS
└── Progression Analyzer
```

Уровень команды — вектор, а не одно число. Пример: Global Tier 5 при Create 3 · TFMG 2 · MI 4 · Mekanism 3 · AE2 3 ·
MineColonies 2 · Magic 1 · Draconic 0.

## Progression Analyzer

Ориентированный weighted hypergraph по всем источникам: crafting, furnaces, Create, TFMG, MI, Mekanism, Ender IO, AE2,
Extended Crafting, Occultism, MineColonies, loot, trades, mob drops, worldgen, quests, research.

Алгоритмы:
- кратчайшие пути: Dijkstra, A*, Yen (K-shortest paths), Pareto frontier;
- структура графа: SCC, positive-gain cycle detection, dominator analysis, dependency closure;
- ограничения: CSP/SAT;
- детекторы: tier-skip, branch-bypass.

Что ищет:
- дешёвые bypass и пропускаемые ветки;
- циклы бесконечных ресурсов и energy amplification loops;
- недоступные предметы и dead-end progression;
- слишком ранние рецепты.

Интеграции:
- **EMI**: виды Craft Tree / Progression Tree / Alternative Paths / Quest Path / Dev-Balance View. В tooltip —
  Minimum / Expected Tier, tier команды, требования веток и ⚠ «Possible progression bypass».
- **FTB Quests** — связь двусторонняя:
  - граф проверяет orphan, impossible и redundant квесты, нарушения порядка, обходимые gates, пропущенные
    обязательные ветки;
  - через dominator analysis предлагает milestones, но не генерирует тысячи мелких квестов;
  - FTB Quests задаёт narrative и milestones, граф проверяет их реальную достижимость.

FTB progression-support: Progression Core, Quest Bridge, Claims Bridge, Exploration Bridge, Stage Loot Bridge.
References: ProgressiveStages, History Stages, Create: Constellation.

## Stage Loot Bridge / Loot Progression

`structure → Lootr → stage-aware loot → Gacha visual layer → artifact / blueprint / key resource → quest / research / progression unlock`

## Combat Compatibility / IFF

Охватывает MineColonies citizens/guards, TaCZ NPC factions, Hordes, Superb Warfare, War N Taxes и automated weapons.

Роли:
- Better Combat — ближний бой;
- TaCZ — огнестрел;
- Superb Warfare — тяжёлое вооружение, техника, авиация;
- MineColonies — организованные поселения;
- War N Taxes — стратегическая война колоний;
- Hordes — PvE-давление.

Нужен единый spawn-control layer (кандидат — Easy Mob Spawn Control).

## Cinematic Process Core

Шаблон — The Shooting Star (REFERENCE/DONOR, не обязательный gameplay-мод): многоэтапные анимации, charging
sequences, beams, rings, движущиеся компоненты, трансформации, cinematic completion.
Применение: Create, TFMG, MI, Mekanism, Draconic, Avaritia, Occultism, Theurgy, Hybrid Kinetics.

Constellation служит референсом progression UX, Shooting Star — референсом cinematic-процессов.

## Regrowth / Settlement Ecology

Regrowth (наш порт 26.1.2 собран и проверен в рантайме) — это:
- plant regrowth, reforestation;
- animal-driven regrowth;
- взаимодействия villager/environment.

Связи: vanilla vegetation, Regions Unexplored, BWG, MineColonies, Civillis, Create farms, tree systems.
Финально сравниваются Dynamic Trees и Oh The Trees You'll Grow по критериям: Forester, Create tree farms, Structurize
blueprints, worldgen, производительность сервера, сохранение состояния деревьев.

## CC:Tweaked

Общая программируемая платформа. Интеграции: Hybrid Kinetics, AE2, MineColonies, MI, Mekanism, Ender IO, фабрики и
энергетика, alerts и dashboard. Кандидаты: Advanced Peripherals, colony4cc → Colonial Integrations, наш Colonial
Computers.

## Developer tools

- MineColonies Schematic Building Autoscanner;
- Structurize Datagen / Blueprint Tools;
- Modpack Core API;
- Progression Analyzer CLI/export, GraphML / Graphviz / JSON export;
- CI progression regression tests;
- upstream-watch для портируемых модов. Этот репозиторий — его пользовательская часть, а на VPS работает
  `mod-upstream-watch` с зеркалами.

## Локализация на русский (запрос 2026-10-03)

Цель: вся сборка полностью на русском — предметы, блоки, GUI, подсказки, квесты, сообщения в чате.

- **Наши порты и форки** (MineColonies, Structurize, BlockUI, Domum, Create-порт, Colonial Suite и т.д.): дополнять
  `ru_ru.json` в самом моде. Сразу найдено непереведённое в MineColonies: «We suggest using the build tool…», «Assign to
  Builder», «Settlement Covenant», «You cannot place a building outside of your colony…».
- **Чужие моды без нашего форка:** отдельный ресурспак сборки «Modpack RU» (`assets/<modid>/lang/ru_ru.json`) с
  приоритетом над модами.
- **Инструмент:** скрипт-аудит — по каждому JAR сравнивает ключи `en_us` и `ru_ru`, выдаёт отчёт о покрытии и шаблон
  недостающих строк. Отчёт о покрытии — колонка в STATUS.
- **Квесты FTB, KubeJS, книги (Modonomicon/Patchouli)** — локализовать через их собственные lang-механизмы.
- Перевод не должен ломать форматные коды (`%s`, `%1$s`, `§`) — проверка в аудите.

## ModUpdater — распространение сборки

Собственный мод (`forks/ModUpdater`, NeoForge 26.1.2), **один jar для клиента и сервера**:

- **выделенный сервер** раздаёт свой клиентский набор модов по HTTP (`/manifest.json`, `/files/<name>`, порт 25566):
  всё из `mods/` кроме `serverOnly`, плюс клиентские моды из `modupdater/client-mods/`; при входе игрок получает адрес;
- **клиент** при каждом запуске, на стадии early mod discovery (до загрузки остальных модов), приводит `mods/` в
  **полное соответствие** с сервером (режим `mirror` по умолчанию; исключения — `protectedFiles`), проверяя SHA-256;
  обновлённый набор грузится в том же запуске, собственный jar меняется после выхода;
- устройство: FML 11 не пускает jar с early-сервисом в игровой слой, поэтому внешний jar = locator + JDK-only ядро,
  а сам `@Mod` вложен и подключается locator'ом.

Это канал выпуска сборки: финальный узел плана «Релиз».

**Ограничение раздачи.** ModUpdater раздаёт jar со своего сервера, то есть распространяет чужие моды. Это допустимо, только
если лицензия разрешает распространение и на CurseForge не стоит `allowModDistribution = false`. Проверка 2026-10-09 по
51 моду с CurseForge: запрет стоит у MineColonies Gun Tweaks, Not Enough Creepers и Olafs Relatively Placed Blocks (оба
варианта). Такие моды переводятся в **SKIP** (решение 2026-10-09): сборка рассчитана на полную синхронизацию с сервера, ручная
докачка игроком не предусмотрена. Пересматривать, если автор разрешит раздачу.

## Проектные ветки из старого плана (design only, сверка 2026-10-08)

Эти направления были зафиксированы в раундах 31–41 (сентябрь 2026) как проектные решения и до сих пор не
реализованы. Полные документы лежат в рабочем каталоге форков (`/root/home/forks/*.md`); здесь — суть и статус,
чтобы ничего не потерялось.

| Ветка | Суть | Статус / когда браться |
|---|---|---|
| **AE ↔ Create Supply Federation** (`AE_CREATE_SUPPLY_FEDERATION_DESIGN.md`) | связка сетей AE2 и логистики Create. Согласованные инварианты: удалённо хранимое ≠ изготовимое (`REMOTE_STORED != CRAFTABLE`); перенос предшествует крафту | только проект; начинать после клиентского QA Create. Create Stock Bridge (tom5454) уже даёт базовый мост — сверить инварианты с ним |
| **Lost knowledge** (`LOST_KNOWLEDGE_DESIGN_2026-09-04.md`) | мир был индустриальным; знания не изобретаются, а восстанавливаются. Гейт = «ещё не вспомнил», а не «запрещено». Четыре класса и четыре области знаний; передаваемость задаётся на запись | проект; опирается на Progression Core / Analyzer |
| **World archive** (`WORLD_ARCHIVE_DESIGN_2026-09-04.md`) | физический слой Lost knowledge: места, хранящие информацию (waypoints, works и др.), которые игрок «опрашивает ногами» | проект; структуры/лут не созданы. Связан с Archaeology bridge, Stage Loot, Regrowth |
| **Archaeology bridge** (наш модуль) | археология Better Archeology как вход в Lost knowledge: находки → фрагменты знаний, лут по стадиям (Stage Loot) | проект; после Progression Core |
| **Hidden investigations** (`HIDDEN_INVESTIGATIONS_DESIGN_2026-09-04.md`) | необязательные расследования вне критического пути; канон — авторский и одинаковый во всех мирах, получение улик может быть частично случайным (поправка Round 32.1) | проект |
| **Magic stack** (`MAGIC_STACK_ARCHITECTURE_2026-09-04.md`) | пять магических модов как одна система с пятью гранями: слои Foundation → Practice (Theurgy, NeoVitae) → Expression (аддоны Ars) → Bridges (Ars Technica — шов magic ↔ industrial power) | проект; ждёт Ars Nouveau на 26.1 (WATCH) |
| **Industrial Fluid Unification** (`INDUSTRIAL_FLUID_UNIFICATION_2026-09-04.md`) | три слоя: common tags (нефть, дизель, бензин, керосин, LPG, нафта, смазки, этанол, пар…) → каноническая Fluid ID на выходе → lossless-нормализация дубликатов; жёсткая граница с Mekanism | матрица не заполнена: нужны реальные ID из TFMG/MI/Mekanism/Ender IO (MI уже портирован — можно начать) |
| **TFMG как владелец нефтехимии** (`TFMG_PETROLEUM_UNIFICATION.md`) | гипотеза: TFMG — канонический поставщик нефтехимии; Diesel Generators — потребитель, а не вторая нефтяная экономика | ⚠ **ИИ-работа с кодом TFMG запрещена** лицензией/CONTRIBUTING (см. `docs/ai-policy.md`): проверять гипотезу и писать интеграцию может только человек, либо по официальной сборке 26.1.2. Запасной вариант владельца нефтехимии — MI (своя нефтепереработка, порт уже есть) |
| Energy Conversion / Material Unification | уже описаны выше (Modpack Unification Core, Hybrid Kinetics): величины FE/SU/тепло/топливо не смешиваются, конверсия через КПД | матрица материалов не заполнена (процедура заполнения в `INDUSTRIAL_MATERIAL_UNIFICATION_2026-09-04.md`) |

## Риск: TFMG в прогрессии

TFMG заложен в ярус «Create / TFMG» (`docs/progression.md`), в Hybrid Kinetics (адаптер) и в унификацию нефтехимии.
С 2026-10-08 известно, что ИИ-порт TFMG запрещён (`docs/ai-policy.md`). Пока нет официальной сборки 26.1.2 или
ручного порта, эти части плана считаются заблокированными. Решение — за пользователем: ждать TFMG, портировать
вручную или отдать роль нефтехимии MI.

**Решение 2026-10-09 по TFMG:** ждём официальную сборку TFMG для 26.1.2; до неё нефтехимию сборки закрывает
Modern Industrialization (цепочки нефти/пластика/топлива MI). Связку TFMG ↔ Mekanism откладываем до той же сборки.

**Платформа (2026-10-09):** все порты собираются на NeoForge **26.1.2.114** (последняя для 26.1.2); тяжёлые сборки и
смоук-тесты — на vdsfi (`forks/.port-tools/remote-build.sh`, с очисткой).

## Новые интеграционные системы (2026-10-27)

- [Modpack Guide Integration](modpack-guide-integration.md): GuideME как общий вход, optional-адаптеры Ponder/EMI/квестов и нативных руководств. Аудит адаптеров продолжается; готов первый ресурсный пакет ru/en.
- [Beheading](beheading.md): отдельная система единого расчёта шанса, enchantment и Silent Gear, без повторных head-roll. Аудит адаптеров продолжается; математическое ядро прошло 10277 проверок.
- [Активная очередь портов и upstream](active-work-2026-10-27.md): только начатые порты и их зависимости.

## Промышленно-логистическое направление (2026-10-29)

Фактический аудит ThermaDucts/CoFH-серии/Oritech/Just Dire Things/дрон-систем (Modrinth API, CurseForge,
GitHub; даты в документах). Записи добавлены в `data/mods.yaml` (секции `compact`, `oritech`, `thermal`,
`dire`, `drones`), факты — в `data/availability.json`.

- [Industrial logistics plan](industrial-logistics-plan.md): ThermaDucts — основная универсальная
  трубо-система 26.1.2 (NeoForge-only, 1.0.2; код MIT, ассеты Thermal 1.12 под CC BY-NC-SA 4.0),
  6 тиров флюсдуков до Cryo-Stabilized; роль энергетических сетей и servo-контрактов; альтернативы
  (DynamiDucts, Another/Modern Dynamics, Pipez) — сравнение, не совместная установка.
- [Compact Industry design](compact-industry-design.md): спецификация собственного мода компактных
  машин (P0: генератор камня, водный аккумулятор) в стиле Thermal без CoFH-кода; реализация — после
  утверждения спецификации, вне активной очереди портов.
- [Drones and robotics](drones-and-robotics.md): классы механик (курьерские/программируемые/строительные/
  личные дроны), сравнение кандидатов, безопасность мультиплеера, минимальный набор без дублирования.
- [CoFH assets license audit](cofh-assets-license-audit.md): DBaJ v2 (README-только), 1.12-легаси
  (код ARR, ресурсы CC BY-NC-SA 4.0), ThermaDucts-происхождение, план по-файлового аудита и атрибуции.
- [Industrial balance matrix](industrial-balance-matrix.md): ролевая матрица, пересечения, матрица
  передачи энергии, стадии для Progression Core, ограничения сильных механик (JDT time/paradox, Dyna
  buddings), обязательный тест-план §7.
- [ThermaDucts QA](thermaducts-qa.md): первая headless-сессия 2026-10-29 — старт 26.1.2.122 PASS,
  сети 100/500/1000 PASS, item E2E PASS, механика энергии/буферов/Cryo из кода и конфига, известные
  дефекты (потеря предметов в полёте при рестарте), открытые клиентские сценарии.

Решения: официальная Thermal Series — стоп на 1.20.1 → REF; самостоятельный порт CoFH не приоритет;
Applied Oritech и Create: Bumblebot не подтверждены как существующие проекты (в план не входят);
BuildCraft и BuildCraft Community Edition — вне рассматриваемого набора (исключены пользователем).
