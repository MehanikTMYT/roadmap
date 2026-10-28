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

Чужие моды без нашего форка — следующий этап: ресурспак сборки «Modpack RU» по тому же аудиту.

## Свежий аудит активных портов (2026-10-28, NL)

`python3 scripts/lang_audit.py <деревья> --missing-dir DIR` по 42 namespaces активных портов
(выгрузка: `lang-audit-full-20261028.txt`, missing-JSON в `/root/home/agent-work/lang-ru-20261028/missing/`).

Импорт официальных релизов (`lang_import.py --modrinth`): modern-industrialization 2.5.11
(1.21.1) — **взято 78/431**; Silent Gear 4.2.3 (26.1.2) — 0 (ключи нашего форка не пересекаются
с релизными); Hordes/UEI/GachaAddiction/Treasure-Bags/Mekanism 10.7.19 — в релизах ru нет либо
ключи новее официальной RU. Вывод: основная часть — ручной перевод (~4.6k строк).

Backlog активных портов (ключей en, нет в ru):

| Дерево | Namespace | Нет в ru | = англ. | Примечание |
|---|---|---|---|---|
| mekanism-stack/Mekanism | mekanism | 1289 | 16 | config GUI 1062 + теги 156; RU 10.8 не существует |
| mekanism-stack/Mekanism | mekanismtools / additions / generators | 477/145/149 | 1–3 | datagen-языки только en |
| silent-stack/Silent-Gear | silentgear | 582 | 6 (+3 слом.) | ключи разошлись с релизом |
| mi-stack/Modern-Industrialization | modern_industrialization | 353 | 3 | после импорта 78 |
| colonial-addons/minecolonies-tfc | firmavanilla / mctfc | 410 / 97 | 0 | раньше SKIP, теперь перевести (термины — по официальному TFC RU) |
| colonial-addons/mctradepost-retro | mctradepost | 52 | 1 | CF-only |
| ae-stack/addons/MEGACells | megacells | 56 | 1 | CF-only |
| ae-stack/addons/AE2WTLib | ae2wtlib / _api | 15 / 5 | 0 | |
| colonial-addons/AE2Colonies | ae2colonies | 24 | 0 | |
| GachaAddiction (+gacha-deps) | gachaaddiction, ColorTooltips, Confluence-Magic-Lib, Treasure-Bags | 62/28/29/21 | 2–4 | lootbundles (2) — SKIP, ARR |
| emi-addons/UniversalEnchantmentInfo | uei | 46 | 0 | |
| colonial-addons/greenhousegardener | greenhousegardener | 22 | 0 | |
| optimization/* | fastbench, moreculling, particle_core, placebo | 7/4/29/1 | 0–1 | |
| мелкие | ae2 1, create 9(+1), minecolonies 2, ponder 2, buildinggadgets2 2, warehouseworkshop 1, hordes 5(+1), colonylink 38, colonypathingedition 15, ae2things 1, flywheel 12, yai 1, polymorph_plus 6 | | | |

«= английскому» в Mek-Extras (444) и MoreMachine (201) — не трогать до сверки чужих
незакоммиченных правок (BLOCKERS); ALI/AdvancedLootInfo (1485, datagen-структура) — отдельным
этапом. Правила прежние: имена собственные не переводим, плейсхолдеры через lang_apply.py.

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
достаточно добавить те же ключи в свой язык или в ресурспак сборки.
