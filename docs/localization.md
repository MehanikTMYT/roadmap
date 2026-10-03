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
