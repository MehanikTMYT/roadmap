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
