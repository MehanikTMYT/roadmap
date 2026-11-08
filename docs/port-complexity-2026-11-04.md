# Сложность портов на 26.1.2 — рейтинг 2026-11-04

Метод: для модов с зеркалом `mod-upstream-watch` — точный подсчёт `.java`/миксинов/ Kotlin по ветке зеркала (`ls-tree -l`); для остальных — GitHub API (`.java` через code search, иначе языковые байты) + список веток. Тиринг: **EASY < 150 .java и ≤6 миксинов**, **MEDIUM < 400 .java и ≤12 миксинов**, иначе **HARD**. Моды с официальной сборкой 26.1.2 и собственные моды в рейтинг не входят.

Кандидатов на порт: **54** (EASY 24, MEDIUM 18, HARD 9, нет данных 3).

## Простые (рекомендуемый первый эшелон) — 24

| Мод | Статус | Размер | Помехи/плюсы |
|---|---|---|---|
| JadeColonies | MERGE | 11 .java | миксинов: 0; наш форк уже есть |
| MineColonies Jade Crops | MERGE | 11 .java | миксинов: 0; наш форк уже есть |
| Multi-Piston | REBASE | 12 .java | миксинов: 0; наш форк уже есть |
| Ocean's Delight | MERGE | 16 .java | — |
| Yet Another Industrialization | PORT | 22 .java | миксинов: 1; Kotlin |
| MekanismDelight | MERGE | 28 .java | MIT |
| MI Sound Addon | MERGE | 32 .java | MIT |
| End's Delight | MERGE | 37 .java | MIT |
| Ars Elemental | WAIT | 47 .java | GPL-3.0 |
| Industrialization Overdrive | PORT | 52 .java | миксинов: 1 |
| Ars Nouveau's Flavors & Delight | WAIT | 66 .java | LGPL-2.1 |
| Applied Botanics | WAIT | 67 .java | LGPL-3.0 |
| EasyColony | PORT | 81 .java | GPL-3.0 |
| Expanded Delight | MERGE | 85 .java | — |
| ColonyLink | PORT | 87 .java | миксинов: 0; наш форк уже есть |
| Avaritia's Delight | MERGE | 89 .java | — |
| MI Tweaks | MERGE | 89 .java | миксинов: 1 |
| BlockUI | REBASE | 109 .java | миксинов: 0; наш форк уже есть |
| Starbuncle Mania | WAIT | 113 .java | GPL-3.0 |
| Voxy | WAIT | 126 .java | миксинов: 1 |
| Ae2EmiQuickFill | PORT | ~917 стр. Java | MIT |
| Chaotic Energy Crystal | PORT | ~3 414 стр. Java | MIT |
| Farmer's Delight × MineColonies Compatibility Patch | MERGE | ~12 816 стр. Java | GPL-3.0 |
| Re:Avaritia IO | MERGE | ~1 779 стр. Java | MIT |

## Средние — 18

| Мод | Статус | Размер | Помехи/плюсы |
|---|---|---|---|
| Ars Additions | WAIT | 168 .java | LGPL-3.0 |
| The Hordes | PORT | 168 .java | миксинов: 1 |
| Ars Technica | WAIT | 171 .java | GPL-3.0 |
| Modern Dynamics | WAIT | 180 .java | upstream-ветка `26.1`; LGPL-3.0 |
| Superb Warfare | WAIT | 196 .java | миксинов: 2; Kotlin |
| Evolved Mekanism Extras | PORT | 202 .java | — |
| Palette Swap for MineColonies | PORT | 222 .java | миксинов: 4; наш форк уже есть |
| Structurize | REBASE | 223 .java | миксинов: 0; наш форк уже есть |
| VulkanMod | WAIT | 230 .java | миксинов: 1 |
| Advanced Peripherals | PORT | 250 .java | Apache-2.0 |
| Farmer's Delight | REBASE | 250 .java | upstream-ветка `26.1`; MIT |
| DynamiDucts | WAIT | 269 .java | MIT |
| Oh The Biomes We've Gone | WAIT | 275 .java | upstream-ветка `26.1.2-Update`, `26.1.2-WIP` |
| Extended Industrialization | PORT | 289 .java | миксинов: 1 |
| Brandon's Core | PORT | 300 .java | — |
| Mekanism Extras | PORT | 315 .java | MIT |
| CodeChickenLib | PORT | 319 .java | LGPL-2.1 |
| Occult Delight | MERGE | ~30 501 стр. Java | MIT |

## Тяжёлые — 9

| Мод | Статус | Размер | Помехи/плюсы |
|---|---|---|---|
| Industrial Foregoing | WAIT | 450 .java | MIT |
| Draconic Evolution | PORT | 457 .java | — |
| Collapsible Groups | PORT | 638 .java | upstream-ветка `26.1.2`; MIT |
| Iron's Spells 'n Spellbooks | WAIT | 997 .java | миксинов: 1 |
| Botania | WAIT | 1134 .java | — |
| OpenComputers: Modernized | WAIT | 1202 .java | MIT |
| Ars Nouveau | WAIT | 1480 .java | миксинов: 1 |
| Not Enough Glyphs | WAIT | ~61 929 стр. Java | — |
| TaCZ Addon | PORT | ~280 556 стр. Java | GPL-3.0 |

## Не удалось измерить — 3

| Мод | Статус | Размер | Помехи/плюсы |
|---|---|---|---|
| Evolved Mekanism | PORT | размер неизвестен | — |
| Farmer's Cutting: Oh The Biomes We've Gone | MERGE | размер неизвестен | — |
| Farmer's Cutting: Regions Unexplored | MERGE | размер неизвестен | — |

## Официальная сборка 26.1.2 уже найдена (порт не нужен)

| Мод | Было | Стало | Сборка |
|---|---|---|---|
| Ender IO | REBASE | REBASE | Modrinth `v9.0.6-alpha` (2026-09-07) |
| Just Enough Filters | PORT | USE_READY | Modrinth `3.2.1+neoforge-26.1.2` (2026-09-20) |
| Silent Gear | PORT | **QA** | Modrinth `4.2.3` (2026-08-26); CurseForge `4.2.3 for NeoForge 26.1.2` (2026-08-26) — но сборка JEI-only, остаёмся на своём `fleet 4.2.3-fleet.1` с EMI-плагином |
| Smithing Template Viewer | PORT | USE_READY | Modrinth `26.1.2-1.1.0` (2026-07-10) |

## QA-моды, у которых уже есть официальная 26.1.2 (кандидаты QA→USE)

| Мод | Сборка |
|---|---|
| Advanced Loot Info | Modrinth `26.1.2-2.5.0` (2026-10-16) |
| AE2WTLib (AE2 Wireless Terminals) | Modrinth `26.1.2-beta` (2026-10-12) |
| Silent Gear | Modrinth `4.2.3` (2026-08-26); CurseForge `4.2.3 for NeoForge 26.1.2` (2026-08-26) |
| MapFrontiers | Modrinth `26.1.2-3.0.0-beta.13-neoforge` (2026-09-24) |
| Lithium | Modrinth `mc26.1.2-0.24.7-neoforge` (2026-07-29) |
| Optimized Block Entities (OBE) | Modrinth `1.2.0` (2026-10-28) |
| Particle Core | Modrinth `0.3.2+26.1+neoforge` (2026-05-23) |
| Signs Faster | Modrinth `1.0.3` (2026-07-29) |
| Fast Paintings | Modrinth `26.1.2-1.4.0` (2026-08-30) |
| FerriteCore | Modrinth `9.0.0-neoforge` (2026-03-24) |
| ModernFix | Modrinth `5.27.26+mc26.1.2` (2026-11-04) |
| ImmediatelyFast | Modrinth `1.15.3+26.1-neoforge` (2026-06-30) |
| More Culling | Modrinth `1.7.4` (2026-11-01) |
| C2ME | Modrinth `0.4.0-alpha.0.100+26.1.2` (2026-10-03) |
| ServerCore | Modrinth `1.5.19+26.1.2` (2026-06-24) |
| FastSuite | Modrinth `26.1.2-7.0.0` (2026-06-17) |
| FastWorkbench | Modrinth `26.1.2-10.0.0` (2026-06-17) |
| FastFurnace | Modrinth `26.1.2-10.0.0` (2026-06-17) |
| Clumps | Modrinth `26.1.2.1` (2026-04-11) |
| Alternate Current | Modrinth `neoforge-mc26.1-1.9.0` (2026-04-04) |
| ScalableLux | Modrinth `0.3.0-alpha.0.18+26.1.2` (2026-07-10) |
| C2ME OpenCL | Modrinth `0.4.0-alpha.0.100+26.1.2` (2026-10-03) |
| AI Improvements | Modrinth `0.5.4` (2026-04-05) |
| Carbonfast | Modrinth `0.1.0-26.1.2` (2026-05-26) |
| Ksyxis | Modrinth `1.4.6` (2026-10-08) |
| ThermaDucts | Modrinth `1.0.2` (2026-10-10) |

_Собрано из Modrinth API (live) и CurseForge API (`/v1/mods/{id}/files`, ключ без права `/mods/search`) 2026-11-04; данные — `check.json`, `cf_check.json` в `.port-tools/qa-out/audit-2026-11-04/`._

---

## Наши начала — состояние на 04.11.2026

> **Границы раздела.** Это аналитический разбор, а не изменение плана: `STATUS.md`,
> `data/mods.yaml`, `data/availability.json` и доска Projects в этом разделе **не менялись**.
> Сырые значения взяты из `.port-tools/qa-out/audit-2026-11-04/started.json` и
> `complexity.json` и сохранены как есть; все отклонения от них вынесены в §7
> «Проблемы и корректировки» и помечены ⚠.

### 1. Сверка чисел: FOCUS = 73 → 70

| Показатель | Значение | Источник |
|---|---|---|
| FOCUS на момент построения рейтинга | **73** = PORT 25 + REBASE 5 + MERGE 23 + WAIT 20 | `focus_map.json` (снят до правок) |
| FOCUS на сейчас | **70** = PORT 22 + REBASE 5 + MERGE 23 + WAIT 20 | текущий `data/mods.yaml` |
| начато | **22** | `started.json` |
| не начато | **48** | `started.json` |

**Расхождение 73 → 70 = ровно 3 записи** — это моды, чей статус изменился сегодня же,
во время подготовки этого документа (до снятия `started.json` они считались FOCUS):

| Мод | Было | Стало | Причина |
|---|---|---|---|
| Smithing Template Viewer | PORT | USE_READY | официальная Modrinth `26.1.2-1.1.0` |
| Just Enough Filters | PORT | USE_READY | официальная Modrinth `3.2.1+neoforge-26.1.2` |
| Silent Gear | PORT | QA | официальная `4.2.3` есть, но JEI-only → наш `fleet 4.2.3-fleet.1` |

Полное разложение:

```
73 (FOCUS на момент рейтинга)
 └─ 70 (FOCUS сейчас) + 3 (вышли сменой статуса)

70 = 22 начато + 48 не начато
 22 = 16 кандидатов рейтинга (EASY 8 · MEDIUM 6 · HARD 2) + 6 собственных (Colonial*)
 48 = 38 кандидатов рейтинга (EASY 16 · MEDIUM 12 · HARD 7 · UNKNOWN 3)
    + 9 собственных (не начаты) + 1 HAVE_2612 (Ender IO)

54 кандидата рейтинга = EASY 24 + MEDIUM 18 + HARD 9 + UNKNOWN 3
  из них начато 16, не начато 38
```

**Исключённые категории (в FOCUS не входят и в цифры выше не попадают):**

- **Create-экосистема — 34 записи `BLOCKED_DEPS`** (решение владельца: ждём сборки 26.1.2 Create,
  ИИ-порт запрещён лицензией) — исключена и из синка, и из рейтинга;
- **Character & Wardrobe и `character-wardrobe-donors/*`** — исключены владельцем из плана;
- **`HAVE_2612` — 4 мода** с официальной сборкой 26.1.2 (Silent Gear, Just Enough Filters,
  Smithing Template Viewer, Ender IO): 3 вышли из FOCUS сегодня, Ender IO остался REBASE;
- **`OUR` — 15 собственных модов** (source = «наш»): порту не подлежат, из них 6 начаты
  (Colonial*), 9 не начаты (Pack Compendium, Beheading, Compact Industry, Modpack Guide,
  GGTU, TFMG↔Mekanism, Modpack Performance Core/Bootstrap, Archaeology bridge);
- **статусы вне FOCUS** — QA 75, USE_READY 82, REF 22, OPTIONAL 9, SKIP 9,
  BLOCKED_LICENSE 9, BLOCKED_DEPS 34 (вкл. Create), USE_OURS 2, DONE 1: это уже пройденные
  или осознанно отложенные позиции, в «начато вне FOCUS» их **68**.

### 2. Фактически начатые исходники — 7 деревьев (+1 worktree)

Значения взяты из `started.json` без правок.

| Мод | Статус | Тир | Ветка | HEAD | dirty | снапшот | `.java` |
|---|---|---|---|---|---|---|---|
| BlockUI | REBASE | EASY | `work/26.1.2` | 2026-10-16 | 1 | ✓ | 109 |
| Multi-Piston | REBASE | EASY | `port/26.1` | 2026-10-16 | 4 | ✓ | 12 |
| JadeColonies | MERGE | EASY | `port/26.1.2` | 2026-10-16 | 1 | ✓ | 11 |
| MineColonies Jade Crops | MERGE | EASY | `main` | 2026-10-16 | 1 | ✓ | 11 |
| ColonyLink | PORT | EASY | `port/26.1.2` | 2026-10-28 | 0 | ✓ | 87 |
| Structurize | REBASE | MEDIUM | `version/26.1.2---port` | 2026-10-28 | 4 | ✓ | 223 |
| Palette Swap for MineColonies | PORT | MEDIUM | `port/26.1.2` (в `colonial-addons/minecolonies-tfc`) | 2026-10-16 | 11 | ✓ | 222 |

- **Multi-Piston** собран в этой сессии: `compileJava` OK на fi-фарме (04.11).
- **ColonyLink** — инфраструктурный порт готов и зелёный (см. §4.3), ждёт игрокского GUI-QA.
- **⚠ Advanced Peripherals** фактически тоже начат, но в `started.json` числится «не начат»
  (нет ни `our_fork` в watchlist, ни поля `fork`) — см. §4.1 и §7.

### 3. Созданные форки без портирования — 9 + 2 исключения

Форк есть на GitHub, порт-ветки/работы нет (проверено `gh api repos/.../branches`):

| Мод | Тир | Веток в форке | Порт-ветки |
|---|---|---|---|
| Industrialization Overdrive | EASY (52 .java) | 1 | нет |
| Yet Another Industrialization | EASY (22 .java) | 2 | нет |
| Chaotic Energy Crystal | EASY (~3 414 стр.) | 2 | нет |
| Extended Industrialization | MEDIUM (289 .java) | 3 | нет |
| CodeChickenLib | MEDIUM (319 .java) | 14 | только старый `1.14.x-backport` |
| Brandon's Core | MEDIUM (300 .java) | 14 | нет |
| Draconic Evolution | HARD (457 .java) | 13 | нет |
| TaCZ Addon | HARD | 2 | только `1.21.1-NeoForge` (не 26.x) |
| ColonialSuite | — | **0** | пустой форк на 6 карточек roadmap (§7) |

**Исключения (форк есть, но порт уже начат):**

- **Farmer's Delight** — в форке уже лежит ветка **`26.1`** → это начало REBASE, а не пустой форк (§7);
- **Advanced Peripherals** — работа идёт в локальном дереве `/root/home/forks/advanced-peripherals`,
  ветка `neoforge-26.1.2` (§4.1, §7).

### 4. QA-порты

#### 4.1 Advanced Peripherals — последние результаты (03–04.11.2026)

Сырые факты (статус в roadmap: `PORT`, plan `OPTIONAL`, notes «candidate», поле `fork` пустое):

- **Дерево**: `/root/home/forks/advanced-peripherals`, ветка `neoforge-26.1.2`,
  HEAD `cc43bb91`, dirty = 1 (untracked `.build-qa/`); копия той же ревизии —
  `/root/home/agent-work/go-ports-20261103/advanced-peripherals/ap-port-2612`.
- **Компиляция**: green на NeoForge 26.1.2.122 / Java 25 (`c3e309c7`).
- **JAR**: `AdvancedPeripherals-26.1.2-0.7.62b.jar` (874 626 байт, собран 04.11 16:14)
  + sources-jar; по HANDOFF sha256 `fa8b3137…`.
- **Функциональный QA**: «Registration/codec fixes verified on live CC runtime: deferred register,
  creative flats, mods.toml; **stage C+D QA all-PASS on CC 1.120.0 + AE2 26.1.12 (incl. ME round-trip)**».
- **Прогон изолированного сервера** `qa-out/audit-2026-11-03/qa-ap2612`:
  `summary.txt` → `ap2612: STARTED saved=no errors=6`; сервер дошёл до `Done (30.893s)`.
  Из6 ошибок: `java.lang.IllegalArgumentException: Unknown item: multipiston:multipistonblock`
  (реальная — рецепт ссылается на отсутствующий в этом прогоне блок) и шум QA-окружения
  (`server.properties` отсутствует, стектрейсы этого же исключения).
  **`saved=no` → корректная остановка с сохранением мира не подтверждена.**

**Незавершённые игровые проверки (walk-forward checklist из HANDOFF):**

- functional ME crafting: кодирование паттерна через GUI + `getCraftingCPUs/isCraftable/craftItem`
  (требует клиента или отдельного CPU-блока);
- memory-card binding `inventory_manager` — только в сессии реального игрока;
- mining peripheries — отключены (stage A), нужен реш по re-enable + отдельный QA-лейаут;
- RS bridge live peripheral — нужна живая RS-сеть на QA-сервере;
- Mekanism radiation path — нужен артефакт Mekanism на QA-сервере;
- colony integrator — MineColonies с fleet-версиями, колониальная поверхность периферии
  на AI-сервере не проверялась.

#### 4.2 Palette Swap for MineColonies — последние результаты (03.11.2026)

Сырые факты (статус `PORT`, дерево `colonial-addons/minecolonies-tfc`, dirty = 11):

- **Рабочая копия сессии**: worktree `/root/home/agent-work/go-ports-20261103/palette-swap`,
  HEAD `aa3ee8d`, **clean (0 правок)** — то есть работа закоммичена в этой копии, а не в исходном дереве.
- **Сборка**: `qa-out/neo122-minecolonies-tfc.log` → **`BUILD SUCCESSFUL in 1m 14s`,
  `GRADLE-EXIT=0`** (субпроект `:replacements`, 16 задач).
- **Клиент-серверный QA** (`palette-swap/CLIENT-SERVER-QA.md`, fi-фарм): **23 PASS / 6 MANUAL_QA_REQUIRED**

| Стадия | PASS | MANUAL |
|---|---|---|
| S1 standalone boot (Structurize only) | 5 | — |
| S2 colony boot (MineColonies + DOM + BlockUI + multipiston) | 4 (`errors=0`, `saved=yes`, `Palette Swap 26.1.2-0.5.72`) | — |
| S3 правила + малформат + `/reload` (49 правил, 11 пресетов) | 4 | — |
| S4 рестарт мира, персистентность правил | 4 | — |
| C1 клиент в колониальном мире (XVFB, EMI) | 4 | 1 |
| C2 standalone-клиент | 2 | — |

**Незавершённые игровые проверки (6 MANUAL_QA_REQUIRED):**

1. правило-синк до клиента, подключённого к **выделенному** серверу (нужен two-process прогон —
   в single payload путь не упражнялся);
2. build-wand GUI: выбор по позициям → превью → паритет размещения (нужен игрок с мышью);
3. построение-специфичные правки палитры через Build GUI + персистентность в NBT после перелогина;
4. эквивалентность материалов builder-AI end-to-end (нет headless-команды в портированном MineColonies);
5. визуальная раскладка окон Replace/Presets;
6. (см. §4.1 по составу — все перечисленные интерактивные пункты покрыты только код-аудитом).

**Внешний дефект, передан владельцам DOM/MineColonies** (Palette Swap не затронут): рэковые модели
MineColonies объявляют `"loader": "domum_ornamentum:materially_textured"`, а в клиенте FML 11.0
`EventBusSubscriber` больше не несёт атрибут `bus`, поэтому `MateriallyTexturedModelLoader` не
регистрируется.

#### 4.3 Прочие QA-порты вне FOCUS

Вне списка портов начато и доведено до QA/USE **68** позиций (из них QA — основная масса):
MineColonies, AE2-стек, EMI/SEMI/EMI Compendium, Domum, Silent Gear, MEGA Cells,
Greenhouse Gardener, Pathfinding Edition, Regrowth, Stxck, Polymorph, Fast-набор,
Optimization Compendium, Advanced Loot Info, In Control, ColorTooltips, Confluence Magic Lib,
Replay Mod и др. (полный список — в `started.json`, поле `status` ∉ FOCUS).

**ColonyLink** (в FOCUS, начат): `agent-work/go-ports-20261103/HANDOFF.md` — инфраструктурный порт
и базовая интеграция завершены и зелёные: `compileJava` ✅, `assemble` ✅, boot-smoke ×2 ✅
(0 ERROR/FATAL), `runGameTestServer` ✅ «All 5 required tests passed», JAR
`colonylink-1.7.0-26.1.2.jar`; **player-GUI QA staged** — остался ручной прогон.

### 5. Ещё не начатые — 48

**38 кандидатов рейтинга** (сырые тиры из `complexity.json`):

| Тир | Кол-во | Моды |
|---|---|---|
| EASY | 16 | Ocean's Delight, MekanismDelight, MI Sound Addon, End's Delight, Ars Elemental, Ars Nouveau's Flavors & Delight, Applied Botanics, EasyColony, Expanded Delight, Avaritia's Delight, MI Tweaks, Starbuncle Mania, Voxy, Ae2EmiQuickFill, Re:Avaritia IO, Farmer's Delight × MineColonies Compat |
| MEDIUM | 12 | The Hordes, Ars Additions, Ars Technica, Modern Dynamics, Superb Warfare, Evolved Mekanism Extras, VulkanMod, DynamiDucts, Oh The Biomes We've Gone, Mekanism Extras, Occult Delight, Advanced Peripherals ⚠ (фактически начат — §4.1) |
| HARD | 7 | Industrial Foregoing, Collapsible Groups, Iron's Spells 'n Spellbooks, Botania, OpenComputers: Modernized, Ars Nouveau, Not Enough Glyphs |
| UNKNOWN | 3 | Evolved Mekanism (не GitHub), Farmer's Cutting ×2 (репозиторий не индексируется) |

**10 не-кандидатов**: 9 собственных модов + Ender IO (HAVE_2612, остаётся REBASE).

### 6. Таблица приоритетов

Порядок: **завершение EASY → небольшие MERGE → REBASE с готовой веткой → MEDIUM → HARD.**

#### P1. Завершение EASY (уже начато — довести до USE_READY)

| Мод | Тип работы | Блокирующие зависимости | Следующий шаг |
|---|---|---|---|
| Multi-Piston | REBASE, завершение | нет | `compileJava` уже зелёный (04.11) → собрать jar, `publishToMavenLocal` (`multipiston:0.0.1-26.1.2` ждут warehouseWorkshop/mctradepost), затем `qa_server.sh` |
| BlockUI | REBASE, завершение | нет | `compileJava` на fi → `qa_server.sh` → USE_READY (dirty=1: закоммичить/откатить 1 файл) |
| ColonyLink | PORT → QA | MineColonies (есть в mavenLocal) | выполнить **staged player-GUI QA** из HANDOFF (§4.3) → USE_READY |
| JadeColonies | MERGE в Compendium | MineColonies, Jade | `compileJava` → влить модуль в EMI/Colonial Compendium → QA |
| MineColonies Jade Crops | MERGE в Compendium | MineColonies, Jade | то же; dirty=1 — сверить перед влитием |
| Advanced Peripherals ⚠ | PORT → QA (уже в QA) | CC:Tweaked, AE2; опц. RS/Mekanism | закрыть `saved=no` и ошибку `multipiston:multipistonblock` в `qa-ap2612`, затем пройти checklist §4.1 (ME crafting, memory-card) |
| Industrialization Overdrive | EASY, старт с нуля | MI (в паке есть) | создать дерево и ветку `port/26.1.2`, первый `compileJava` (52 .java) |
| Yet Another Industrialization | EASY, старт с нуля | нет | то же (22 .java) |
| Chaotic Energy Crystal | EASY, старт с нуля | Mekanism (в паке) | то же; лицензия MIT |

#### P2. Небольшие MERGE (поглощаются нашим Compendium)

| Мод | Тип работы | Блокирующие зависимости | Следующий шаг |
|---|---|---|---|
| Ocean's Delight | MERGE, 16 .java | **Farmer's Delight** (см. P3) | сначала P3, затем модуль Compendium |
| End's Delight | MERGE, 37 .java | Ender IO (наш порт есть) | добавить модуль, `compileJava` |
| MekanismDelight | MERGE, 28 .java | Mekanism (в паке) | добавить модуль, `compileJava` |
| MI Sound Addon | MERGE, 32 .java | Modern Industrialization (в паке) | добавить модуль, `compileJava` |
| Expanded Delight | MERGE, 85 .java | Farmer's Delight (P3) | после P3 |
| Avaritia's Delight | MERGE, 89 .java | Avaritia (нет в паке) | решить, берём ли Avaritia; лицензия MIT |
| Re:Avaritia IO | MERGE, ~1 779 стр. | Avaritia (нет в паке) | то же |
| Farmer's Delight × MineColonies Compat | MERGE, ~12 816 стр. | Farmer's Delight (P3), MineColonies | после P3; **GPL-3.0** — проверить |
| MI Tweaks | MERGE, 89 .java, 1 миксин | Modern Industrialization | добавить модуль |
| JadeColonies / MC Jade Crops | MERGE | — | уже в P1 |

#### P3. REBASE с готовой веткой (дешевле, чем размер кода намекает)

| Мод | Тип работы | Блокирующие зависимости | Следующий шаг |
|---|---|---|---|
| **Farmer's Delight** | REBASE — у форка уже ветка `26.1` | нет (MIT) | вытащить `26.1` в локальное дерево → `merge3` → `compileJava`; **открывает P2-аддоны** |
| **Modern Dynamics** | REBASE — upstream ветка `26.1` | нет (LGPL-3.0) | добавить зеркало в watcher + форк, статус WAIT→REBASE (по правилу README) |
| **Oh The Biomes We've Gone** | REBASE — upstream `26.1.2-Update` / `26.1.2-WIP` | Biomes O' Plenty/другие биом-моды | сначала проверить, WIP ли ветка; если да — WAIT |
| Collapsible Groups | REBASE-кандидат, но тир HARD | EMI (в паке) | ветка `26.1.2` есть → перейти в P5 как REBASE, а не PORT |

#### P4. MEDIUM

| Мод | Тип работы | Блокирующие зависимости | Следующий шаг |
|---|---|---|---|
| Structurize | REBASE, начат (dirty=4) | MineColonies | добить конфликты, `compileJava`, QA |
| Palette Swap | PORT, начат (§4.2) | Structurize, MineColonies, DOM | закрыть 6 MANUAL-пунктов QA (two-process прогон — первый из них) |
| Extended Industrialization | PORT, форк без работы (289 .java) | Modern Industrialization | создать дерево, ветку `port/26.1.2`, первый `compileJava` |
| Farmer's Delight | REBASE (P3), форк с веткой `26.1` | нет | см. P3 |
| The Hordes | PORT, 168 .java, 1 миксин | The Hordes сам + его аддоны | дерево + ветка, оценка миксинов |
| Mekanism Extras | PORT, 315 .java | Mekanism (в паке) | дерево + ветка |
| Evolved Mekanism Extras | PORT, 202 .java | Mekanism | то же; уточнить вендора (см. UNKNOWN: `git-em.iglee.fr` у Evolved Mekanism) |
| Advanced Peripherals | уже в QA | CC:Tweaked, AE2 | см. P1 |
| Occult Delight | MERGE, ~30 501 стр. | Occultism (нет в паке) | решить по Occultism |
| Ars Additions / Ars Technica | WAIT, 168/171 .java | **Ars Nouveau (HARD, P5)** | не начинать до Ars Nouveau |
| Superb Warfare | WAIT, 196 .java, Kotlin | флит без Kotlin (политика) | проверить, возможен ли порт без Kotlin |
| VulkanMod | WAIT, 230 .java | конфликтует с профилем графики | ждём решения по графическому стеку |
| DynamiDucts | WAIT, 269 .java | Mekanism/Thermal-направление | ждём решения по направлению |
| Brandon's Core / CodeChickenLib | PORT, форки без работы | **друг для друга**: CC-lib → Brandon's Core → Draconic Evolution | начинать цепочкой CC-lib → Brandon's Core |

#### P5. HARD (последними)

| Мод | Тип работы | Блокирующие зависимости | Следующий шаг |
|---|---|---|---|
| Ars Nouveau | PORT, 1480 .java | сам — блокирует Ars Additions/Elemental/Technica, Not Enough Glyphs, Starbuncle Mania | отдельный проект с планом; до него Ars-ветка WAIT не двигается |
| OpenComputers: Modernized | PORT, 1202 .java | CC-экосистема (Advanced Peripherals уже в QA) | оценить альтернативу: не портить, если CC:Tweaked покрывает нужды |
| Botania | PORT, 1134 .java | нет | отдельный проект |
| Iron's Spells 'n Spellbooks | WAIT, 997 .java | магическое направление | ждём решения по направлению |
| Industrial Foregoing | WAIT, 450 .java | Mekanism/индустриальное направление | ждём решения по направлению |
| Draconic Evolution | PORT, 457 .java, форк пустой | **Brandon's Core → CodeChickenLib** | начинать только после CC-lib и Brandon's Core |
| TaCZ Addon | PORT, форк с веткой `1.21.1-NeoForge` | TaCZ (боевой мод) | оценить, нужен ли в паке; GPL-3.0 |
| Not Enough Glyphs | WAIT, ~61 929 стр. | **Ars Nouveau (P5)** | после Ars Nouveau |
| Collapsible Groups | REBASE (ветка `26.1.2`), 638 .java | EMI | вытащить ветку → синк |

### 7. Проблемы и корректировки

> Здесь — **только отклонения** от сырых значений `started.json` / `complexity.json`.
> Сами файлы не редактировались.

⚠ **1. Advanced Peripherals классифицирован как «не начат» — это неверно.**
В `started.json` у мода `started=false` (в watchlist нет `our_fork`, поле `fork` в mods.yaml пустое),
тир MEDIUM, «не начато». Фактически: дерево `/root/home/forks/advanced-peripherals`
(`neoforge-26.1.2`, `cc43bb91`), JAR собран, стадии C+D QA — all-PASS, серверный прогон
`qa-ap2612` — `Done (30.893s)`, но `saved=no errors=6` (§4.1).
**Корректировка: переносится из «не начато» в «начато, в QA» → не начато 48→47, начато 22→23.**
В `data/mods.yaml` статус НЕ менялся (по условию раздела) — расхождение зафиксировано здесь.

⚠ **2. Farmer's Delight — некорректная классификация.**
В рейтинге: тир MEDIUM, в §3 попадает в «созданный форк без портирования» (по `started.json`:
`started=true` из-за поля `fork`, локального дерева нет). Фактически в форке есть ветка **`26.1`** →
это **начатый REBASE**, а не пустой форк, и вход дешевле, чем MEDIUM-размер кода (250 .java) намекает.
**Корректировка: тип работы = REBASE (ветка есть), приоритет P3; тир остаётся MEDIUM (сырое значение).**

⚠ **3. ColonialSuite: 6 карточек → 1 пустой форк.**
`Colonial AI & Performance`, `Colonial Borders`, `Colonial Computers`, `Colonial Construction`,
`Colonial Logistics`, `ColonialSuite` — все шесть ссылаются на `MehanikTMYT/ColonialSuite`,
в котором **0 веток**. Из-за этого «начато» раздуто на 6 единиц при нулевой работе.
**Корректировка: считать 1 позицией; рекомендация владельцу — объединить карточки в одну
или дать форку ветку.** В цифрах раздела 6 Colonial* остаются как сырые 6 (значения не правлены),
но в приоритетах они не представлены.

⚠ **4. Palette Swap: `dirty=11` в исходном дереве ≠ состояние работы.**
В `started.json` — `dirty=11` в `colonial-addons/minecolonies-tfc`. Фактически вся работа
сессии лежит чистым worktree `agent-work/go-ports-20261103/palette-swap` (`aa3ee8d`, 0 правок),
а `dirty=11` — это правки, оставшиеся в исходном дереве (в основном `compat/*`).
**Корректировка: считать источником истины worktree + отчёт CLIENT-SERVER-QA (23 PASS / 6 MANUAL),
исходное дерево перед влитием привести в порядок отдельно.**

### 8. Источники и границы

- Сырые значения сохранены: `started.json` (313 строк: статус, `started`, дерево, ветка, HEAD,
  dirty, снапшот, тир, `.java`, миксины) и `complexity.json` (54 кандидата: `kind`, `tier`,
  `java`, `java_loc`, `mixins`, `branch26`, `via`) —
  `/root/home/forks/.port-tools/qa-out/audit-2026-11-04/`.
- Источники истины **не менялись**: `STATUS.md`, `data/mods.yaml`, `data/availability.json`,
  `data/curseforge-ids.json`, доска Projects.
- Факты по QA — из `agent-work/go-ports-20261103/` (HANDOFF/PORT-REPORT/CLIENT-SERVER-QA)
  и `qa-out/audit-2026-11-03/qa-ap2612/`.
- Тиринг меряет объём кода и миксины, **не** дистанцию до API 26.1.2; готовая 26.x-ветка
  апстрима снижает трудозатраты независимо от тира (см. P3).
