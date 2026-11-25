# Русская локализация

Цель — вся сборка на русском. Инструменты:

- `scripts/lang_audit.py ROOT...` — покрытие `ru_ru` против `en_us` по каждому namespace (объединяет datagen- и
  ручные lang-папки), строки, оставшиеся английскими, и расхождения подстановок `%s/%d/%1$s` (ломают строку).
  `--missing-dir` выгружает недостающие строки для перевода.
- `scripts/lang_import.py REPO NS --modrinth|--curseforge SLUG` — берёт официальный перевод сообщества из
  опубликованного JAR (часть модов, например MineColonies, держит переводы в Crowdin и кладёт их только в релиз).
- `scripts/lang_apply.py REPO NS FILE.json` — вливает ручной перевод, отбраковывая строки с несовпадающими подстановками.

Правила: имена собственные модов (Create, Applied Energistics 2, Structurize…) не переводятся; термины берутся из уже
существующего перевода мода и связанных модов (AE2 → AdvancedAE/Expanded AE, MineColonies → аддоны колонии).

## Наши форки — состояние на 2026-10-03

Источник перевода: MineColonies — официальный Crowdin из релиза 1.21.1 (3900 строк) + ручной; остальное — ручной перевод
(~1000 строк: ColonyPathingEdition, MineColonies Compatibility, Building Gadgets 2, BuildServerActions, AdvancedAE,
Expanded AE, ConstructionSticks, colony4cc, Palette Swap, EMI, Create, AE2, Regions Unexplored). Исправлены сломанные
подстановки в AE2 (`%с` кириллицей, лишний `%2$d`). Оставшиеся «= английскому» — имена собственные; `firmavanilla`/`mctfc`
не переводились (TFC-часть, SKIP).

| Репозиторий | Namespace | Ключей en | Нет в ru | = английскому | Сломан формат | Покрытие |
|---|---|---|---|---|---|---|
| MineColonies | minecolonies | 3904 | 0 | 4 | 0 | 100% |
| Structurize | structurize | 236 | 0 | 2 | 0 | 99% |
| BlockUI | blockui | 8 | 0 | 0 | 0 | 100% |
| Domum-Ornamentum | domum_ornamentum | 212 | 0 | 0 | 0 | 100% |
| Piston-Unlimited | multipiston | 13 | 0 | 0 | 0 | 100% |
| Regrowth | regrowth | 8 | 0 | 0 | 0 | 100% |
| RegionsUnexplored | regions_unexplored | 967 | 0 | 1 | 0 | 100% |
| EMI | emi | 815 | 0 | 3 | 0 | 100% |
| EMI-Compendium | emi_compendium | 15 | 0 | 0 | 0 | 100% |
| ColonyPathingEdition | colonypathingedition | 211 | 0 | 0 | 0 | 100% |
| create-26.1.2 | create | 3640 | 8 | 5 | 1 | 100% |
| expandedae-26.1.2 | expandedae | 71 | 0 | 2 | 0 | 97% |
| mctradepost-retro | mctradepost | 824 | 0 | 1 | 0 | 100% |
| warehouseWorkshop | warehouseworkshop | 46 | 0 | 0 | 0 | 100% |
| BuildServerActions | buildserveractions | 84 | 0 | 1 | 0 | 99% |
| MineColonies-Jade-crops | mcjadecrops | 5 | 0 | 0 | 0 | 100% |
| MineColonies_Compatibility | minecolonies_compatibility | 169 | 0 | 1 | 0 | 99% |
| colony4cc | colony4cc | 32 | 0 | 0 | 0 | 100% |
| greenhousegardener | greenhousegardener | 160 | 0 | 0 | 0 | 100% |
| jadecolonies | jadecolonies | 12 | 0 | 0 | 0 | 100% |
| minecolonies-tfc | firmavanilla | 410 | 410 | 0 | 0 | 0% |
| minecolonies-tfc | mctfc | 97 | 97 | 0 | 0 | 0% |
| minecolonies-tfc | structurizereplacements | 39 | 0 | 0 | 0 | 100% |
| Applied-Construction-Sticks | appliedsticks | 2 | 0 | 0 | 0 | 100% |
| GadgetsmeNetwork | gadgetsme_network | 2 | 0 | 0 | 0 | 100% |
| Applied-Energistics-2 | ae2 | 1224 | 1 | 3 | 0 | 100% |
| BuildingGadgets2 | buildinggadgets2 | 112 | 0 | 1 | 0 | 99% |
| ConstructionSticks | constructionstick | 142 | 0 | 0 | 0 | 100% |
| polymorph | polymorph | 3 | 0 | 0 | 0 | 100% |
| AdvancedAE | advanced_ae | 245 | 0 | 2 | 0 | 99% |
| expandedae | expandedae | 71 | 0 | 2 | 0 | 97% |

Актуальная политика сборки: `ru_ru` поставляется непосредственно в JAR собственных портов. Общий ресурспак «Modpack RU» не планируется. Для чужого мода без собственного порта сначала проверяем встроенный перевод и возможность легального исправления в исходном проекте.

## Свежий аудит активных портов (2026-10-28, NL)

`python3 scripts/lang_audit.py <деревья> --missing-dir DIR` по 42 namespaces активных портов
(выгрузка: `lang-audit-full-20261028.txt`, missing-JSON в `/root/home/agent-work/lang-ru-20261028/missing/`).

Импорт официальных релизов (`lang_import.py --modrinth`): modern-industrialization 2.5.11
(1.21.1) — **взято 78**; Silent Gear 4.2.3 (26.1.2) — 0 (ключи нашего форка не пересекаются
с релизными); Hordes/UEI/GachaAddiction/Treasure-Bags/Mekanism 10.7.19 — в релизах ru нет либо
ключи новее официальной RU. Основная часть переведена вручную.

## Итог ручного перевода (2026-10-28, NL): 21 089 ключей, 0 пропущенных

Полностью закрыты (namespace: было → стало):

| Дерево | Namespace | Было | Ключей |
|---|---|---|---|
| mekanism-stack/Mekanism | mekanism | 1289 пропусков (59%) | 3161 — 100% |
| mekanism-stack/Mekanism | mekanismtools / additions / generators | 477/145/149 | 800/472/370 — 100% |
| mi-stack/Modern-Industrialization | modern_industrialization | 353 (77%) | 1861 — 100% (315 мигрировано tag.c→tag.item.c) |
| silent-stack/Silent-Gear | silentgear | 582 (51%) | 1200 — 100% (+3 сломанных формата исправлены) |
| silent-stack/SilentLib | silentlib | 5 (0%) | 5 — 100% |
| colonial-addons/minecolonies-tfc | firmavanilla / mctfc | 410+97 (0%) | 410/97 — 100% (TFC-глоссарий) |
| colonial-addons/MineColonies_Tweaks | minecolonies_tweaks | 117 (0%) | 117 — 100% |
| colonial-addons/MineColonies_Compatibility | minecolonies_compatibility | 168 (0%) | 168 — 100% |
| ae-stack/addons/* | megacells, ae2wtlib, ae2wtlib_api, ae2things | 56/20/5/1 | 100% |
| ae-stack/core/* | ae2 (5), buildinggadgets2 (миграция 114) | | 100% |
| colonial-addons/* | mctradepost 53, ae2colonies 24, colonylink 45, colonypathing 15, greenhouse 22, warehouse 1 | | 100% |
| GachaAddiction + gacha-deps | gachaaddiction 64, colortooltips 28, confluence 29, treasurebags 21 | | 100% |
| optimization/* | fastbench 7, moreculling 4, particle_core 29 | | 100% |
| emi-addons/UEI | uei | 46 | 100% |
| The-Hordes | hordes | 5 (+1 сломанный) | 100% |
| worktrees/create-26.1.2 | create | 8 (+1 сломанный) | 100% |
| ponder / flywheel / yai / MineColonies / EMI-Compendium | 2/12/0/6(ранее)/0 | | 100% |

Оставшееся (намеренно):

| Что | Почему |
|---|---|
| emi-addons/AdvancedLootInfo (ali 831, awi 483, alicompat 101, aci 70) | datagen-структура (генерируется кодом из данных) — нужен отдельный заход с разбором источника |
| mekanism-stack/Mekanism-Extras (444 «= англ.») | дерево в работе другого агента — только точечные lang-правки после сверки (N3) |
| mekanism-stack/Mekanism-MoreMachine (201 «= англ.») | то же |
| «= английскому» строки | имена собственные (Mekanism, Create, AE2…), формат-шаблоны (%1$s %2$s) — корректно |

Правила прежние: имена собственные не переводим, плейсхолдеры через lang_apply.py (валидация форматов).

## Названия стилей, папок и схем (2026-10-04)

Структурные паки задают имена в `pack.json` и в именах файлов, поэтому раньше они всегда были английскими. Structurize
(`client/gui/PackNames`) ищет ключи перевода и, если ключа нет, показывает исходное имя:

| Что | Ключ |
|---|---|
| название / описание стиля | `structurize.pack.<стиль>.name` / `.desc` (`lost_mesa_city`) |
| папка, подкатегория | `structurize.pack.folder.<папка>` |
| вариант или схема | `structurize.pack.variant.<имя без цифр>`; `alt` в начале или конце → «… (альт.)» |
| категория окна паков | `structurize.pack.category.<кат>` |

Переводы паков MineColonies лежат в `ru_ru.json` MineColonies: 23 стиля, 145 папок, ~1400 схем. Сторонним пакам
следует добавлять те же ключи в собственный языковой файл пакета, когда это допускает лицензия.
