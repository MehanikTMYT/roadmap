# Статус сборки Minecraft 26.1.2

Сгенерировано `scripts/refresh.py` — 2026-10-15. Не редактировать вручную: план живёт в `data/mods.yaml`, факты — в `data/availability.json`.

## Сводка

| Статус | Кол-во |
|---|---|
| 🟢 USE_READY | 68 |
| 🟢 USE_OURS | 2 |
| 🧪 QA | 46 |
| 🔁 REBASE | 9 |
| 🛠️ PORT | 37 |
| 🧩 MERGE | 33 |
| 📚 REF | 14 |
| ⏳ WAIT | 14 |
| ➖ OPTIONAL | 13 |
| ⛔ SKIP | 8 |
| 🔒 BLOCKED_LICENSE | 14 |

## ⚠ Расхождения плана и фактов

- **EMI Compendium** (PORT): наш форк не найден на GitHub
- **Smithing Template Viewer** (PORT): в upstream появились ветки 26.x: 26.1.2 — PORT→REBASE?
- **Collapsible Groups** (PORT): в upstream появились ветки 26.x: 26.1.2 — PORT→REBASE?
- **Just Enough Filters** (PORT): в upstream появились ветки 26.x: 26.1.2, 26.2 — PORT→REBASE?
- **Polymorph** (QA): наш форк не найден на GitHub
- **Building Gadgets 2** (QA): наш форк не найден на GitHub
- **AE Compendium** (QA): наш форк не найден на GitHub
- **AE2WTLib (AE2 Wireless Terminals)** (QA): наш форк не найден на GitHub
- **Replay Mod (NeoForge-порт, вместо Flashback)** (QA): наш форк не найден на GitHub

## 1. Базовое ядро

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| EMI | USE | 🟢 USE_OURS |  | [emilyploszaj/emi](https://github.com/emilyploszaj/emi) | [MehanikTMYT/emi](https://github.com/MehanikTMYT/emi) | 2026-10-10: база форка EMI — SEMI (Pandaismyname1/SEMI 26.1 @ 151a6c88, MIT) + наши правки (getRecipeLookupStack для Domum, без @OnlyIn, ru_ru), forks/SEMI, артефакт 1.1.24-semi151a6c88+26.1.2; все 18 форков переключены. Визуальный QA MI в мире ✓ (8956 рецептов, плагины AE2/MI, ошибки EMI↔AE2 нет). Старый forks/EMI заморожен. наш форк work/26.1.2-native-emi, 1.1.24-4524a4bf. Политика: EMI — единственный просмотрщик рецептов (JEI/REI удалены из всех портов). TODO: убрать 2 @Environment в xplat EmiStackConvertible и выпустить новую сборку; MIT; upstream запрещает/ограничивает ИИ-код в PR (CONTRIBUTING) — наши ИИ-правки не отправлять в upstream; 2026-10-09: найдено — EMI-плагин AE2 при загрузке выгружает глифы шрифта вне рендер-потока («Close the existing render pass…»), нужна правка в EMI или AE2 |
| EMI Compendium | MERGE | 🛠️ PORT |  | наш | [MehanikTMYT/EMI-Compendium (forks/EMI-Compendium)](https://github.com/MehanikTMYT/EMI-Compendium (forks/EMI-Compendium)) | наш EMI-аддон-справочник, модули вместо россыпи мелких EMI-аддонов. Есть: маяки/проводник, профессии жителей (идея и алгоритм EMI Professions, MIT) — compile ✓. Дальше по SCOPE: разведение (JustEnoughBreeding, MIT), чары (UniversalEnchantmentInfo, MIT), шаблоны кузнеца (SmithingTemplateViewer — JEI-only, переписать), эффекты (emiffect, MIT). AdvancedLootInfo — отдельным модом (крупный, свой upstream с 26.1.2) |
| Общий мод сборки (Pack Compendium) | MERGE | 🛠️ PORT |  | наш |  | цель владельца (2026-10-10) — меньше файлов: когда все Compendium (AE, EMI, MI, Create, Culinary, Colonial…) будут готовы, сложить их в один jar. Все Compendium строятся одинаково (список модулей + один neoforge.mods.toml), поэтому объединение — склейка списков модулей и блоков [[mods]] |
| SEMI (Seasonal EMI) | PORT | 🧪 QA | curseforge: SEMI 1.1.24+26.1.2 NeoForge | [Pandaismyname1/SEMI](https://github.com/Pandaismyname1/SEMI) · ветки: `26.1`, `26.2`, `26.3` |  | MIT; принят как база нашего EMI 2026-10-10 (см. запись EMI). В мире с MI+AE2 ✓ |
| Advanced Loot Info | PORT | 🧪 QA |  | [yanny7/AdvancedLootInfo](https://github.com/yanny7/AdvancedLootInfo) · ветки: `26.1.2`, `26.2`, `awi/26.1.2` | [forks/emi-addons/AdvancedLootInfo](https://github.com/forks/emi-addons/AdvancedLootInfo) | 2026-10-15: ветка 26.1.2 upstream, EMI-плагины ALI/AWI включены и перенесены на 26.1 (SEMI, blocks через BlockRenderState, mouseDragged 26.1, заголовки торговли на рендер-потоке одним пакетом). 4 мода (ACI, ALI, AWI — генерация мира, ALICompat) — jar-модули EMI Compendium. Визуальный QA ✓ |
| Universal Enchantment Info | PORT | 🧪 QA |  | [Suel-ki/UniversalEnchantmentInfo](https://github.com/Suel-ki/UniversalEnchantmentInfo) · ветки: `26.1.2`, `26.2`, `26.3` | [forks/emi-addons/UniversalEnchantmentInfo](https://github.com/forks/emi-addons/UniversalEnchantmentInfo) | MIT, ветка 26.1.2 upstream без правок; jar-модуль EMI Compendium (без RRV-миксинов). QA ✓ |
| Just Enough Breeding | PORT | 🧪 QA |  | [Christofmeg/JustEnoughBreeding](https://github.com/Christofmeg/JustEnoughBreeding) · ветки: `26.1.2`, `26.2`, `26.3` | [forks/emi-addons/JustEnoughBreeding](https://github.com/forks/emi-addons/JustEnoughBreeding) | MIT; у upstream 26.1.2 NeoForge только JEI/REI — написан EMI-плагин (6 категорий: разведение, приручение, доверие, укрощение, превращения, аллаи). Jar-модуль EMI Compendium; собственный BreedingModule EMI Compendium отключается при наличии JEB. QA ✓ |
| Smithing Template Viewer | PORT | 🛠️ PORT |  | [Buuz135/SmithingTemplateViewer](https://github.com/Buuz135/SmithingTemplateViewer) · ветки: `26.1.2` |  | MIT по mods.toml (файла LICENSE нет); ветка 26.1.2 есть |
| Collapsible Groups | PORT | 🛠️ PORT |  | [StarskyXIII/Collapsible_Groups](https://github.com/StarskyXIII/Collapsible_Groups) · ветки: `26.1.2` |  | MIT; ветка 26.1.2 есть. Сворачиваемые группы в списке EMI |
| Just Enough Filters | PORT | 🛠️ PORT |  | [pSUNSET/JustEnoughFilters](https://github.com/pSUNSET/JustEnoughFilters) · ветки: `26.1.2`, `26.2` |  | MIT; ветка 26.1.2 есть. Фильтр одним кликом |
| AE2Colonies | PORT | 🛠️ PORT |  | [GeneraBlack/AE2Colonies](https://github.com/GeneraBlack/AE2Colonies) |  | MIT; 1.21.1 NeoForge. Склад MineColonies ↔ сеть AE2 (в сборке оба мода) |
| EMI Professions | PORT | 🛠️ PORT |  | [Mrbysco/EMIProfessions](https://github.com/Mrbysco/EMIProfessions) |  | MIT; рабочие места профессий жителей в EMI |
| emiffect | PORT | 🛠️ PORT |  | [~flamarine/emiffect (sr.ht)](https://github.com/~flamarine/emiffect (sr.ht)) |  | MIT; git.sr.ht/~flamarine/emiffect (клон по HTTPS). Эффекты зелий в EMI; stonecutter, NeoForge с 1.20.6 |
| EMI Ores | PORT | ⛔ SKIP |  | [Abbie5/emi-ores](https://github.com/Abbie5/emi-ores) |  | не нужен: генерацию руд и фич по биомам закрывает AWI (Advanced Worldgen Info) в EMI Compendium |
| Ae2EmiQuickFill | PORT | 🛠️ PORT |  | [zaixiayesheng/Ae2EmiQuickFill](https://github.com/zaixiayesheng/Ae2EmiQuickFill) |  | MIT; 1.21.1. Shift-клик по рецепту EMI → в терминал AE2 |
| Jade | USE | 🟢 USE_READY | modrinth: 26.1.11+neoforge | [Snownee/Jade](https://github.com/Snownee/Jade) · ветки: `26w14a`, `26.1-neoforge`, `26.2-neoforge` |  |  |
| KubeJS | USE | 🟢 USE_READY | modrinth: 26.1.2-8.0.6+neoforge | [KubeJS-Mods/KubeJS](https://github.com/KubeJS-Mods/KubeJS) |  |  |
| FTB Quests | USE | 🟢 USE_READY | curseforge: FTB Quests Neoforge 26.1.2.9 | [FTBTeam/FTB-Quests](https://github.com/FTBTeam/FTB-Quests) |  |  |
| FTB Teams | USE | 🟢 USE_READY | curseforge: FTB Teams Neoforge 26.1.2.4 | [FTBTeam/FTB-Teams](https://github.com/FTBTeam/FTB-Teams) · ветки: `feature/26.3` |  |  |
| FTB Chunks | USE | 🟢 USE_READY | curseforge: FTB Chunks Neoforge 26.1.2.8 | [FTBTeam/FTB-Chunks](https://github.com/FTBTeam/FTB-Chunks) · ветки: `feature/26.1` |  | только чанки/команды: интеграция карты FTB Chunks удалена из Create (карта — только JourneyMap) |
| FTB Ranks | USE | 🟢 USE_READY | curseforge: FTB Ranks Neoforge 26.1.2.4 | [FTBTeam/FTB-Ranks](https://github.com/FTBTeam/FTB-Ranks) · ветки: `feature/26.3` |  |  |
| FTB XMod Compat | USE | 🟢 USE_READY | curseforge: FTB XMod Compat Neoforge 26.1.2.4 | [FTBTeam/FTB-XMod-Compat](https://github.com/FTBTeam/FTB-XMod-Compat) |  |  |
| FTB Library | USE | 🟢 USE_READY | curseforge: FTB Library Neoforge 26.1.2.9 | [FTBTeam/FTB-GUI-Library](https://github.com/FTBTeam/FTB-GUI-Library) · ветки: `feature/26.2`, `feature/26.3` |  |  |
| Modonomicon | OPTIONAL | 🟢 USE_READY | modrinth: 26.1.2-2.17.0 | [klikli-dev/modonomicon](https://github.com/klikli-dev/modonomicon) · ветки: `version/26.1`, `version/26.1.1`, `version/26.1.2` |  |  |
| Storage Drawers | USE | 🟢 USE_READY | modrinth: 26.1.0.2+neoforge | [jaquadro/StorageDrawers](https://github.com/jaquadro/StorageDrawers) · ветки: `26.1`, `26.2`, `26.3` |  |  |
| Modpack RU Localization | MERGE | 🧪 QA |  |  |  | наш: этап 1 выполнен 2026-10-03 — все наши форки ~100% ru_ru (docs/localization.md, scripts/lang_*.py). Этап 2: ресурспак «Modpack RU» для чужих модов; этап 3: квесты FTB/KubeJS/книги |

## 2. Create ecosystem

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| Create | PORT | 🧪 QA |  | [Creators-of-Create/Create](https://github.com/Creators-of-Create/Create) | [MehanikTMYT/Create-26.1.2](https://github.com/MehanikTMYT/Create-26.1.2) | финальный client QA; 2026-10-08: выделенный сервер исправлен, все @OnlyIn удалены, FTB Chunks map удалён, бэкпорт mc1.21.1/dev (compile ✓), опубликован в mavenLocal; 2026-10-09: Ponder upstream mc26.1/dev (+9, новая система конфигов catnip) отложен — наш Create на старом ConfigBase (15 файлов) и своём слое catnip.net.base (77 файлов); переходить вместе с публичной Create 26.1 |
| The Factory Must Grow (TFMG) | USE | ⏳ WAIT |  | [DrMango14/Create-The_Factory_Must_Grow](https://github.com/DrMango14/Create-The_Factory_Must_Grow) | [MehanikTMYT/Create-The_Factory_Must_Grow](https://github.com/MehanikTMYT/Create-The_Factory_Must_Grow) | высокий приоритет, но ИИ-работа запрещена: лицензия MIT NON-AI (п.3) обязывает любые форки соблюдать CONTRIBUTING, а там «No AI/LLM Policy» — никакой помощи генеративного ИИ ни в какой форме; LLM-агентам предписано не взаимодействовать с репозиторием. Порт возможен только вручную человеком, либо ждать официальную сборку 26.1.2. Claude/агенты этот код не трогают; решение 2026-10-09: ждём официальную сборку 26.1.2 (свой ИИ-порт запрещён лицензией); нефтехимию пока закрывает MI |
| The Factory Must Work! | REF | 📚 REF |  | [FluffyCommando/The-Factory-Must-Work](https://github.com/FluffyCommando/The-Factory-Must-Work) |  | audit fixes → наш TFMG |
| Steam 'n' Rails | PORT | 🛠️ PORT |  | [Layers-of-Railways/Railway](https://github.com/Layers-of-Railways/Railway) | [MehanikTMYT/Railway](https://github.com/MehanikTMYT/Railway) |  |
| Hypertubes | PORT | 🛠️ PORT |  | [PedroRok/CreateHypertubes](https://github.com/PedroRok/CreateHypertubes) | [MehanikTMYT/CreateHypertubes](https://github.com/MehanikTMYT/CreateHypertubes) |  |
| Create Big Cannons | PORT | 🛠️ PORT |  | [Cannoneers-of-Create/CreateBigCannons](https://github.com/Cannoneers-of-Create/CreateBigCannons) | [MehanikTMYT/CreateBigCannons](https://github.com/MehanikTMYT/CreateBigCannons) | custom license |
| Enchantment Industry | PORT | 🛠️ PORT |  | [DragonsPlusMinecraft/CreateEnchantmentIndustry](https://github.com/DragonsPlusMinecraft/CreateEnchantmentIndustry) | [MehanikTMYT/CreateEnchantmentIndustry](https://github.com/MehanikTMYT/CreateEnchantmentIndustry) | на Modrinth 26.1.2 не для neoforge |
| Create: Connected | PORT | 🛠️ PORT |  | [hlysine/create_connected](https://github.com/hlysine/create_connected) | [MehanikTMYT/create_connected](https://github.com/MehanikTMYT/create_connected) |  |
| Copycats+ | PORT | 🔒 BLOCKED_LICENSE |  | [copycats-plus/copycats](https://github.com/copycats-plus/copycats) |  | ARR — нужен permission/официальный порт |
| Integrated Farming | PORT | 🛠️ PORT |  | [DragonsPlusMinecraft/CreateIntegratedFarming](https://github.com/DragonsPlusMinecraft/CreateIntegratedFarming) | [MehanikTMYT/CreateIntegratedFarming](https://github.com/MehanikTMYT/CreateIntegratedFarming) |  |
| Factory Logistics | PORT | 🔒 BLOCKED_LICENSE |  | [zznty/CreateFactoryLogistics](https://github.com/zznty/CreateFactoryLogistics) | [MehanikTMYT/CreateFactoryLogistics](https://github.com/MehanikTMYT/CreateFactoryLogistics) | ARR: порт локально, распространение только с разрешения |
| Railways Navigator | PORT | 🛠️ PORT |  | [MisterJulsen/Create-Train-Navigator](https://github.com/MisterJulsen/Create-Train-Navigator) | [MehanikTMYT/Create-Train-Navigator](https://github.com/MehanikTMYT/Create-Train-Navigator) | также reference для Colonial Transit |
| Automotives | USE | 🧪 QA | curseforge: Create: Automotives - 1.21.1 - V2 |  |  | CF файл помечен 26.1.2, но назван 1.21.1 V2; исходников нет |
| Slice & Dice | OPTIONAL | 🔒 BLOCKED_LICENSE |  | [PssbleTrngle/SliceAndDice](https://github.com/PssbleTrngle/SliceAndDice) |  |  |
| Create: Atomic | OPTIONAL | ➖ OPTIONAL |  | [mrh0/createatomic](https://github.com/mrh0/createatomic) |  | после energy balance audit |
| Create: Heat | OPTIONAL | ➖ OPTIONAL |  | [ffSupver/CreateHeat](https://github.com/ffSupver/CreateHeat) |  | overlap с TFMG/Mekanism |
| Diesel Generators | OPTIONAL | 📚 REF |  | [george8188625/Create-Diesel-Generators](https://github.com/george8188625/Create-Diesel-Generators) |  |  |
| Interiors | OPTIONAL | ➖ OPTIONAL |  | [aesefficio/CreateInteriorsMod](https://github.com/aesefficio/CreateInteriorsMod) |  |  |
| Bells & Whistles | OPTIONAL | ➖ OPTIONAL |  | [aesefficio/BellsAndWhistlesMod](https://github.com/aesefficio/BellsAndWhistlesMod) |  |  |
| Create Deco | OPTIONAL | ➖ OPTIONAL |  | [talrey/CreateDeco](https://github.com/talrey/CreateDeco) |  | низкий приоритет (Domum Ornamentum) |
| Create Mob Farming | USE | 🔒 BLOCKED_LICENSE |  |  |  | обязательный (решение 2026-10-03). Лицензия All Rights Reserved, исходников нет (автор Ethane); последняя сборка 1.21.1 (1.1.0), 26.1.2 нет. Без разрешения автора нельзя ни форкать, ни переупаковывать. Путь: запросить у автора порт/разрешение, иначе — своя реализация механик (Entity Filter, Mob Gate, Entity Observer, Critterport, Mechanical Blade) в Create Compendium без использования кода и ассетов оригинала |
| Create Jetpack | PORT | 🛠️ PORT |  | [PssbleTrngle/CreateJetpack](https://github.com/PssbleTrngle/CreateJetpack) |  | лицензия двойная (NOASSERTION на GitHub): код — MIT, ресурсы src/main/resources/assets/ (текстуры, модели, звуки, lang) — All Rights Reserved. Код портировать и распространять можно; ассеты — только с разрешения автора, иначе свои ассеты. ИИ-запретов в CONTRIBUTING нет (проверка 2026-10-08) |
| Create: Power Loader | MERGE | 🧩 MERGE |  | [hlysine/create_power_loader](https://github.com/hlysine/create_power_loader) |  | → Create Compendium |
| Train Perspective | MERGE | 🧩 MERGE |  | [der-fruhling/create-train-perspective](https://github.com/der-fruhling/create-train-perspective) |  | → Create Compendium (client module) |
| Trading Floor | OPTIONAL | 🧩 MERGE |  | [cakeGit/Create-Trading-Floor](https://github.com/cakeGit/Create-Trading-Floor) |  | optional MERGE после проверки экономики MineColonies |
| Create Crafts & Additions | REF | 📚 REF |  | [mrh0/createaddition](https://github.com/mrh0/createaddition) |  | → Hybrid Kinetics |
| Create: New Age | REF | 📚 REF |  | [antarcticgardens/create-new-age](https://gitlab.com/antarcticgardens/create-new-age) |  |  |
| Create: Constellation | REF | 📚 REF |  | [L1kerr/create-constellation](https://github.com/L1kerr/create-constellation) |  | progression reference |

## 2a. Еда / Culinary Compendium

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| Farmer's Delight | USE | 🔁 REBASE |  | [vectorwing/FarmersDelight](https://github.com/vectorwing/FarmersDelight) · ветки: `26.1` | [MehanikTMYT/FarmersDelight](https://github.com/MehanikTMYT/FarmersDelight) | добавлен 2026-10-03. MIT; upstream ведёт ветку 26.1 (последний коммит 2026-05-03), релиза 26.1.2 нет. Совместимость с выбранными модами — только через Culinary Compendium, без россыпи мелких FD-аддонов |
| Central Kitchen | MERGE | 🧩 MERGE |  | [DragonsPlusMinecraft/CreateCentralKitchen](https://github.com/DragonsPlusMinecraft/CreateCentralKitchen) | [MehanikTMYT/CreateCentralKitchen](https://github.com/MehanikTMYT/CreateCentralKitchen) | → Culinary Compendium (Create ↔ Farmer's Delight). LGPL-3.0: код можно вливать, перенесённая часть остаётся под LGPL. Отдельно не портируем |
| End's Delight | MERGE | 🧩 MERGE |  | [FoggyHillside/End-s-Delight](https://github.com/FoggyHillside/End-s-Delight) |  | → Culinary Compendium. MIT; последняя 1.21.1 |
| Farmer's Cutting: Regions Unexplored | MERGE | 🧩 MERGE |  | [Joshcraft2002/farmers-cutting](https://github.com/Joshcraft2002/farmers-cutting) |  | → Culinary Compendium (рецепты разделочной доски для дерева RU — данные, не код). MIT; последняя 1.21.1 |
| Farmer's Cutting: Oh The Biomes We've Gone | MERGE | 🧩 MERGE |  | [Joshcraft2002/farmers-cutting](https://github.com/Joshcraft2002/farmers-cutting) |  | → Culinary Compendium. MIT; последняя 1.21.11 |
| Farmer's Cutting: Biomes O' Plenty | OPTIONAL | ➖ OPTIONAL |  | [Joshcraft2002/farmers-cutting](https://github.com/Joshcraft2002/farmers-cutting) |  | → Culinary Compendium, только вместе с Biomes O' Plenty (BOP опционален, решение 2026-10-03). MIT |
| Ars Nouveau's Flavors & Delight | MERGE | ⏳ WAIT |  | [Minecraft-LightLand/Ars-Nouveau-Flavors-Delight](https://github.com/Minecraft-LightLand/Ars-Nouveau-Flavors-Delight) |  | → Culinary Compendium. LGPL-2.1; ждёт Ars Nouveau 26.1.2 |
| Avaritia's Delight | MERGE | 🧩 MERGE |  | [Nova-Committee/Avaritia-Delight](https://github.com/Nova-Committee/Avaritia-Delight) |  | → Culinary Compendium. Активный upstream Nova-Committee/Avaritia-Delight (старый AvaritiaDelight архивирован): 1.21.1 NeoForge 1.6.3 (2026-05-23), ветка только master. Лицензия: mod_license=MIT в gradle.properties, файла LICENSE нет. Учесть Avaritia rebalance |
| Occult Delight | MERGE | 🧩 MERGE |  | [Sebastrn/OccultDelight](https://github.com/Sebastrn/OccultDelight) |  | → Culinary Compendium. MIT; последняя 1.21.1 |
| MekanismDelight | MERGE | 🧩 MERGE |  | [mochi-753/MekanismDelight](https://github.com/mochi-753/MekanismDelight) |  | → Culinary Compendium. MIT; только 1.20.1 Forge — переписать, а не портировать |
| Farmer's Delight × MineColonies Compatibility Patch | MERGE | 🧩 MERGE |  | [anclyakeks/minecolonies-farmers-delight-compat](https://github.com/anclyakeks/minecolonies-farmers-delight-compat) |  | → Culinary Compendium. GPL-3.0: прямой перенос кода сделает весь Compendium GPL — брать идеи/данные или переписать |
| KubeJS Delight | MERGE | 🧩 MERGE |  | [QinomeD/kubejsdelight](https://github.com/QinomeD/kubejsdelight) |  | → Culinary Compendium (KubeJS-биндинги для рецептов FD). LGPL-3.0-or-later |
| Jade / Farmer's Delight Compatibility | MERGE | 🔒 BLOCKED_LICENSE |  |  |  | лицензия All Rights Reserved, исходников нет — код и ассеты брать нельзя. → Culinary Compendium: свои Jade-провайдеры для Farmer's Delight, написанные с нуля без использования оригинала |
| Delightful Creators | REF | 📚 REF |  | [Flomik10002/DelightfulCreatorsForge](https://github.com/Flomik10002/DelightfulCreatorsForge) |  | Create + FD — пересекается с Central Kitchen; лицензия не указана → только идеи |
| Create: Ratatouille Fried Delights | REF | 🔒 BLOCKED_LICENSE |  | [TeamStarfruit/RatatouilleFriedDelights](https://github.com/TeamStarfruit/RatatouilleFriedDelights) |  | Modrinth: ARR, GitHub: MIT — уточнить; пересекается с Central Kitchen; CurseForge указывает GitHub TeamStarfruit/RatatouilleFriedDelights — в репозитории LICENSE MIT, ветка 1.21.1 |
| Ocean's Delight | MERGE | 🧩 MERGE |  | [Scouter456/Oceans_Delight](https://github.com/Scouter456/Oceans_Delight) |  | → Culinary Compendium. MIT; утверждён 2026-10-03 |
| Expanded Delight | MERGE | 🧩 MERGE |  | [ianm1647/expandeddelight](https://github.com/ianm1647/expandeddelight) |  | → Culinary Compendium. MIT; утверждён 2026-10-03 |
| My Nether's Delight | MERGE | 🔒 BLOCKED_LICENSE |  | [SoyTutta/MyNethersDelight](https://github.com/SoyTutta/MyNethersDelight) |  | кандидат «прочие»; ARR — только с разрешения или своя реализация; GitHub SoyTutta/MyNethersDelight без файла лицензии (= все права защищены) |
| Miner's Delight | MERGE | 🔒 BLOCKED_LICENSE |  | [SammySemicolon/MinersDelight](https://github.com/SammySemicolon/MinersDelight) |  | кандидат «прочие»; ARR |
| Storage Delight / Crate Delight | USE | 🟢 USE_READY | modrinth: 26.07.01-26.1-neoforge | [axperty/storagedelight](https://github.com/axperty/storagedelight) · ветки: `26.1-forge`, `26.1-neoforge`, `26.2-forge` |  | блоки хранения в стиле FD; neoforge 26.1.2 уже есть (без кода FD) |

## 4. Modern Industrialization

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| Modern Industrialization | REBASE | 🧪 QA |  | [AztechMC/Modern-Industrialization](https://github.com/AztechMC/Modern-Industrialization) · ветки: `port/26.1` | [MehanikTMYT/Modern-Industrialization](https://github.com/MehanikTMYT/Modern-Industrialization) | rebase на upstream port/26.1 сделан; 2026-10-08 бэкпорт 1.21.x (SizedIngredient, multiblock-достижения, boiler config) — compile ✓; EMI only; дальше TODO 26.1 заглушки и серверный QA; FTB Quests multiblock task запаркован; решение 2026-10-09: MI временно отвечает за нефтехимию сборки (вместо TFMG до его официальной 26.1.2); 2026-10-09: закрыты функциональные TODO 26.1 — capability машин/люков/бака (трубы снова видят машины), топливо предметов (котлы/генераторы/паровой бур), выпадение бочек/баков с содержимым, жидкостные capability дизельных инструментов/джетпака; сервер Done на NeoForge 26.1.2.114. AE2-совместимость включена (dev-runtime с нашим AE2, 99 рецептов, тег P2P), сервер MI+AE2 Done. Броня на игроке, бочка-предмет, pick-block труб, остаток топлива бура, тег ремонта — исправлены; клиент MI+AE2 под Xvfb без ошибок ресурсов. подсказки Jade (полосы прогресса) восстановлены. визуальный QA под Xvfb (снимки): баки, бочки (подписи восстановлены), броня, машины ✓. подсветка мультиблоков, сетка ключа и Jade подтверждены снимками. EU топлива, обводка трубы — восстановлены; зона бура строится (диагностика), жидкость большого бака на снимке не видна — проверить в игре. Осталось 21 TODO (gametests, косметика) |
| Tesseract API | USE | 🟢 USE_READY | modrinth: 1.13.5-alpha-26.1.2 | [Swedz/tesseract-neoforge](https://github.com/Swedz/tesseract-neoforge) · ветки: `26.1.2` |  |  |
| Extended Industrialization | PORT | 🛠️ PORT |  | [Swedz/Extended-Industrialization](https://github.com/Swedz/Extended-Industrialization) | [MehanikTMYT/Extended-Industrialization](https://github.com/MehanikTMYT/Extended-Industrialization) |  |
| Industrialization Overdrive | PORT | 🛠️ PORT |  | [Phantom-n-Co/Industrialization-Overdrive](https://github.com/Phantom-n-Co/Industrialization-Overdrive) | [MehanikTMYT/Industrialization-Overdrive](https://github.com/MehanikTMYT/Industrialization-Overdrive) |  |
| Yet Another Industrialization | PORT | 🛠️ PORT |  | [Luligabi1/YetAnotherIndustrialization](https://github.com/Luligabi1/YetAnotherIndustrialization) | [MehanikTMYT/YetAnotherIndustrialization](https://github.com/MehanikTMYT/YetAnotherIndustrialization) |  |
| MI Tweaks | MERGE | 🧩 MERGE |  | [Swedz/MI-Tweaks](https://github.com/Swedz/MI-Tweaks) |  | → MI Compendium |
| MI Sound Addon | MERGE | 🧩 MERGE |  | [TheStaticVoid/MI-Sound-Addon](https://github.com/TheStaticVoid/MI-Sound-Addon) |  | источник найден: MIT, ветка 1.21 (NeoForge 1.21.1, по умолчанию), активен (2026-08). Звуки частично с Freesound под CC BY 4.0 — при переносе сохранить атрибуцию из README. → MI Compendium |
| MI Hand Crank Power | REF | 📚 REF |  |  |  | ARR, без исходников — только идея |

## 5. Mekanism

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| Mekanism (+Generators/Tools/Additions) Version Locked | USE | 🧪 QA | curseforge: MekanismTools-Version-Locked-26.1.2-1.0.jar | [mekanism/Mekanism](https://github.com/mekanism/Mekanism) · ветки: `26.1`, `26.2`, `26.3` |  | CF-пересборки без исходников → forensic audit; эталон — официальные ветки 26.1 |
| Applied Mekanistics | PORT | 🛠️ PORT |  | [AppliedEnergistics/Applied-Mekanistics](https://github.com/AppliedEnergistics/Applied-Mekanistics) | [MehanikTMYT/Applied-Mekanistics](https://github.com/MehanikTMYT/Applied-Mekanistics) | высокий приоритет |
| Mekanism Extras | USE | 🛠️ PORT |  | [lostmyself8/Mekanism-Extras](https://github.com/lostmyself8/Mekanism-Extras) |  | брать в сборку (решение 2026-10-09). MIT, upstream доведён до 1.21.1 (ветки до 1.21.1, 26.x нет) — порт на 26.1.2 |
| Evolved Mekanism | USE | 🛠️ PORT |  | git-em.iglee.fr |  | брать в сборку (решение 2026-10-09). MIT, последняя версия 1.21.1; исходники на self-hosted git-em.iglee.fr (не GitHub — политику по ИИ проверить вручную перед портом) |
| Evolved Mekanism Extras | USE | 🛠️ PORT |  | [masyumero/EvolvedMekanismExtras](https://github.com/masyumero/EvolvedMekanismExtras) |  | брать в сборку (решение 2026-10-09). Источник masyumero/EvolvedMekanismExtras, ветка neoforge1.21.1 (последняя — NeoForge 1.21.1, v1.2.2, modid emextras); лицензия MIT заявлена в метаданных мода (mod_license), отдельного LICENSE-файла в репозитории нет. CurseForge разрешает раздачу; ИИ-запретов нет. Порт на 26.1.2 после Evolved Mekanism (зависимость) |
| Mekanism: More Machine | OPTIONAL | 🔁 REBASE |  | [lostmyself8/Mekanism-MoreMachine](https://github.com/lostmyself8/Mekanism-MoreMachine) · ветки: `26.1`, `gh/workflow-sync-26.1` |  | upstream ветка 26.1 |
| TFMG ↔ Mekanism | MERGE | ⏳ WAIT |  |  |  | → Create Compendium; зависит от кода TFMG, на который распространяется запрет ИИ (см. TFMG) — интеграцию писать только вручную человеком или по публичному API без использования кода TFMG агентами; решение 2026-10-09: после официального TFMG 26.1.2 |

## 6. Ender IO

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| Ender IO | USE | 🟢 USE_READY | modrinth: v9.0.6-alpha | [Team-EnderIO/EnderIO](https://github.com/Team-EnderIO/EnderIO) · ветки: `26.1`, `26.3`, `port/26.2` |  | alpha — нужен QA |
| Endergy | USE | 🧪 QA |  | [Team-EnderIO/Endergy](https://github.com/Team-EnderIO/Endergy) · ветки: `26.1` |  | upstream ветка 26.1; проверить релиз |
| Ender IO: Evolution | OPTIONAL | 🟢 USE_READY | modrinth: 4.0.2-NeoForge-26.1.2 |  |  | ARR; сравнить tiers |

## 7. AE2

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| Applied Energistics 2 | USE | 🟢 USE_OURS | modrinth: 26.1.13-beta | [AppliedEnergistics/Applied-Energistics-2](https://github.com/AppliedEnergistics/Applied-Energistics-2) · ветки: `26.1` | [MehanikTMYT/Applied-Energistics-2](https://github.com/MehanikTMYT/Applied-Energistics-2) | наш fork: 2026-10-08 бэкпорт upstream ветки 26.1 (22 коммита); JEI/REI удалены, EMI-модуль восстановлен |
| Create Stock Bridge | PORT | 🧪 QA |  | [tom5454/Create-Stock-Bridge](https://github.com/tom5454/Create-Stock-Bridge) | [MehanikTMYT/Create-Stock-Bridge](https://github.com/MehanikTMYT/Create-Stock-Bridge) | MIT; порт на 26.1.2 (compile, runClientData, выделенный сервер ✓); JEI/REI удалены; осталось — клиентский QA потока AE ↔ Create |
| AdvancedAE | USE | 🟢 USE_READY | modrinth: 26.1.7 | [pedroksl/AdvancedAE](https://github.com/pedroksl/AdvancedAE) | [MehanikTMYT/AdvancedAE](https://github.com/MehanikTMYT/AdvancedAE) |  |
| Expanded AE (expandedae) | REBASE | 🔁 REBASE |  | [AE2-Unofficial-Extended-Life-Modern/expandedae](https://github.com/AE2-Unofficial-Extended-Life-Modern/expandedae) | [MehanikTMYT/expandedae](https://github.com/MehanikTMYT/expandedae) | НЕ путать с ExtendedAE. modId expandedae, LGPL-3.0. Наш порт worktrees/expandedae-26.1.2 (26.1.2-2.1.2); 2026-10-08 перенесены upstream 002/003 (mixin rework, modid advanced_ae); 001 (tape whitelist) — после компиляции |
| ExtendedAE (extendedae) | USE | 🟢 USE_READY | curseforge: ExtendedAE-26.1-1.0.5-neoforge.jar | [GlodBlock/ExtendedAE](https://github.com/GlodBlock/ExtendedAE) · ветки: `26.1.2-neoforge`, `analyser/26.1-neoforge`, `appflux/26.1.2-neoforge` |  | НЕ путать с Expanded AE. modId extendedae (CF slug ex-pattern-provider), LGPL-3.0; официальная сборка ExtendedAE-26.1-1.0.4-neoforge на CurseForge; upstream ветка 26.1.2-neoforge |
| MEGA Cells | USE | 🧪 QA |  | [62832/MEGACells](https://github.com/62832/MEGACells) · ветки: `26.1` |  | upstream ветка 26.1 (dc31314) собрана на нашем AE2 26.1.11-SNAPSHOT и NeoForge 26.1.2.114 без правок кода (2026-10-09), локально forks/ae-stack/addons/MEGACells; LGPL-3.0. Осталось: игровой QA |
| AE2 Things (AE2Things-Forge) | PORT | 🧪 QA |  | [Technici4n/AE2Things-Forge](https://github.com/Technici4n/AE2Things-Forge) |  | порт на 26.1.2 (2026-10-10) от upstream Technici4n/AE2Things-Forge master (1.21.1, MIT): MDG 2.0.141, наш AE2; SavedDataType, ItemTintSource ae2things:disk_state вместо цветов предмета, модели ячеек регистрируются на клиенте, AEKey через CODEC, миксин на ContainerInput, датаген рецептов на Runner. build + runData ✓; локально forks/ae-stack/addons/AE2Things. Осталось: игровой QA |
| Better P2P | USE | 🧪 QA |  | [LasmGratel/BetterP2P](https://github.com/LasmGratel/BetterP2P) | [MehanikTMYT/BetterP2P](https://github.com/MehanikTMYT/BetterP2P) | порт на 26.1.2 (2026-10-09): ModDevGradle, Kotlin 2.4 + Kotlin for Forge 6.3.0 (нужен в сборке), наш AE2; GUI/сеть/рендер переведены; build ✓, клиент грузится без ошибок; подсветка туннелей больше не видна сквозь стены. Осталось: GUI карты памяти и связывание туннелей в игре. GPL-3.0, локально forks/ae-stack/addons/BetterP2P |
| Kotlin for Forge | USE | 🟢 USE_READY | modrinth: 6.4.0 | [thedarkcolour/KotlinForForge](https://github.com/thedarkcolour/KotlinForForge) |  | библиотека (LGPL-2.1), нужна Better P2P; 6.3.0 есть для NeoForge 26.1.2, раздача на CurseForge разрешена |
| Applied Botanics | OPTIONAL | ⏳ WAIT |  | [ramidzkh/Applied-Botanics](https://github.com/ramidzkh/Applied-Botanics) |  | только при Botania |
| Polymorph | MERGE | 🧪 QA |  | [Aminoquiz/polymorph_plus](https://github.com/Aminoquiz/polymorph_plus) · ветки: `26.1.2`, `26.2`, `26.3` | [forks/ae-stack/core/polymorph_plus](https://github.com/forks/ae-stack/core/polymorph_plus) | 2026-10-10: вместо своего порта — Polymorph+ (Aminoquiz/polymorph_plus, неофициальный порт Polymorph на 26.1.2–26.3, LGPL-3.0, mod id polymorph_plus, API-пакет Polymorph сохранён). В AE Compendium как jar-модуль; сервер+клиент с миром ✓ |
| Construction Sticks | MERGE | 🟢 USE_READY | modrinth: 3.2.1 | [Mrbysco/ConstructionSticks](https://github.com/Mrbysco/ConstructionSticks) · ветки: `26.1`, `26.2`, `26.3` | [MehanikTMYT/ConstructionSticks](https://github.com/MehanikTMYT/ConstructionSticks) | наш форк: EMI-плагин; 2026-10-08 перенесены upstream-теги чёрного списка; нужен runData |
| Building Gadgets 2 | MERGE | 🧪 QA |  | [Direwolf20-MC/BuildingGadgets2 (ветка 21.6 = 26.1.2)](https://github.com/Direwolf20-MC/BuildingGadgets2 (ветка 21.6 = 26.1.2)) | [forks/ae-stack/core/BuildingGadgets2-26](https://github.com/forks/ae-stack/core/BuildingGadgets2-26) | 2026-10-10: у upstream есть порт 26.1.2 (ветка 21.6, 1.4.6) — взят он; наша правка: включена связь с AE2 (была закомментирована upstream). Модуль AE Compendium; сервер+клиент ✓. «Заказать в AE» — свой код (GadgetsmeNetwork AGPL, не используется) |
| Applied Generators | USE | 🟢 USE_READY | curseforge: applied-generators-0.2.6+26.1.2.jar | [sapporo1101/AppliedGenerators](https://github.com/sapporo1101/AppliedGenerators) |  | USE (решение 2026-10-03): готовая сборка 26.1.2 на CurseForge (0.2.5+26.1.2). FE-генерация внутри ME — проверить баланс по принципу «FE-in-ME — транспорт, а не бесплатная энергия» |
| Polymorphic Energistics | MERGE | 🧪 QA |  | [62832/PolymorphicEnergistics](https://github.com/62832/PolymorphicEnergistics) | [MehanikTMYT/PolymorphicEnergistics](https://github.com/MehanikTMYT/PolymorphicEnergistics) | 2026-10-10: портирован на 26.1 (против polymorph_plus и нашего AE2), модуль AE Compendium; сервер+клиент ✓, выбор рецепта в терминалах в игре ещё не проверен |
| AE Compendium | MERGE | 🧪 QA |  | наш | [MehanikTMYT/AE-Compendium (forks/AE-Compendium)](https://github.com/MehanikTMYT/AE-Compendium (forks/AE-Compendium)) | наш сборочный мод: один jar, 6 mod id — Construction Sticks, Applied Construction Sticks, Polymorph+ (jar-модуль), Polymorphic Energistics (порт 26.1), Building Gadgets 2 (upstream 21.6 + связь с AE2), ae_compendium (свой код: «Заказать в AE» в списке материалов гаджета). Решение 2026-10-10: GadgetsmeNetwork (AGPL) не вливаем — функция переписана. Визуальный QA MI-стенда: сервер+клиент с миром без ошибок. В игре не проверены: выбор рецепта в терминалах AE2, заказ в AE |
| AE2WTLib (AE2 Wireless Terminals) | MERGE | 🧪 QA | modrinth: 26.1.1-beta | [Mari023/AE2WirelessTerminalLibrary (тег 26.1.1-beta)](https://github.com/Mari023/AE2WirelessTerminalLibrary (тег 26.1.1-beta)) | [forks/ae-stack/addons/AE2WTLib](https://github.com/forks/ae-stack/addons/AE2WTLib) | запрошено владельцем 2026-10-10. MIT; официальный релиз 26.1.1-beta под 26.1.2 (main уже 26.3). Наши правки: NeoForge .114, наш AE2 26.1.11-SNAPSHOT, EMI = SEMI, JEI-плагин убран (в нашем AE2 нет JEI). Версия 26.1.1-beta.fleet, в ~/.m2. В AE Compendium jar-модулем (API вложен jarJar); Polymorphic Energistics снова учитывает беспроводной терминал крафта |
| Curios API | USE | 🟢 USE_READY | modrinth: 15.0.0+26.1.2 | [TheIllusiveC4/Curios (ветка 26.1.2)](https://github.com/TheIllusiveC4/Curios (ветка 26.1.2)) |  | запрошено владельцем 2026-10-10. LGPL-3.0-or-later; официальный релиз 15.0.0+26.1.2 (maven.theillusivec4.top) — берём как есть, файл в forks/pack-libs. Используется Building Gadgets 2 (опционально) и др.; кандидат в общий мод сборки jar-модулем |

## 8–11. MineColonies

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| BlockUI | REBASE | 🔁 REBASE |  | [ldtteam/BlockUI](https://github.com/ldtteam/BlockUI) · ветки: `port/26`, `version/26` | [MehanikTMYT/BlockUI](https://github.com/MehanikTMYT/BlockUI) | наш порт ветка work/26.1.2; sync→rebase→semantic compare→runtime |
| Domum Ornamentum | REBASE | 🧪 QA |  | [ldtteam/Domum-Ornamentum](https://github.com/ldtteam/Domum-Ornamentum) · ветки: `port/26.1` | [MehanikTMYT/Domum-Ornamentum](https://github.com/MehanikTMYT/Domum-Ornamentum) | 2026-10-09: переведён на upstream-ветку ldtteam port/26.1 (71d91c6: их новый рендер/датаген) — 3-way merge, конфликты в пользу upstream; сохранены наш EMI-плагин, ru_ru, 2 исправления. Сборка на MC 26.1.2 / NeoForge 26.1.2.114, опубликованный Tableau 0.0.107 (+явные аргументы датагена). compile, datagen (идентичен upstream), junit, publishToMavenLocal ✓. Осталось: рендер блоков и резчик в клиенте. Подробно: forks/Domum-Ornamentum/PORT-FORK-NOTES.md |
| Structurize | REBASE | 🔁 REBASE |  | [ldtteam/Structurize](https://github.com/ldtteam/Structurize) | [MehanikTMYT/Structurize](https://github.com/MehanikTMYT/Structurize) | наш порт ветка version/26.1.2---port; 2026-10-08 upstream #855/#847 перенесены; нужна компиляция |
| Multi-Piston | REBASE | 🔁 REBASE |  | [ldtteam/Piston-Unlimited](https://github.com/ldtteam/Piston-Unlimited) | [MehanikTMYT/Piston-Unlimited](https://github.com/MehanikTMYT/Piston-Unlimited) | наш порт ветка port/26.1; sync→rebase→semantic compare→runtime |
| MineColonies | REBASE | 🧪 QA |  | [ldtteam/minecolonies](https://github.com/ldtteam/minecolonies) | [MehanikTMYT/minecolonies](https://github.com/MehanikTMYT/minecolonies) | наш порт port/26.1; 2026-10-08 бэкпорт version/1.21 (Cavalry 4of4, кладбище, таверна, JourneyMap overlay, request/fulfill) — jar ✓; EMI-интеграция переписана (JEI удалён); дальше серверный/клиентский QA; GPL-3.0; ИИ допускается лишь как помощник автора-человека, upstream запрещает/ограничивает ИИ-код в PR (CONTRIBUTING) — наши ИИ-правки не отправлять в upstream |
| Trade Post | REBASE | 🔁 REBASE |  | [armele/mctradepost-retro](https://github.com/armele/mctradepost-retro) | [MehanikTMYT/mctradepost-retro](https://github.com/MehanikTMYT/mctradepost-retro) | port/26.1.2; 2026-10-08 пересобран 3-way merge HEAD..upstream (Stew plus, ритуал knowledge, поощрения, rare finds blacklist) — доводится компиляция |
| Warehouse Workshop | REBASE | 🔁 REBASE |  | [armele/warehouseWorkshop](https://github.com/armele/warehouseWorkshop) | [MehanikTMYT/warehouseWorkshop](https://github.com/MehanikTMYT/warehouseWorkshop) | 2026-10-08 влита недостающая функция Research Supplies + breadcrumbs + research delivery tuning; компиляция впереди; завести ветку port/26.1.2 |
| Greenhouse Gardener | REBASE | 🔁 REBASE |  | [armele/greenhousegardener](https://github.com/armele/greenhousegardener) |  | порт в colonial-addons/greenhousegardener; 2026-10-08 бэкпорт (горчица, блюда, maintenance window, c:foods/bread); компиляция впереди |
| Volcanic Mason | PORT | 🛠️ PORT |  | [ferriarnus/VolcanicMason](https://github.com/ferriarnus/VolcanicMason) | [MehanikTMYT/VolcanicMason](https://github.com/MehanikTMYT/VolcanicMason) |  |
| Pathfinding Edition | PORT | 🛠️ PORT |  | [ARxyt/ColonyPathingEdition](https://github.com/ARxyt/ColonyPathingEdition) | [MehanikTMYT/ColonyPathingEdition](https://github.com/MehanikTMYT/ColonyPathingEdition) | deep PORT после стабилизации core; ветка port/26.1.2. Не только pathfinding: предпочтение дорог, маршруты по сложному рельефу, AI еды, ресторан/кухня, болезни/больница, каменотёс, оптимизации строителя/лесоруба/профессий. Связать с Colonial AI & Performance и Modpack Performance Core. 2026-10-08: бэкпорт upstream (pickup-накопление, вода в севообороте, healer); компиляция впереди |
| JadeColonies | MERGE | 🧩 MERGE |  | [uecasm/jadecolonies](https://github.com/uecasm/jadecolonies) | [MehanikTMYT/jadecolonies](https://github.com/MehanikTMYT/jadecolonies) | → Colonial Integrations |
| MineColonies Jade Crops | MERGE | 🧩 MERGE |  | [alexkond12/MineColonies-Jade-crops](https://github.com/alexkond12/MineColonies-Jade-crops) | [MehanikTMYT/MineColonies-Jade-crops](https://github.com/MehanikTMYT/MineColonies-Jade-crops) |  |
| colony4cc | MERGE | 🧩 MERGE |  | [uecasm/colony4cc](https://github.com/uecasm/colony4cc) | [MehanikTMYT/colony4cc](https://github.com/MehanikTMYT/colony4cc) |  |
| MineColonies Compatibility | MERGE | 🧩 MERGE |  | [gisellevonbingen-Minecraft/MineColonies_Compatibility](https://github.com/gisellevonbingen-Minecraft/MineColonies_Compatibility) | [MehanikTMYT/MineColonies_Compatibility](https://github.com/MehanikTMYT/MineColonies_Compatibility) | selective |
| MineColonies Tweaks | MERGE | 🧩 MERGE |  | [gisellevonbingen-Minecraft/MineColonies_Tweaks](https://github.com/gisellevonbingen-Minecraft/MineColonies_Tweaks) |  | selective; лицензия GPL-3.0, ветка 1.21.1 есть. Вливание кода в наш модуль делает этот модуль GPL-3.0 (copyleft) — держать отдельным GPL-модулем ColonialSuite или переписывать нужное. Несовместим с MineColonies Gun Tweaks; решение 2026-10-09: берём только нужные твики (selective), отдельным GPL-модулем |
| MineColonies Gun Tweaks | SKIP | ⛔ SKIP |  |  |  | SKIP (решение 2026-10-09): на CurseForge автор запретил стороннее распространение jar (allowModDistribution=false) — ModUpdater не может раздавать мод игрокам, а сборка рассчитана на полную синхронизацию с сервера. Также: MIT, исходников нет, автор TiyunSol сам планирует порт на 26.1.2 (после стабилизации, лучшего порта TaCZ и MineColonies 26.1.2); несовместим с MineColonies Tweaks. Пересмотреть, если автор разрешит раздачу |
| Civillis | USE | 🟢 USE_READY | modrinth: 1.4.0-release | [MaoxnZ/Civillis](https://github.com/MaoxnZ/Civillis) |  |  |
| War N Taxes | PORT | 🔒 BLOCKED_LICENSE |  | [mchivelli/War-N-Taxes-Mod-Minecolonies-Addon](https://github.com/mchivelli/War-N-Taxes-Mod-Minecolonies-Addon) |  | license/permission path |
| War 'n Nobility | OPTIONAL | 🔒 BLOCKED_LICENSE |  |  |  | лицензия All Rights Reserved, исходников нет — только с разрешения автора |
| Talking Colonists | OPTIONAL | ➖ OPTIONAL |  | [talking-colonists/talking-colonists](https://github.com/talking-colonists/talking-colonists) |  | experimental |
| EasyColony | OPTIONAL | 🛠️ PORT |  | [Sxtkl123/EasyColony](https://github.com/Sxtkl123/EasyColony) |  | источник найден (2026-10-10): Sxtkl123/EasyColony, ветка master — только Minecraft 1.20.1 / Forge, MineColonies 1.1.936, v1.3.0, последний коммит 2025-08-08. Лицензия в репозитории GPL-3.0 (CurseForge указывал MIT — действует GPL репозитория для кода). 81 Java-файл, ~25 миксинов во внутренности MineColonies: порт 1.20.1 Forge → 26.1.2 NeoForge крупный. Функции (ИИ строителя, забор предметов, датчик горожан, буфер обмена, свиток ресурсов, камнерез) частично пересекаются с ColonyPathingEdition — перед портом сверить, что берём, чтобы миксины не конфликтовали. Держать отдельным GPL-модулем |
| Better With MineColonies | MERGE | 🧩 MERGE |  | [kreezxil/better-with-minecolonies](https://gitlab.com/kreezxil/better-with-minecolonies) |  | recipes |
| Extra Additions Revamped | MERGE | 🧩 MERGE |  |  |  | только выбранные recipes |
| Byzantine / Shogun / Nile styles | USE | 🧪 QA |  |  |  | Spumantii, ARR; jar только с данными (3635 чертежей: Byzantine_for_1.20, Nile, Shogun; кода нет) — порт не требует изменения jar, используем оригинальный 1.21.1-37 (CurseForge разрешает раздачу → ModUpdater может отдавать). 2026-10-09: для загрузки (1) MineColonies порта переведена на нумерацию upstream 1.1.1397-26.1.2 (jar требует minecolonies ≥1.1.691), (2) исправлен Structurize-порт: стили из jar-модов не находились (ModBlueprintPaths). Выделенный сервер: 3 пакета зарегистрированы; все чертежи разбираются, все модовые блоки (MineColonies 64, Domum 79, Structurize 4, MultiPiston 1) есть в портах; DataVersion 1.19.2/1.20.1/1.21.1 обновляет DataFixer. Осталось: вставка/строительство в игре |
| ColonyLink | PORT | 🛠️ PORT |  | [am0rphe/ColonyLink](https://github.com/am0rphe/ColonyLink) | [MehanikTMYT/ColonyLink](https://github.com/MehanikTMYT/ColonyLink) | Крупный мост MineColonies ↔ AE2: Builder requests, AE2 autocrafting, Warehouse ↔ ME, Domum Ornamentum patterns. Upstream 1.21.1; GPL-3.0. Оставить отдельным модом, не растворять в AE Compendium |
| MineColonies: Universal Resources | PORT | 🛠️ PORT |  | [AymanDev/MineColonies-Universal-Resources](https://github.com/AymanDev/MineColonies-Universal-Resources) | [MehanikTMYT/MineColonies-Universal-Resources](https://github.com/MehanikTMYT/MineColonies-Universal-Resources) | 1.21.1 NeoForge 1.3.4, MPL-2.0. Универсальные строительные ресурсы. Нужен сильный rebalance через Progression Analyzer, чтобы механика не стала progression bypass |
| Palette Swap for MineColonies | PORT | 🛠️ PORT |  | [DarkAges773/minecolonies-tfc](https://github.com/DarkAges773/minecolonies-tfc) | [MehanikTMYT/minecolonies-tfc](https://github.com/MehanikTMYT/minecolonies-tfc) | Портировать только subproject :replacements / structurizereplacements; TFC-часть не нужна. Подмена материалов blueprint без изменения исходной схемы, GUI + datapack rules + Domum Ornamentum-aware builder integration. GPL-3.0 |
| MineColonies × TerraFirmaCraft | SKIP | ⛔ SKIP |  | [DarkAges773/minecolonies-tfc](https://github.com/DarkAges773/minecolonies-tfc) | [MehanikTMYT/minecolonies-tfc](https://github.com/MehanikTMYT/minecolonies-tfc) | subproject :compat; не нужен, пока TerraFirmaCraft не входит в сборку |
| AE2 MineColonies Colony Exporter | REF | 📚 REF |  | [Lysdex/AE2-Minecolonies-Integrator-MC-1.21.1-v2](https://github.com/Lysdex/AE2-Minecolonies-Integrator-MC-1.21.1-v2) | [MehanikTMYT/AE2-Minecolonies-Integrator-MC-1.21.1-v2](https://github.com/MehanikTMYT/AE2-Minecolonies-Integrator-MC-1.21.1-v2) | CC:Tweaked + Advanced Peripherals + AE2: colony requests → AE2 stock/autocrafting → delivery. MIT. Reference для Colonial Computers / ColonyLink, не обязательный runtime-мод |
| ColonialSuite | MERGE | 🧩 MERGE |  |  | [MehanikTMYT/ColonialSuite](https://github.com/MehanikTMYT/ColonialSuite) | наш. Зонтичный repo/suite, а не один монолитный JAR: Colonial Industries, Logistics, Integrations, Computers, AI, Server Tools, Transit, Borders |
| Colonial Computers | MERGE | 🧩 MERGE |  |  | [MehanikTMYT/ColonialSuite](https://github.com/MehanikTMYT/ColonialSuite) | наш модуль: функциональность colony4cc + CC:Tweaked API + requests/buildings/citizens/warehouse API + ColonyLink/AE2 controls |
| Colonial Logistics | MERGE | 🧩 MERGE |  |  | [MehanikTMYT/ColonialSuite](https://github.com/MehanikTMYT/ColonialSuite) | наш: общий слой ColonyLink + Warehouse Workshop + Trade Post + Universal Resources; крупные аддоны при необходимости остаются отдельными JAR |
| Colonial Construction | MERGE | 🧩 MERGE |  |  | [MehanikTMYT/ColonialSuite](https://github.com/MehanikTMYT/ColonialSuite) | наш: Palette Swap, progression-aware material substitution, интеграция Domum Ornamentum/Structurize |
| Colonial AI & Performance | MERGE | 🧩 MERGE |  |  | [MehanikTMYT/ColonialSuite](https://github.com/MehanikTMYT/ColonialSuite) | наш: общая архитектура для ColonyPathingEdition — path cache, дороги, worker scheduling, оптимизации еды/больницы/профессий |
| Colonial Borders | MERGE | 🧩 MERGE |  |  | [MehanikTMYT/ColonialSuite](https://github.com/MehanikTMYT/ColonialSuite) | наш: расширение территории колонии помимо ратуши и башен (межевой столб, покупка чанков, радиусы по типам зданий, research, мост FTB Chunks). См. docs/architecture.md |

## 12. Draconic Evolution

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| CodeChickenLib | PORT | 🛠️ PORT |  | [TheCBProject/CodeChickenLib](https://github.com/TheCBProject/CodeChickenLib) | [MehanikTMYT/CodeChickenLib](https://github.com/MehanikTMYT/CodeChickenLib) |  |
| Brandon's Core | PORT | 🛠️ PORT |  | [Draconic-Inc/BrandonsCore](https://github.com/Draconic-Inc/BrandonsCore) | [MehanikTMYT/BrandonsCore](https://github.com/MehanikTMYT/BrandonsCore) | CoFH DBaJ license |
| Draconic Evolution | PORT | 🛠️ PORT |  | [Draconic-Inc/Draconic-Evolution](https://github.com/Draconic-Inc/Draconic-Evolution) | [MehanikTMYT/Draconic-Evolution](https://github.com/MehanikTMYT/Draconic-Evolution) | CoFH DBaJ; MobGrinder fixes; expert rebalance |
| Chaotic Energy Crystal | PORT | 🛠️ PORT |  | [lostmyself8/Chaotic-Energy-Crystal](https://github.com/lostmyself8/Chaotic-Energy-Crystal) | [MehanikTMYT/Chaotic-Energy-Crystal](https://github.com/MehanikTMYT/Chaotic-Energy-Crystal) | PORT или MERGE |
| Retro Draconic | REF | 📚 REF |  | [Ocle42/Retro-Draconic](https://github.com/Ocle42/Retro-Draconic) |  |  |
| Draconic Additions | OPTIONAL | ➖ OPTIONAL |  | [FoxMcloud5655/Draconic-Additions](https://github.com/FoxMcloud5655/Draconic-Additions) |  | license + balance |
| Draconic Insight | REF | 📚 REF |  | [tassis/draconic-insight](https://github.com/tassis/draconic-insight) |  | идеи → EMI Compendium/Jade |

## 13. Avaritia

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| Re:Avaritia | USE | 🟢 USE_READY | modrinth: 26.1.2-1.4.2-release | [Nova-Committee/Re-Avaritia](https://github.com/Nova-Committee/Re-Avaritia) · ветки: `neo/26.1.2`, `neo/26.3` |  |  |
| Extended Crafting | USE | 🟢 USE_READY | modrinth: 8.0.3 | [BlakeBr0/ExtendedCrafting](https://github.com/BlakeBr0/ExtendedCrafting) · ветки: `26.1` |  |  |
| Ultimate Avaritia Additions | USE | 🟢 USE_READY | curseforge: Ultimate Avaritia Additions-26.1.2-2.0.0-NeoForge |  |  | почти полный recipe rebalance |
| Re:Avaritia IO | MERGE | 🧩 MERGE |  | [A8T1N/Re-Avaritia-IO](https://github.com/A8T1N/Re-Avaritia-IO) |  |  |
| Avaritia Easy | SKIP | ⛔ SKIP |  |  |  |  |
| Avaritia Universal | SKIP | ⛔ SKIP |  |  |  |  |

## 14–16. Combat

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| TaCZ Renovated | USE | 🟢 USE_READY | curseforge: tacz-1.1.8+neoforge.26.1.2.R3-hotfix2.jar | [q14433686-arch/TaCZ_Renovated](https://github.com/q14433686-arch/TaCZ_Renovated) · ветки: `26.1.2`, `26.2`, `26.3` |  | unofficial build |
| TaCZ Addon | PORT | 🛠️ PORT |  | [Mafuyu404/TACZ-addon](https://github.com/Mafuyu404/TACZ-addon) | [MehanikTMYT/TACZ-addon](https://github.com/MehanikTMYT/TACZ-addon) |  |
| TACZ NPCs | PORT | 🔒 BLOCKED_LICENSE |  | [Corrinedev/tacznpcs_refactor](https://github.com/Corrinedev/tacznpcs_refactor) |  | лицензия не указана |
| TaCZ Raycast | REF | 📚 REF |  |  |  | ARR, audit |
| Superb Warfare | PORT | ⏳ WAIT |  | [Mercurows/SuperbWarfare](https://github.com/Mercurows/SuperbWarfare) |  |  |
| Superb Extras | REF | 📚 REF |  | [thefakedevs/superb_extras](https://github.com/thefakedevs/superb_extras) |  |  |
| Superb Warfare Block Expansion | OPTIONAL | ➖ OPTIONAL |  |  |  | лицензия CC0-1.0 (общественное достояние): можно свободно портировать, включать и распространять, даже из jar без исходников. Последняя сборка 1.21.1; аддон Superb Warfare (WAIT) |
| Better Combat | USE | 🟢 USE_READY | modrinth: 3.2.2+26.1.2-neoforge | [ZsoltMolnarrr/BetterCombat](https://github.com/ZsoltMolnarrr/BetterCombat) · ветки: `26.1`, `26.2`, `26.3` |  |  |
| The Hordes | USE | 🛠️ PORT |  | [SmileycorpMC/The-Hordes](https://github.com/SmileycorpMC/The-Hordes) |  | 26.1.2 нет → PORT после spawn-control решения |
| Not Enough Creepers | SKIP | ⛔ SKIP |  |  |  | SKIP (решение 2026-10-09): на CurseForge автор запретил стороннее распространение jar (allowModDistribution=false) — ModUpdater не может раздавать мод игрокам, а сборка рассчитана на полную синхронизацию с сервера. Также: All Rights Reserved, исходников нет, сборки 26.1.2 нет |

## 17. Magic

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| Occultism | USE | 🟢 USE_READY | modrinth: 26.1.2-neoforge-1.256.1 | [klikli-dev/occultism](https://github.com/klikli-dev/occultism) · ветки: `version/26.1`, `version/26.1.1`, `version/26.1.2` |  |  |
| Theurgy | USE | 🟢 USE_READY | modrinth: 26.1.2-neoforge-1.116.0 | [klikli-dev/theurgy](https://github.com/klikli-dev/theurgy) · ветки: `version/26.1`, `version/26.1.1`, `version/26.1.2` |  |  |
| Neo Vitae | USE | 🟢 USE_READY | modrinth: 26.1.2-1.1.37 | [breakinblocks/NeoVitae](https://github.com/breakinblocks/NeoVitae) · ветки: `26.1.2` |  |  |
| Just Another Witchery Remake | USE | 🟢 USE_READY | modrinth: 0.5.15 |  |  | audit |
| Ars Nouveau | PORT | ⏳ WAIT |  | [baileyholl/Ars-Nouveau](https://github.com/baileyholl/Ars-Nouveau) |  | PORT/WATCH |
| Ars Elemental | PORT | ⏳ WAIT |  | [Lyrellion/Ars-Elemancy](https://github.com/Lyrellion/Ars-Elemancy) |  |  |
| Ars Additions | PORT | ⏳ WAIT |  | [Jarva/Ars-Additions](https://github.com/Jarva/Ars-Additions) |  |  |
| Starbuncle Mania | PORT | ⏳ WAIT |  | [Alexthw46/StarbuncleMania](https://github.com/Alexthw46/StarbuncleMania) |  |  |
| Not Enough Glyphs | PORT | ⏳ WAIT |  | [Alexthw46/NotEnoughGlyphs](https://github.com/Alexthw46/NotEnoughGlyphs) |  |  |
| Ars Technica | PORT | ⏳ WAIT |  | [zeroregard/Ars-Technica](https://github.com/zeroregard/Ars-Technica) |  |  |
| Botania | WAIT | ⏳ WAIT |  | [VazkiiMods/Botania](https://github.com/VazkiiMods/Botania) |  |  |
| Iron's Spells 'n Spellbooks | WAIT | ⏳ WAIT |  | [iron431/irons-spells-n-spellbooks](https://github.com/iron431/irons-spells-n-spellbooks) |  |  |

## 18–22. Ecology / worldgen / loot / navigation

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| Regrowth | PORT | 🧪 QA |  | [mactso/Regrowth](https://github.com/mactso/Regrowth) | [MehanikTMYT/Regrowth](https://github.com/MehanikTMYT/Regrowth) | порт 26.1.2 (forks/Regrowth, docs/PORT-REPORT-RU.md); build ✓ 2026-10-15 (neo26.1.2_regrowth_CC-25.34.8+26.1.2.jar); адаптер пилы Create ждёт Create 26.1 |
| Dynamic Trees | USE | 🟢 USE_READY | modrinth: 1.8.0-BETA04 | [DynamicTreesTeam/DynamicTrees](https://github.com/DynamicTreesTeam/DynamicTrees) · ветки: `develop/26.1.2`, `feature/26.1.2/winter_leaves` |  | финальное сравнение с OTYG |
| Oh The Trees You'll Grow | USE | 🟢 USE_READY | modrinth: 10.1.4-neoforge | [CorgiTaco/Oh-The-Trees-Youll-Grow](https://github.com/CorgiTaco/Oh-The-Trees-Youll-Grow) · ветки: `26.1.2`, `26.2`, `26.3` |  |  |
| Regions Unexplored | USE | 🟢 USE_READY | modrinth: 0.7.0+beta2-neoforge-26.1 | [Apollounknowndev/RegionsUnexplored](https://github.com/Apollounknowndev/RegionsUnexplored) · ветки: `26.1-indev` | [MehanikTMYT/RegionsUnexplored](https://github.com/MehanikTMYT/RegionsUnexplored) | upstream уже 26.1.2; наш форк — только для дельты |
| Lithostitched | USE | 🟢 USE_READY | modrinth: 1.8.0-neoforge-26.1 | [Apollounknowndev/lithostitched](https://github.com/Apollounknowndev/lithostitched) · ветки: `26.1`, `26.2`, `26.3` |  |  |
| Oh The Biomes We've Gone | USE | ⏳ WAIT |  | [Potion-Studios/Oh-The-Biomes-Weve-Gone](https://github.com/Potion-Studios/Oh-The-Biomes-Weve-Gone) · ветки: `26.1.2-Update`, `26.1.2-WIP` |  | upstream 26.1.2-WIP |
| Biomes O' Plenty | OPTIONAL | ➖ OPTIONAL | modrinth: 26.1.2.0.22 | [Glitchfiend/BiomesOPlenty](https://github.com/Glitchfiend/BiomesOPlenty) · ветки: `26.1`, `26.1.1`, `26.1.2` |  | опционален (решение 2026-10-03), сборка 26.1.2 есть; тянет Farmer's Cutting: BOP в Culinary Compendium |
| Chunky | USE | 🟢 USE_READY | modrinth: 1.5.4 | [pop4959/Chunky](https://github.com/pop4959/Chunky) |  |  |
| YUNG's Better Mineshafts | USE | 🟢 USE_READY | modrinth: 26.1.2-NeoForge-6.1.1 | [YUNG-GANG/YUNGs-Better-Mineshafts](https://github.com/YUNG-GANG/YUNGs-Better-Mineshafts) · ветки: `26.1.2` |  |  |
| YUNG's Better Dungeons | USE | 🟢 USE_READY | modrinth: 26.1.2-NeoForge-6.1.1 | [YUNG-GANG/YUNGs-Better-Dungeons](https://github.com/YUNG-GANG/YUNGs-Better-Dungeons) · ветки: `26.1.2` |  |  |
| YUNG's Better Strongholds | USE | 🟢 USE_READY | modrinth: 26.1.2-NeoForge-6.1.1 | [YUNG-GANG/YUNGs-Better-Strongholds](https://github.com/YUNG-GANG/YUNGs-Better-Strongholds) · ветки: `26.1.2` |  |  |
| YUNG's Better Ocean Monuments | USE | 🟢 USE_READY | modrinth: 26.1.2-NeoForge-5.1.1 | [YUNG-GANG/YUNGs-Better-Ocean-Monuments](https://github.com/YUNG-GANG/YUNGs-Better-Ocean-Monuments) · ветки: `26.1.2` |  |  |
| Dungeons and Taverns Mineshaft Overhaul | USE | 🟢 USE_READY | modrinth: 1+mod |  |  | датапак/мод серии Dungeons and Taverns (NovaWostra), All Rights Reserved — используем официальную сборку; 26.1.2 для NeoForge есть |
| Dungeons and Taverns Ocean Monument Overhaul | USE | 🟢 USE_READY | modrinth: v2.2+mod |  |  | датапак/мод серии Dungeons and Taverns (NovaWostra), All Rights Reserved — используем официальную сборку; 26.1.2 для NeoForge есть |
| Dungeons and Taverns | USE | 🟢 USE_READY | modrinth: 5.2.0+mod |  |  |  |
| Sparse Structures | USE | 🟢 USE_READY | modrinth: 3.1.2 | [MaxenceDC/sparsestructures](https://github.com/MaxenceDC/sparsestructures) · ветки: `26.1`, `26.2`, `26.3` |  |  |
| Lootr | USE | 🟢 USE_READY | modrinth: 1.23.38.123 | [noobanidus/lootr](https://github.com/noobanidus/lootr) · ветки: `mdg-26.1`, `mdg-26.1.2`, `mdg-26.2` |  |  |
| Better Archeology | USE | 🟢 USE_READY | modrinth: 26.1.x-1.3.9 |  |  | MIT; сборка 26.1.2 для NeoForge есть на Modrinth (better-archeology). Связан с Archaeology bridge и Stage Loot |
| Archaeology bridge | MERGE | 🧩 MERGE |  |  |  | наш, будущий модуль: связка археологии (Better Archeology) с Lost knowledge / World archive и Stage Loot — находки как фрагменты знаний и лут по стадиям прогрессии. Проект в docs/architecture.md (проектные ветки); зависит от Progression Core и Better Archeology 26.1.2 (USE✓) |
| GachaAddiction | USE | 🧪 QA |  | [Wang-Xiao-Jing/GachaAddiction](https://github.com/Wang-Xiao-Jing/GachaAddiction) | [MehanikTMYT/GachaAddiction](https://github.com/MehanikTMYT/GachaAddiction) | ключевой для Stage Loot. Порт NeoForge 26.1.2 в forks/GachaAddiction (LGPL-3.0; PORT_STATUS.md): компиляция всех интеграций, выделенный сервер Done, клиент инициализируется; зависимости портированы в forks/gacha-deps (Treasure Bags, Loot Bundles, ColorTooltips, Confluence Magic Lib). Нет Clavis (ARR, без исходников). Осталось: игровой QA (сундуки/вагонетки, анимация наград, LDLib2, FTB-награды, Lootr при перезапуске); на CurseForge allowModDistribution=false, но раздаём свою сборку из исходников (LGPL-3.0 разрешает), не файл CurseForge |
| Treasure Bags | PORT | 🧪 QA |  | [SilentChaos512/Treasure-Bags](https://github.com/SilentChaos512/Treasure-Bags) |  | MIT; зависимость GachaAddiction. Порт 26.1.2 в forks/gacha-deps/Treasure-Bags (ветка port/neoforge-26.1.2, не опубликован): компиляция, датаген, 14 типов мешков на сервере |
| Loot Bundles | PORT | 🔒 BLOCKED_LICENSE |  | [JDKDigital/lootbundles](https://github.com/JDKDigital/lootbundles) |  | зависимость GachaAddiction. LICENSE.txt = ARR: локальный порт 26.1.2 (forks/gacha-deps/lootbundles) собран, но распространять его нельзя — нужна официальная 26.1.2 от автора, его разрешение или замена (Treasure Bags покрывает похожее) |
| ColorTooltips | PORT | 🧪 QA |  | [Yanbwe/ColorTooltips](https://github.com/Yanbwe/ColorTooltips) |  | GPL-3.0; зависимость GachaAddiction. Порт 26.1.2 в forks/gacha-deps/ColorTooltips: компиляция, JUnit ✓; отрисовка крупных предметов (PiP) требует визуальной проверки |
| Confluence Magic Lib | USE | 🧪 QA |  | [Magic-team-jvav/Confluence-Magic-Lib](https://github.com/Magic-team-jvav/Confluence-Magic-Lib) · ветки: `neoforge/26.1.2` |  | MIT; зависимость GachaAddiction. У автора есть ветка neoforge/26.1.2 — собрана локально (forks/gacha-deps) |
| Clavis | USE | 🔒 BLOCKED_LICENSE |  | [Octo-Studios/clavis](https://github.com/Octo-Studios/clavis) |  | интеграция GachaAddiction (мини-игра вскрытия сундуков). Исходники найдены 2026-10-09: Octo-Studios/clavis (master, 0.2.13, только 1.21.1, Architectury + OctoLib), но mod_license = All Rights Reserved и файла LICENSE нет → свой порт раздавать нельзя. Авторы (SSKirillSS, catboybinary) активно ведут OctoLib: в Octo-Studios/octo-lib уже есть ветки 26.1.2/26.2/26.3 — вероятна официальная сборка Clavis 26.1.2. Варианты: ждать / попросить разрешение на порт. Gacha работает без Clavis; решение 2026-10-09: пользователь написал авторам и ждёт ответа о разрешении на порт |
| JourneyMap | USE | 🟢 USE_READY | modrinth: 26.1.2-6.0.10+neoforge | [TeamJM/journeymap](https://github.com/TeamJM/journeymap) |  |  |
| JourneyMap Teams | USE | 🟢 USE_READY | modrinth: 26.1.2-1.3.1+neoforge | [mysticdrew/journeymap-teams](https://github.com/mysticdrew/journeymap-teams) · ветки: `26.1.2`, `26.2`, `26.3` |  |  |
| MapFrontiers | USE | 🧪 QA | modrinth: 26.1.2-3.0.0-beta.13-neoforge |  |  | аддон JourneyMap (границы/фронтиры); политика «карта — только JourneyMap» его сохраняет. Проверить сборку 26.1.2 (refresh) |
| Nature's Compass | USE | 🟢 USE_READY | modrinth: 26.1-3.3.0-neoforge | [MattCzyr/NaturesCompass](https://github.com/MattCzyr/NaturesCompass) · ветки: `neoforge-26.1`, `neoforge-26.2` |  |  |
| Explorer's Compass | USE | 🟢 USE_READY | modrinth: 26.1-3.3.0-neoforge | [MattCzyr/ExplorersCompass](https://github.com/MattCzyr/ExplorersCompass) · ветки: `neoforge-26.1`, `neoforge-26.2` |  |  |
| Waystones | USE | 🟢 USE_READY | modrinth: 26.1.2.16+neoforge-26.1.2 | [TwelveIterations/Waystones](https://github.com/TwelveIterations/Waystones) · ветки: `26.1`, `26.2`, `26.3` |  |  |

## 31–33. CC / QoL / performance

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| ModUpdater | USE | 🧪 QA |  |  |  | собственный мод (forks/ModUpdater): один jar — выделенный сервер раздаёт набор модов по HTTP, клиент при запуске до загрузки модов приводит mods/ в полное соответствие (mirror); канал распространения сборки. Проверен dev-сервер+клиент 2026-10-08 |
| CC: Tweaked | USE | 🟢 USE_READY | modrinth: 1.120.0 | [cc-tweaked/CC-Tweaked](https://github.com/cc-tweaked/CC-Tweaked) · ветки: `mc-26.1`, `mc-26.2`, `mc-26.3` |  | upstream запрещает/ограничивает ИИ-код в PR (CONTRIBUTING) — наши ИИ-правки не отправлять в upstream |
| Advanced Peripherals | OPTIONAL | 🛠️ PORT |  | [IntelligenceModding/AdvancedPeripherals](https://github.com/IntelligenceModding/AdvancedPeripherals) |  | candidate |
| Easy Mob Spawn Control | OPTIONAL | 🟢 USE_READY | modrinth: 1.6.2 |  |  | audit для spawn-control layer |
| Simple Voice Chat | OPTIONAL | 🟢 USE_READY | modrinth: neoforge-2.6.24+26.1.2 | [henkelmax/simple-voice-chat](https://github.com/henkelmax/simple-voice-chat) · ветки: `26.1`, `26.2`, `26.3` |  |  |
| Flashback | OPTIONAL | ⛔ SKIP |  | [Moulberry/Flashback](https://github.com/Moulberry/Flashback) · ветки: `26.1`, `26.2` |  | Fabric-only; 26.1.2 есть (Modrinth 0.43.3). Проверено 2026-10-10: запуск на NeoForge возможен только через Sinytra Connector + Forgified Fabric API + Connector Extras (все есть для 26.1.2), но Flashback NeoForge Compat — только 1.21.1, а LICENSE Flashback: «Do not redistribute. All rights reserved.» → ModUpdater раздавать не может; по правилу сборки остаётся SKIP |
| Replay Mod (NeoForge-порт, вместо Flashback) | PORT | 🧪 QA |  | [ReplayMod/ReplayMod](https://github.com/ReplayMod/ReplayMod) | [forks/client-mods/ReplayMod/neoforge](https://github.com/forks/client-mods/ReplayMod/neoforge) | порт 2026-10-10: ReplayMod 2.6.27 (stable @ 4361ec95, GPL-3.0-or-later) на NeoForge 26.1.2 из вывода препроцессора upstream для 26.1; Fabric-слой заменён на NeoForge (клавиши, канал ограничений, кнопка меню, экран настроек). Необязательный jar replaymod_ffmpeg (~64 МБ): FFmpeg 8.1.2 GPL (bytedeco) для Linux/Windows x64, используется, если в системе нет ffmpeg. build ✓, клиент ✓ (кнопка Replay Viewer, распаковка и кодирование H.264). Осталось: запись мира, просмотр, рендер видео, Iris/Sodium в игре |
| Sinytra Connector | OPTIONAL | ➖ OPTIONAL | curseforge: Connector 3.0.0 beta 6 | [Sinytra/Connector](https://github.com/Sinytra/Connector) · ветки: `26.1.x` |  | MIT; есть для NeoForge 26.1.2, раздача разрешена. Прослойка для запуска Fabric-модов на NeoForge — брать только если понадобится Fabric-only мод с разрешённой раздачей (Flashback не подходит: запрет раздачи). Добавляет риск стабильности |
| Forgified Fabric API | OPTIONAL | ➖ OPTIONAL | curseforge: [26.1.2] Forgified Fabric API 0.155.3+26.1.2+3.5.9 | [Sinytra/ForgifiedFabricAPI](https://github.com/Sinytra/ForgifiedFabricAPI) · ветки: `26.1.2`, `26.2.x` |  | Apache-2.0; есть для NeoForge 26.1.2, раздача разрешена. Прослойка для запуска Fabric-модов на NeoForge — брать только если понадобится Fabric-only мод с разрешённой раздачей (Flashback не подходит: запрет раздачи). Добавляет риск стабильности |
| Connector Extras | OPTIONAL | ➖ OPTIONAL | curseforge: ConnectorExtras 2.0.2+26.1.2 | [Sinytra/ConnectorExtras](https://github.com/Sinytra/ConnectorExtras) · ветки: `26.1.x` |  | MIT; есть для NeoForge 26.1.2, раздача разрешена. Прослойка для запуска Fabric-модов на NeoForge — брать только если понадобится Fabric-only мод с разрешённой раздачей (Flashback не подходит: запрет раздачи). Добавляет риск стабильности |
| AutoTrash Slot | USE | 🔒 BLOCKED_LICENSE |  |  |  | лицензия All Rights Reserved — порт/форк только с разрешения автора; использовать можно только официальную сборку, если появится 26.1.2 |
| Olafs Relatively Placed Blocks (Unofficial Neoforge Port) | SKIP | ⛔ SKIP |  |  |  | SKIP (решение 2026-10-09): на CurseForge автор запретил стороннее распространение jar (allowModDistribution=false) — ModUpdater не может раздавать мод игрокам, а сборка рассчитана на полную синхронизацию с сервера (и у официального мода lukeolafp, и у неофициального NeoForge-порта EvolvedPhoenix). Также: Apache-2.0, исходников нет; официальный 26.1.2 только Fabric, порт NeoForge только 1.21.1. Свой порт по jar технически допустим лицензией, но конечный jar всё равно нельзя было бы брать с CurseForge — пересмотреть, если понадобится функционал |
| spark | USE | 🟢 USE_READY | modrinth: 1.10.187-neoforge | [lucko/spark](https://github.com/lucko/spark) |  |  |
| Lithium | USE | 🟢 USE_READY | modrinth: mc26.1.2-0.24.7-neoforge | [caffeinemc/lithium-fabric](https://github.com/caffeinemc/lithium-fabric) · ветки: `26.1.x`, `26.2` |  |  · профиль: `stable` |
| Sodium | USE | 🟢 USE_READY | modrinth: mc26.1.2-0.9.2-neoforge | [CaffeineMC/sodium](https://github.com/CaffeineMC/sodium) · ветки: `26.1.2/stable`, `26.2/stable` |  | upstream запрещает/ограничивает ИИ-код в PR (CONTRIBUTING) — наши ИИ-правки не отправлять в upstream · профиль: `stable` |
| FerriteCore | USE | 🧪 QA | modrinth: 9.0.0-neoforge | [malte0811/FerriteCore](https://github.com/malte0811/FerriteCore) · ветки: `26.1` |  | Optimization Compendium (forks/Optimization-Compendium, merge-modjars.py), визуальный QA сервер+клиент ✓; бенчмарк docs/optimization-recipes-2026-10-15.md · профиль: `stable` |
| ModernFix | USE | 🧪 QA | modrinth: 5.27.24+mc26.1.2 | [embeddedt/ModernFix](https://github.com/embeddedt/ModernFix) · ветки: `26.1` |  | Optimization Compendium (forks/Optimization-Compendium, merge-modjars.py), визуальный QA сервер+клиент ✓; бенчмарк docs/optimization-recipes-2026-10-15.md · профиль: `stable` |
| ImmediatelyFast | USE | 🟢 USE_READY | modrinth: 1.15.3+26.1-neoforge | [RaphiMC/ImmediatelyFast](https://github.com/RaphiMC/ImmediatelyFast) · ветки: `26.1`, `26.2`, `26.3` |  |  · профиль: `stable` |
| Entity Culling | USE | 🟢 USE_READY | modrinth: 1.11.3 | [tr7zw/EntityCulling](https://github.com/tr7zw/EntityCulling) |  | PR также подпадают под правило Modrinth о раскрытии ИИ-контента; upstream запрещает/ограничивает ИИ-код в PR (CONTRIBUTING) — наши ИИ-правки не отправлять в upstream · профиль: `stable` |
| More Culling | USE | 🟢 USE_READY | modrinth: 1.7.3 | [fxmorin/moreculling](https://github.com/fxmorin/moreculling) · ветки: `26.1` |  |  · профиль: `stable` |
| I'm Fast | USE | 🟢 USE_READY | modrinth: 1.0.3 | [Gabriel-Hiss/Im-Fast](https://github.com/Gabriel-Hiss/Im-Fast) · ветки: `26.1/Neoforge`, `26.1.1/Neoforge`, `26.1.2/Neoforge` |  |  |
| Iris | USE | 🟢 USE_READY | modrinth: 1.11.4+26.1-neoforge | [IrisShaders/Iris](https://github.com/IrisShaders/Iris) · ветки: `26.1`, `26.2`, `26.3` |  |  |
| Distant Horizons | USE | 🟢 USE_READY | modrinth: 3.3.3-26.1.2 | [distant-horizons-team/distant-horizons](https://gitlab.com/distant-horizons-team/distant-horizons) |  |  |
| C2ME | USE | 🧪 QA | modrinth: 0.4.0-alpha.0.100+26.1.2 | [RelativityMC/C2ME-fabric](https://github.com/RelativityMC/C2ME-fabric) · ветки: `dev/aprilfools/26w14a`, `dev/26.1.0`, `dev/26.1.1` |  | NeoForge-артефакт 26.1.2 есть (c2me-neoforge 0.4.0-alpha). Блокер — совместимость с Regions Unexplored, BWG, YUNG, Lithostitched, MineColonies, Structurize, Create, Chunky, ScalableLux · профиль: `experimental` |
| FTB Backups 3 | USE | 🧪 QA |  | [FTBTeam/FTB-Backups-3](https://github.com/FTBTeam/FTB-Backups-3) |  | проверить сборку 26.1.2 |
| ServerCore | USE | 🧪 QA | modrinth: 1.5.19+26.1.2 | [Wesley1808/ServerCore](https://github.com/Wesley1808/ServerCore) · ветки: `ver/26.1`, `ver/26.2`, `ver/26.3` |  | Optimization Compendium (forks/Optimization-Compendium, merge-modjars.py), визуальный QA сервер+клиент ✓; бенчмарк docs/optimization-recipes-2026-10-15.md |
| In Control! | PORT | 🧪 QA |  | [McJtyMods/InControl](https://github.com/McJtyMods/InControl) | [forks/InControl](https://github.com/forks/InControl) | MIT; бэкпорт 26.2_neo → 26.1.2 другим агентом (ветка port/26.1.2, PORTING.md, 2026-10-12): jar incontrol-26.1.2-11.0.0-backport.1.jar; Serene Seasons/Lost Cities — опционально. Игровой QA впереди · профиль: `stable` |
| BadOptimizations | USE | 🟢 USE_READY | modrinth: 2.4.1 | [ItsThosea/BadOpitmizations](https://github.com/ItsThosea/BadOpitmizations) · ветки: `26.1`, `26.2`, `26.3` |  | Client micro-optimizations / lightmap cache · профиль: `stable` |
| FastSuite | USE | 🧪 QA | modrinth: 26.1.2-7.0.0 | [Shadows-of-Fire/FastSuite](https://github.com/Shadows-of-Fire/FastSuite) · ветки: `26.1` |  | поиск рецептов ×12–19, результаты = ваниль; Optimization Compendium (forks/Optimization-Compendium, merge-modjars.py), визуальный QA сервер+клиент ✓; бенчмарк docs/optimization-recipes-2026-10-15.md · профиль: `stable` |
| FastWorkbench | USE | 🧪 QA | modrinth: 26.1.2-10.0.0 | [Shadows-of-Fire/FastWorkbench](https://github.com/Shadows-of-Fire/FastWorkbench) · ветки: `26.1` |  | shift-craft ×25, компоненты/без дюпа ✓; Optimization Compendium (forks/Optimization-Compendium, merge-modjars.py), визуальный QA сервер+клиент ✓; бенчмарк docs/optimization-recipes-2026-10-15.md · профиль: `stable` |
| FastFurnace | USE | 🧪 QA | modrinth: 26.1.2-10.0.0 | [Shadows-of-Fire/FastFurnace](https://github.com/Shadows-of-Fire/FastFurnace) · ветки: `26.1` |  | официальный держит устаревший рецепт после /reload — fleet-фикс 10.0.0-fleet.1 (инвалидация по загрузке данных); выигрыша MSPT не измерено; Optimization Compendium (forks/Optimization-Compendium, merge-modjars.py), визуальный QA сервер+клиент ✓; бенчмарк docs/optimization-recipes-2026-10-15.md · профиль: `stable` |
| Clumps | USE | 🧪 QA | modrinth: 26.1.2.1 | [jaredlll08/Clumps](https://github.com/jaredlll08/Clumps) · ветки: `26.1`, `26.1.1`, `26.1.2` |  | совместим с ServerCore (тот лишь настраивает ванильный merge); Optimization Compendium (forks/Optimization-Compendium, merge-modjars.py), визуальный QA сервер+клиент ✓; бенчмарк docs/optimization-recipes-2026-10-15.md · профиль: `stable` |
| Alternate Current | USE | 🧪 QA | modrinth: neoforge-mc26.1-1.9.0 | [SpaceWalkerRS/alternate-current](https://github.com/SpaceWalkerRS/alternate-current) · ветки: `26.1`, `26.2`, `neoforge-26.1` |  | в Optimization Compendium (forks/Optimization-Compendium, merge-modjars.py), визуальный QA сервер+клиент ✓; бенчмарк docs/optimization-recipes-2026-10-15.md; регрессии с Create/TFMG ещё не проверены · профиль: `experimental` |
| ScalableLux | USE | 🧪 QA | modrinth: 0.3.0-alpha.0.18+26.1.2 | [RelativityMC/ScalableLux](https://github.com/RelativityMC/ScalableLux) · ветки: `backports/26.1.2`, `port/neoforge/26.1.0`, `port/neoforge/26.1.2` |  | Освещение/генерация чанков; проверять вместе с C2ME/worldgen · профиль: `experimental` |
| C2ME OpenCL | OPTIONAL | 🧪 QA | modrinth: 0.4.0-alpha.0.100+26.1.2 |  |  | Experimental GPU worldgen; требует C2ME, Java 25; ScalableLux рекомендуется. Не baseline · профиль: `experimental-gpu` |
| Dynamic FPS | OPTIONAL | 🟢 USE_READY | modrinth: 3.11.7 | [juliand665/Dynamic-FPS](https://github.com/juliand665/Dynamic-FPS) · ветки: `26.1`, `26.2` |  | Client-only; снижает нагрузку в фоне/свёрнутом окне |
| AI Improvements | OPTIONAL | 🧪 QA | modrinth: 0.5.4 | [BuiltBrokenModding/AI-Improvements](https://github.com/BuiltBrokenModding/AI-Improvements) · ветки: `26.1.1`, `26.3` |  | Только после сравнения с Lithium + ColonyPathingEdition + Hordes |
| Neruina | USE | 🟢 USE_READY | modrinth: 3.3.3 | [Benjamin-Norton/Neruina](https://github.com/Benjamin-Norton/Neruina) |  | Защита мира от ticking entity/block/item crashes · профиль: `stable` |
| Observable Remake | REF | 🟢 USE_READY | curseforge: Observable-Remake-V1.0.3-NeoForge-26.1.2.74.jar |  |  | Dev/stress-server profiler для entities/block entities/chunks; дополняет spark. Только CurseForge |
| Packet Fixer | USE | 🟢 USE_READY | modrinth: 3.3.4 | [TonimatasDEV/PacketFixer](https://github.com/TonimatasDEV/PacketFixer) · ветки: `dev/26.1` |  | Стабильность для больших NBT/packet/payload/timeouts · профиль: `stable` |

## 33a. Startup / bootstrap и собственные performance-модули

| Мод | План | Статус | 26.1.2 neoforge | Upstream | Наш форк | Заметки |
|---|---|---|---|---|---|---|
| quick pack | USE | 🟢 USE_READY | modrinth: neoforge-1.5.1+26.1.2 | [DrexHD/quick-pack](https://github.com/DrexHD/quick-pack) · ветки: `26.1` |  | Ускоряет чтение ZIP datapack/resourcepack; полезен при огромном числе assets/ и data/ · профиль: `stable` |
| Carbonfast | USE | 🧪 QA | modrinth: 0.1.0-26.1.2 | [0x1bd/Carbon](https://github.com/0x1bd/Carbon) · ветки: `0.1.0-26.1.2` |  | Client-only; откладывает часть resource-loading за main menu. Проверить Create/EMI/model reload · профиль: `experimental` |
| Ksyxis | OPTIONAL | 🧪 QA | modrinth: 1.4.6 | [VidTu/Ksyxis](https://github.com/VidTu/Ksyxis) |  | Ускоряет вход в мир, убирая часть spawn-chunk загрузки; проверить FTB Chunks/Create/MineColonies chunkloading · профиль: `experimental` |
| HyperLaunch | REF | 📚 REF |  |  |  | Молодой ARR-мод; только audit/reference, не baseline. 0.1.0, 26.1.2 NeoForge |
| FastCraft (1.7.10) | REF | 📚 REF |  |  |  | ARR, закрытый: код не берём; разбор покрытия современными модами — forks/Optimization-Compendium/README.md (пробелов, требующих своего кода, нет) |
| Modpack Performance Core | MERGE | 🧩 MERGE |  |  |  | наш, будущий модуль: pack-specific caches, dirty recomputation, network batching, compat profiles, benchmarks; не заменяет Sodium/Lithium |
| Modpack Performance Bootstrap | MERGE | 🧩 MERGE |  |  |  | наш, будущий модуль: early boot profiler, persistent mod/resource indexes, cache fingerprinting, deferred initialization, optional CDS |
