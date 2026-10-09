# EMI: варианты ядра и аддоны — разбор (2026-10-10)

Сборка — только EMI (JEI нет; в нашем форке EMI слой совместимости с JEI удалён, `d94f23a7`).
Источник списка — запрос владельца. Данные — GitHub API / CurseForge API на 2026-10-10.

Обозначения: **PORT** — брать в сборку (порт/сборка из исходников), **DONOR** — брать идеи/код в наш форк
(EMI или профильный мод), **IDEA** — только идея (лицензия не даёт брать код / нет исходников), **SKIP** — не нужно.
Код из ARR/без лицензии не копируем; AGPL/GPL-код в MIT-форк EMI не вносим — только clean-room по описанию.

## 1. Ядро EMI

| Проект | Лицензия | Версии | Решение |
|---|---|---|---|
| [Pandaismyname1/SEMI](https://github.com/Pandaismyname1/SEMI) | MIT | 26.1 / 26.2 / 26.3 (NeoForge+Fabric), 1.1.24 | **DONOR → кандидат в upstream** нашего EMI: drop-in (mod id `emi`, тот же API), ведётся под новые версии. Сравнить с нашим `work/26.1.2-native-emi`, забрать фиксы; решить, переходим ли на него как upstream (тогда наши правки — патчами поверх). |
| [link-fgfgui/emi](https://github.com/link-fgfgui/emi) | MIT | 26.1 | база SEMI — смотреть через SEMI |
| [evanbones/Reliable-EMI](https://github.com/evanbones/Reliable-EMI) | MIT | 1.21.1 | **DONOR** настраиваемых QoL-функций |
| [StarskyXIII/Collapsible_Groups](https://github.com/StarskyXIII/Collapsible_Groups) | MIT | **26.1.2** | **PORT** (сворачиваемые группы в списке) |
| [bro-know-my-org/BroKnowMyEmiFolder](https://github.com/bro-know-my-org/BroKnowMyEmiFolder) | MIT | 1.21.1 | DONOR (папки избранного); [EMI Collections](https://www.curseforge.com/minecraft/mc-mods/emi-collections) — то же, без исходников → IDEA |
| [Antonback/EMI-Recipe-HUD](https://github.com/Antonback/EMI-Recipe-HUD) | MIT | 1.21.1 | DONOR (рецепт на HUD); [EMI Recipe Pin](https://www.curseforge.com/minecraft/mc-mods/emi-recipe-pin) — без исходников → IDEA |
| [yongaishide/EMI-Swift-Copy](https://github.com/yongaishide/EMI-Swift-Copy-1.21.1) | MIT | 1.21.1 | DONOR (копировать JSON рецепта / id — для разработки датапаков) |
| [starforcraft/EMI-Recipe-Sharing](https://github.com/starforcraft/EMI-Recipe-Sharing) | MIT | 1.21.1 | DONOR (рецепт в чат) |
| [CIRCLESTAR0523/emi-highlights-plus](https://github.com/CIRCLESTAR0523/emi-highlights-plus) | MIT | main | DONOR (подсветка материалов в хранилищах) |
| [Mango-Clark/emi_recipeforest](https://github.com/Mango-Clark/emi_recipeforest) | MIT | 1.21 | DONOR (несколько рецептов в дереве) |
| [pSUNSET/JustEnoughFilters](https://github.com/pSUNSET/JustEnoughFilters) | MIT | **26.1.2** | **PORT** (фильтр одним кликом) |
| [cotrin8672/ItemIndicator](https://github.com/cotrin8672/ItemIndicator) | MIT | ≤1.21.4 | DONOR (метка новых предметов) |
| [murphy-slaw/emi-discovery](https://github.com/murphy-slaw/emi-discovery) | MIT | 1.21.1 | по желанию: меняет геймплей (рецепты открываются по мере находок) |
| [Chatterjay/EmiAccelerator](https://github.com/Chatterjay/EmiAccelerator) | AGPL-3.0 | main | **IDEA (clean-room)**: кэш списка стаков на диск + построение поискового индекса в фоне (перезагрузка EMI ~40 → ~14 с) — для нашей большой сборки ценно |
| [txnimc/DistractionFreeRecipes](https://github.com/txnimc/DistractionFreeRecipes) | MIT | только `template` | SKIP (пустой шаблон); [Quiet Recipes](https://www.curseforge.com/minecraft/mc-mods/quiet-recipes) — без исходников → IDEA |
| JEMI, More Bookmarks (раздача запрещена), EMI «with a single edit», Slate Crafting, Petrichor, Amisearch | — | 1.21.1 | IDEA (нет исходников) |
| clo3eX/EMI-QoL-Tweaks, ConcerroX/emi-plus-plus, lingmu0/jei-plus-plus, wachipayox/FilterStamp | ARR / без лицензии | — | IDEA |
| [Nolij/TooManyRecipeViewers](https://github.com/Nolij/TooManyRecipeViewers) | OSL-3.0 | 1.21.1 | отложено: JEI-плагины поверх EMI без JEI. Нужен, только если захотим JEI-only аддоны (JEIWorldGen и т. п.) |
| BlueSheep2804/ModDisabler | MIT | — | SKIP (JEI в сборке нет) |
| ashleywr/AutomatedMaterialsIndex | MIT | ветка порта 26.1.2 | SKIP (другой просмотрщик рецептов) |

## 2. Интеграции с модами сборки

| Проект | Лицензия | Версии | Решение |
|---|---|---|---|
| [GeneraBlack/AE2Colonies](https://github.com/GeneraBlack/AE2Colonies) | MIT | 1.21.1 | **PORT** (склад MineColonies ↔ сеть AE2; в сборке оба) |
| [Mrbysco/EMIProfessions](https://github.com/Mrbysco/EMIProfessions) | MIT | main | **PORT** (рабочие места профессий) |
| [yanny7/AdvancedLootInfo](https://github.com/yanny7/AdvancedLootInfo) | MIT | **26.1.2** | **PORT** (лут-таблицы и торговля жителей; закрывает и EMI Trades Reborn — у того нет исходников) |
| [Minecolonies EMI Integration](https://www.curseforge.com/minecraft/mc-mods/minecolonies-emi-integration) | ? (нет исходников) | 1.21.1 | IDEA: экспорт нужных материалов стройки в EMI — сделать в нашем форке MineColonies |
| [MI-Multiblock-EMI](https://www.curseforge.com/minecraft/mc-mods/mi-multiblock-emi) | нет исходников | 1.21.1 | IDEA: 3D-просмотр мультиблоков MI в EMI (в наш форк MI) |
| sprocketaudio/Universal-Multiblock-Viewer | ARR | — | IDEA |
| [Evolved Mekanism JEI/EMI Compat](https://www.curseforge.com/minecraft/mc-mods/evolved-mekanism-jei-emi-compat) | нет исходников | 1.21.1 | проверить, есть ли проблема с тегами в нашем порте Evolved Mekanism; если есть — чинить в форке |
| [zaixiayesheng/Ae2EmiQuickFill](https://github.com/zaixiayesheng/Ae2EmiQuickFill) | MIT | 1.21.1 | DONOR / PORT (Shift-клик рецепта → терминал AE2) |
| [link-fgfgui/EMI-Patternizer](https://github.com/link-fgfgui/EMI-Patternizer) | LGPL-3.0 | 1.20.1 | DONOR (автокодирование шаблонов AE2 из дерева рецептов) |
| [IN-Nedev/emiautocrafting-neoforge](https://github.com/IN-Nedev/emiautocrafting-neoforge) | GPL-3.0 | 1.21.1 | по желанию (клиентский рекурсивный крафт) |
| mc-myo-s-mod/AE2-Tangible-Bookmarks | LGPL-3.0 | 1.21.1 | проверить поддержку EMI (описан для закладок JEI) |
| Chatterjay/EmiLink | AGPL-3.0 | — | IDEA (EMI ↔ AE2) |
| programmer3481/Ae2-Emi-Plugin | MIT | 1.20.1 | SKIP (бэкпорт; в AE2 26.1 свой плагин) |
| [syukoGit/EMICreateCompat](https://github.com/syukoGit/EMICreateCompat), [LIUKRAST/EmiCreateSchematics](https://github.com/LIUKRAST/EmiCreateSchematics) | MIT | 1.21.x | после QA Create |
| [Mackery6969/EMI-Compat](https://github.com/Mackery6969/EMI-Compat) | MIT | main | проверить, какие моды покрывает |
| [Kneelawk/extra-mod-integrations](https://github.com/Kneelawk/extra-mod-integrations) | CC0 | 1.21.1 | **DONOR** (EMI-поддержка многих модов; CC0 — код можно брать свободно) |
| [Crafting Station Multitier](https://www.curseforge.com/minecraft/mc-mods/crafting-station-multitier) | нет исходников, раздача ✓ | **26.1.2 NeoForge** | по желанию — готовый jar |
| Leclowndu93150/Crafting-Station-JEI-Edition | без лицензии | — | SKIP |
| MeiyuanaQ/EMISophisticatedBackpacks | MIT | — | SKIP (Sophisticated Backpacks нет в сборке) |
| MegaSniper566/EMIBBLCompat | ARR | — | SKIP |

## 3. Информационные (эффекты, чары, генерация, разведение)

| Проект | Лицензия | Версии | Решение |
|---|---|---|---|
| [Suel-ki/UniversalEnchantmentInfo](https://github.com/Suel-ki/UniversalEnchantmentInfo) | MIT | **26.1.2** | **PORT** (Enchant Details for EMI, EMI_enchanting → не нужны) |
| [Christofmeg/JustEnoughBreeding](https://github.com/Christofmeg/JustEnoughBreeding) | MIT | **26.1.2** | **PORT** |
| [Buuz135/SmithingTemplateViewer](https://github.com/Buuz135/SmithingTemplateViewer) | MIT (по mods.toml, файла LICENSE нет) | **26.1.2** | **PORT** |
| [~flamarine/emiffect](https://git.sr.ht/~flamarine/emiffect) | MIT | stonecutter (NeoForge с 1.20.6) | **PORT** — эффекты зелий в EMI. Клонируется по HTTPS, `git-email` не нужен |
| MehVahdJukaar/JustEnoughEffectDescriptions | код GPL-3, ассеты ARR | 26.1.2 | альтернатива emiffect; из-за ARR-ассетов — только если emiffect не подойдёт |
| [Abbie5/emi-ores](https://github.com/Abbie5/emi-ores) | LGPL-3.0 | 1.21 | **PORT** (генерация руд); AuroraCrimsonRose/emi_ore_gen (MIT) — запасной |
| [thebarracksrat/EMI-Structures](https://github.com/thebarracksrat/EMI-Structures) | GPL-3.0 | 1.21.1 | по желанию (где генерируются структуры) |
| [Recipe Item Sync](https://www.curseforge.com/minecraft/mc-mods/recipe-item-sync) | нет исходников, раздача ✓ | **26.1.2** | по желанию — готовый jar (предметы/рецепты из датапаков сразу видны в EMI) |
| Larsens-Mods/JEIWorldGen | GPL-3.0 | 26.1 | только через TMRV (JEI-only) |
| hp3081925122/JEI-Biome, JEI-Structures; JDKDigital/jearchaeology | ARR | — | SKIP (JEI-only, ARR; археологию закрывает наш Archaeology bridge) |
| nvb-uy/Item_Obliterator | AGNYA (своя, «All rights reserved unless explicitly stated») | — | SKIP; убирать предметы — через KubeJS / теги `c:hidden_from_recipe_viewers` |

## Предлагаемый порядок

1. SEMI ↔ наш EMI: дифф, забрать фиксы, решить вопрос upstream.
2. Готовые под 26.1.2 (почти только сборка): AdvancedLootInfo, UniversalEnchantmentInfo, JustEnoughBreeding,
   SmithingTemplateViewer, Collapsible Groups, JustEnoughFilters.
3. Порты с 1.21.1: AE2Colonies, EMIProfessions, emiffect, emi-ores, Ae2EmiQuickFill.
4. Доноры в наш EMI (clean-room там, где лицензия не MIT): кэш/фоновый индекс (идея EmiAccelerator), HUD рецепта,
   папки, копирование JSON, рецепт в чат.

## Сравнение: наш EMI / SEMI / JEI / TMRV (2026-10-10)

- **Наш EMI** (`work/26.1.2-native-emi`, 4524a4bf) = порт link-fgfgui @ cdf2a46f (2026-07-18) + удаление JEMI + API
  `EmiApi.getRecipeLookupStack()` (нужен Domum Ornamentum). Upstream EMI — по 2026-04-28 (нет 14 коммитов, в т.ч.
  1.1.23/1.1.24, global mixin, API «все рецепты станка», теги по всем реестрам).
- **SEMI** (`26.1`, 151a6c88) = тот же порт link-fgfgui + upstream по 2026-08-17 + 24 коммита исправлений порта
  (тег-иконки, тинты, скриншоты рецептов, /give, камнерез, синхронизация рецептов на не-NeoForge серверах, JEMI под
  JEI 29.40, ленивое разбиение текста в EmiInfoRecipe — то же, что наш фикс EMI↔AE2). Собран на NeoForge .109;
  JEI — необязательная зависимость (JEMI спит без JEI). Сеть EMI теперь с версией канала: клиент и сервер должны иметь
  одну сборку. MIT, сделан с ИИ (открыто указано).
- **JEI** 29.43.0.107 (26.1.2, 2026-10-05; ветки до 26.3) — активно развивается. В сборку не берём (только EMI);
  с SEMI можно поставить ради JEI-only аддонов через JEMI, но это второй индекс и лишняя нагрузка.
- **TMRV** — только 1.20.1 Forge / 1.21.1 NeoForge, активность до 2026-08-20, OSL-3.0, сам несёт JEI API (19.x).
  Под 26.1 нет; порт большой. JEI-only аддоны из списка почти все ARR → TMRV не нужен.

**Решение (предложение):** перевести наш EMI на SEMI `26.1` как upstream: поверх — только `getRecipeLookupStack`
(для Domum), NeoForge .114, наш фикс EmiInfoRecipe снять (в SEMI уже есть). JEMI оставить (без JEI неактивен).
