# Свежие коммиты оригиналов (15–16 октября 2026)

Источники: `mod-upstream-watch` (32 прогона с 2026-10-15 07:00) + `git fetch` всех форков.

## Перенесено
| Проект | Upstream | Что | Коммит в форке |
|---|---|---|---|
| ColonyPathingEdition | 1.21.1 `08944b57` | null `citizenData` в ИИ повара, животные на поводке/под всадником не держатся загоном, повар разгружается раз в 5 действий | `bc383623` (port/26.1.2). Условие загона исправлено: в upstream `!(isLeashed() \|\| getPassengers().isEmpty())` отключало загон для всех животных без всадника |
| AE2WTLib | 26.1 | #385 (Create Mechanical Arm + restock), #386 (магнит в режиме наблюдателя), #388 (панель выбора терминала > 3) | `de95aee8` (fleet/26.1.2); jar 26.1.1-beta.fleet, AE Compendium пересобран (`ee94e25`) |
| Polymorph+ | 26.1.2 | 1.4.0 | уже было в дереве и в AE Compendium; слияние фиксирует историю |
| ModUpdater (своё) | — | SideSorter вместо Mods Optimizer | `3ea4392` |

## Уже есть в порте
Modern Industrialization #1403 (полный инвентарь) и #1409 (самовставка whitelisted-труб) — перенесены на transfer API
раньше; Trade Post (Ocean Performance, бинарник) — синхронизация 2026-10-16.

## Не требуется
MI #1412 (KubeJS — совместимость в порте отключена), #1404/#1414 (подсветка мультиблока — отложена в client_disabled),
Ponder `48800ff` (только сборка), CustomPlayerModels/Curios (доноры), AdvancedLootInfo (ветка 26.1.2 без изменений),
Polymorph+/SEMI/Particle Core 26.2–26.3, Superb Warfare, NeoVitae, Mekanism, Ender IO и прочие вне сборки.

## Прочее
- `mod-upstream-watch` починен и дополнен (2026-10-16): ProgressiveStages выключен (EnVisione/ProgressiveStages — 404, лицензия ARR,
  зеркало сохранено); 10 записей `UNKNOWN` получили источник из Modrinth (Entity Culling, Artifacts, Slice & Dice, Power Loader,
  Integrated Farming, GachaAddiction, Seamless Ores, Recreative, JEI WorldGen …); добавлено 52 репозитория (все деревья
  форков без наблюдения + источники Optimization 2.1: ModernFix, FerriteCore, ServerCore, Clumps, Alternate Current,
  ImmediatelyFast, OBE, Sodium, Iris, DH, Async, Voxy, VulkanMod), новая группа CLIENT; 160 записей, прогон GLOBAL SUCCESS.
- Все деревья форков запушены в GitHub MehanikTMYT (ARR/без лицензии — private: CharacterAndWardrobe, JourneyMap-API,
  ColorTooltips, lootbundles; новые ModUpdater, Optimization-Compendium, recipebench — private).
