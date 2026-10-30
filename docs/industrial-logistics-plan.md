# Промышленная логистика: ThermaDucts, энергетические сети, Cryo-Stabilized, Compact Industry

Статус: план (2026-10-29). Проверяющий факт-аудит: Modrinth API, CurseForge (файлы/cfwidget), GitHub-репозитории.
Инструментальные факты — в `data/availability.json` (обновляются `scripts/refresh.py`); план — в `data/mods.yaml`.

Контекст: целевая платформа — **Minecraft 26.1.2 / NeoForge 26.1.2.x / Java 25**; NeoForge-сборка на
**26.1.2.122**. Сборка есть только на NeoForge — совместимость с 26.1/1.21.x сама по себе недостаточна.

## 0. Решения (кратко)

| Решение | Содержание |
|---|---|
| ThermaDucts | основной кандидат «Thermal Dynamics» под 26.1.2: NeoForge-only 1.0.2 (2026-10-10), код MIT, ассеты CC BY-NC-SA 4.0. `plan USE`, `status QA` с 2026-10-29 — runtime-QA частично пройдено (headless), см. `docs/thermaducts-qa.md` |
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

**Не проверено (правила не позволяют считать это фактами):** поведение в рантайме с клиентом
(меню труб/серий exploit-регресс со вторым клиентом), реальный перенос FE между машинами
(нужны клиентские side-конфиги доноров), fluid-сети в рантайме, качество сборок
CurseForge-only модов в запуске, Oritech dedicated старт. Проверенное 2026-10-29 —
`docs/thermaducts-qa.md` (старт 26.1.2.122, сети 100/500/1000, item E2E, save/load, JFR).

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

**Подтверждено чтением кода и конфига 1.0.2 и runtime-QA** (`docs/thermaducts-qa.md` §3.1–3.4, §9).
Значения из `MNConfig` (конфигурируемые): 1000 / 4000 / 9000 / 16000 / 25000 FE/t по порогам
Leadstone → Resonant; ёмкости 5k/20k/45k/80k/125k FE на узел-с-машиной (не на каждую трубу —
runtime-замер §9.2.3). **Cryo-Stabilized — это не тир с буфером**, а класс `SuperConductorGrid`:
сеть без буфера (capacity 0), которая каждый тик тянет до `Integer.MAX_VALUE` FE из соседних
FE-источников и раздаёт соседям узлов тем же вызовом (атомарно, с возвратом остатка в ту же
транзакцию). Пассивного «push» в Cryo-трубу нет (`receiveEnergy()==0`). Предел одной
транзакции — `Integer.MAX_VALUE` (int EnergyHandler API); выше NeoForge не даёт; «почти
неограниченность» = накопление в машинах, не в трубах. **Runtime-замеры (probe, §9.1):**
1 источник → 1 приёмник = 2 147 483 647 FE/t; 2 источника → 1 приёмник = 4 294 967 294 FE/t;
100-трубная линия через границы чанков и 12 сетей × 300 труб (3600) — TPS без деградации.
**Важное ограничение рантайма:** распределение Cryo 1→N — «первый по порядку узла забирает всё»
(round-robin нет, §9.2.2), 1-node сеть (источник и потребитель на одной трубе) не переносит
энергию вовсе (§9.2.1).

| Тир | FE/t (base=1000) | Ёмкость/трубу | Механика |
|---|---|---|---|
| Leadstone | 1 000 | 5 000 | буфер сети int |
| Hardened | 4 000 | 20 000 | буфер сети |
| Redstone Energy | 9 000 | 45 000 | буфер сети |
| Signalum | 16 000 | 80 000 | буфер сети |
| Resonant | 25 000 | 125 000 | буфер сети |
| **Cryo-Stabilized** | MAX_INT за вызов | **0 (не буфер)** | pass-through распределитель |

### 2.2. Числовая точность и «бесконечность»

Требование задачи: «почти неограниченная пропускная способность, но не бесконечная генерация».
Факты QA (`docs/thermaducts-qa.md` §3.3–3.4):

1. **Cryo — уже pass-through без буфера**, поэтому «переполнение буфера сети» у него невозможно
   по конструкции; потолок одной операции — `Integer.MAX_VALUE` FE (int API NeoForge).
   Потери нет: остаток возвращается источнику в той же транзакции.
2. Меняющаяся точка для баланса: Cryo-сеть с s активными источниками и n узлами тратит
   O(s × n) вставок за тик — перф-бюджет для «гига-магистралей» (замер — задача §7.4 матрицы).
3. Конфиг мода не ограничивает Cryo (лимит в классе). Наше ограничение-надстройка (если
   понадобится потолок ниже MAX_INT) делается мостом механики вне мода без его правки.
4. У обычных тиров буфер сети int; ёмкость = Σ узлов-с-машинами × tier-ёмкость (не n_труб,
   runtime-замер §9.2.3 QA); теоретический int-порог переполнения — 17 179 Resonant-узлов
   в одной сети (не практично, но задокументировано).
   **Рантайм-вывод §9.3:** буфер существует только в памяти и не переживает unload/reload
   (Отрыв целевого от Файла при сверке: shares на диске == 0, повторный подключ приёмника
   \"0 FE\") — трубы использовать только как транспорт; энергетическое состояние в пачке
   держат машины. В CR-Scope: наш гейт для Cryo при наличии конфиг-потолка не оправдан —
   мост only, если владельцу явно нужен потолок ниже int.
5. Энергосеть ThermaDucts обычных тиров наполняется ТОЛЬКО пушем доноров
   (`EnergyGrid.receiveEnergy`); тянуть из машин умеет только Cryo-класс. Требование к машинам
   в пачке: иметь выгружаемую FE-сторону (у MI/Mekanism/EIO это есть; у ванильных батарей — нет).
   Runtime-факт §9.2.4: донор, который сам принимает FE, получает ≈50 % потока обратно —
   машины пачки настраивают ввод только на стороне `INSERT_ONLY`.
6. Предметные ducts: внешняя дверь insert/extract == 0 (hoppers не работают, runtime §9.4);
   вход только через сервоприводы/ретриверы. Fluidducts: 120/240/1920 mB/t на сеть,
   сохраняются честно (runtime §9.5).
7. **2026-10-30 — ветка исправлений `qa-fixes-2026-10-29`** (см. `thermaducts-qa.md` §10;
   коммиты `1960e60`→`8ffb075`, финальный jar SHA `138bc992…`): fair-share энергии (Cryo и
   обычные тиры), работа «источник/потребитель на одной Cryo-трубе», полный void Super-Laminar
   (intake и приёмник до int-max; первый случай снова честный 50/50 при двух приёмниках без потерь
   — первопричина найдена: per-op `SnapshotJournal` танка breached плюс FIFO порядок close-callbacks
   NeoForge), server-side восстановление предметов в полёте (два mid-flight рестарта вернули ровно
   256 стиков) и ownership буфера Energy-сетей (`EnergyShare` на диске; после restore буфер ровно
   125 000). Все runtime-валидации на fix jar PASS; ThermaDucts остаётся `QA` до клиентской валидации.

### 2.3. Cryo-Stabilized: необходимые условия

- **Есть** в ThermaDucts 1.0.2 (внутреннее имя `SUPERCONDUCTOR`, блок `energy_duct_superconductor`).
  Runtime-старт проверен; предметно-логическое поведение подтверждено кодом + NBT, сквозной
  поток в рантайме головной машины ждёт клиентской сессии (см. `docs/thermaducts-qa.md` §8.2).
- Прогрессия тиров: Leadstone → Hardened → Redstone Energy → Signalum → Resonant → Cryo-Stabilized;
  конфигкие значения выше.
- **Рецепт в jar**:.resonant-empty + electrum + hardened glass → `superconductor_empty` (×6);
  `superconductor_empty` + `minecraft:blue_ice` → Cryo duct. **Криотеум НЕ нужен**: гейт —
  электрум (и Resonant-оковка). При желании подорожнить — нашими recipe-гейтами KubeJS/Unification,
  не новым материалом.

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

1. **QA ThermaDucts 1.0.2** — частично выполнено 2026-10-29 (headless-сервер): старт, сети
   100/500/1000, item E2E, save/load, JFR; остаток (клиентские сценарии, FE-перенос, fluid,
   второй-клиент security) — по матрице. Отчёт: `docs/thermaducts-qa.md`.
2. Проверка лицензии/атрибуции ThermaDucts при включении в сборку: jar распространяется целиком, ссылки на его `LICENSE`/`CREDITS` — в документации сборки (лицензия сверена: MIT-код + CC BY-NC-SA 4.0 ассеты; см. `docs/cofh-assets-license-audit.md` §2.1).
3. Только после: план балансировки Cryo (RT-сценарии, если найдётся смысл в потолке ниже MAX_INT — мост вне мода), сетевая интеграция в пачку (Pack Compendium
   очередной набор), recipe-гейты Progression Core.
4. Compact Industry — только после утверждения спецификации (документ C) и
   на отдельном дереве; P0-релиз — сначала отдельный jar, не модуль Compendium-сборки.
   Техническая спека готова (часть II design-документа, 2026-10-29): S0/S1 стартуют без
   дополнительных архитектурных решений.

## 9. Ссылки

- Факты: `data/availability.json` (записи `thermaducts`, `oritech`, …), статусы в `STATUS.md`.
- QA-отчёт ThermaDucts: `docs/thermaducts-qa.md` (2026-10-29; артефакты в agent-work).
- Спецификация собственного мода: `docs/compact-industry-design.md`.
- Дроны/роботы: `docs/drones-and-robotics.md`.
- Лицензии CoFH: `docs/cofh-assets-license-audit.md`.
- Баланс и тесты: `docs/industrial-balance-matrix.md`.
- Общая архитектура/прогрессия: `docs/architecture.md`, `docs/progression.md`.
