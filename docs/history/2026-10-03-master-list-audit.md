# Minecraft 26.1.2 — master-list сборки, актуализация 2026-10-03

Основа — master-list от 2026-10-02 (решения пользователя сохранены). Что изменено:
статусы сверены с фактами на 2026-10-03, добавлены источники, лицензии и состояние наших портов.

Источники проверки:
- **Modrinth API**: есть ли версия `neoforge` + `26.1.2` (колонка «NF 26.1.2»);
- **GitHub API**: ветки 26.x у upstream, лицензия, дата последнего push;
- **локальные порты**: `/root/home/forks/*`, `forks/ae-stack`, `forks/colonial-addons`, `forks/worktrees`,
  `forks/port-scaffolds/*/port.json`, `mod-upstream-watch/config/watchlist.yaml` (97 записей).

Новые обозначения поверх исходных (USE / PORT / REBASE / MERGE / REF / WAIT / OPTIONAL / SKIP):

- **USE✓** — у мода есть официальная сборка neoforge 26.1.2. Портировать не нужно, только QA.
- **PORT→REBASE** — в roadmap стоял PORT, но upstream уже ведёт ветку 26.x. Не портируем с нуля, а
  синхронизируемся с этой веткой.
- **BLOCKED-LIC** — портирование упирается в лицензию (ARR, нестандартная лицензия или её отсутствие). Нужно
  разрешение автора; форк ради правок допустим, распространение без разрешения — нет.
- **FORKED** — форк уже есть в аккаунте MehanikTMYT; **FORK-NEW** — форк создан в этом проходе.

> `Character & Wardrobe` не входит в этот список — это отдельный проект.

---

## 1. Базовое ядро

| Компонент | Решение 10-02 | Факт 10-03 | Итог |
|---|---|---|---|
| Minecraft 26.1.2 / NeoForge 26.1.2.x / Java 25 | база | Create-порт собран на NeoForge **26.1.2.100**; fleet baseline был 26.1.2.81 | **выровнять baseline** (решение пользователя) |
| EMI | USE | официальной 26.1.2 нет; наш форк `MehanikTMYT/emi` (`work/26.1.2-native-emi`, 1.1.24-4524a4bf) уже используется Create | **USE (наш форк)** |
| Jade | USE | NF 26.1.2 ✓ (26.1.11) | USE✓ |
| KubeJS | USE | NF 26.1.2 ✓ (8.0.6) | USE✓ |
| FTB Quests / Teams / Chunks / Ranks / XMod Compat | USE | публикуются только на CurseForge. В dev-рантайме Create уже работают FTB Chunks 26.1.2.6, Teams 26.1.2.4, Library 26.1.2.6. Quests / Ranks / XMod — **проверить CF** | USE; Quests/Ranks/XMod — проверить |
| Modonomicon | optional | NF 26.1.2 ✓ (2.16.0) | USE✓ (optional) |
| Storage Drawers | USE | NF 26.1.2 ✓ | USE✓ |

## 2. Create ecosystem

| Компонент | Решение 10-02 | Upstream / лицензия / 26.x | Итог |
|---|---|---|---|
| **Create** | наш порт → финальный QA | `MehanikTMYT/Create-26.1.2` (cloud/create-26.1.2-prep). Идёт финальный клиентский QA, найдено и исправлено 15+ runtime-багов (см. `worktrees/create-26.1.2/work/final-client-qa/NOTES.md`) | **QA в работе** |
| TFMG | PORT, высокий | DrMango14/Create-The_Factory_Must_Grow, ветка 1.21.1, лицензия MIT-NON-AI (custom), 26.x нет | **PORT, FORK-NEW** (лицензию учесть при публикации) |
| The Factory Must Work! | REF/audit | FluffyCommando/The-Factory-Must-Work, MIT; зеркало есть в watch | REF (форк не нужен) |
| Steam 'n' Rails | PORT | Layers-of-Railways/Railway, LGPL-3.0, по умолчанию 1.20/dev, 26.x нет | **PORT, FORK-NEW** |
| Hypertubes | PORT | PedroRok/CreateHypertubes, Apache-2.0 | **PORT, FORK-NEW** |
| Create Big Cannons | PORT | Cannoneers-of-Create/CreateBigCannons, custom license | **PORT, FORK-NEW** (лицензию учесть) |
| Enchantment Industry | PORT | DragonsPlusMinecraft/CreateEnchantmentIndustry, LGPL-3.0; на Modrinth 26.1.2 есть, но **не neoforge** | **PORT, FORK-NEW** |
| Create: Connected | PORT | hlysine/create_connected, AGPL-3.0 | **PORT, FORK-NEW** |
| Copycats+ | permission/official | copycats-plus/copycats, **ARR** | **BLOCKED-LIC**, без форка до разрешения |
| Integrated Farming | PORT | DragonsPlusMinecraft/CreateIntegratedFarming, LGPL-3.0 | **PORT, FORK-NEW** |
| Factory Logistics | PORT | zznty/CreateFactoryLogistics, **ARR** | **PORT + BLOCKED-LIC**, FORK-NEW только для локальной работы |
| Railways Navigator | PORT | MisterJulsen/Create-Train-Navigator, GPL-3.0, ветка 1.20.1 | **PORT, FORK-NEW** |
| Automotives | USE/QA | исходников нет, ARR, сборки 26.1.2 нет | **WAIT** — USE невозможен (нет 26.1.2), порт невозможен (нет исходников) |
| Central Kitchen | PORT, если есть FD | LGPL; Farmer's Delight в списке не утверждён | WAIT (решение по FD) |
| Slice & Dice | OPTIONAL | custom license | OPTIONAL, BLOCKED-LIC |
| Create: Atomic | OPTIONAL PORT | mrh0/createatomic, MIT | OPTIONAL (после balance audit) |
| Create: Heat | OPTIONAL | ffSupver/CreateHeat, GPL-3.0 | OPTIONAL |
| Diesel Generators | OPTIONAL/REF | MIT | REF |
| Interiors / Bells & Whistles / Deco | OPTIONAL | MIT / GPL / CC0 (репо переехали к `aesefficio`) | OPTIONAL |
| Create Mob Farming | OPTIONAL | на Modrinth не найден | OPTIONAL, источник не найден |
| Create Jetpack | permission/свой аналог | PssbleTrngle/CreateJetpack, custom license | BLOCKED-LIC → свой аналог |
| **Create Compendium** — Power Loader | MERGE | hlysine/create_power_loader (NOASSERTION; на Modrinth MIT) | MERGE (донор, форк не нужен) |
| Train Perspective | MERGE | der-fruhling/create-train-perspective, MIT | MERGE |
| Trading Floor | optional MERGE | cakeGit/Create-Trading-Floor, MIT, 1.20.1 | optional MERGE |
| Crafts & Additions / New Age / Constellation | REF | MIT / BSD / Constellation на Modrinth не найден | REF |

## 3. Hybrid Kinetics

Собственная система внутри Create Compendium; решение 10-02 не меняется. Готовых входов уже два:
- Ender IO (NF 26.1.2 ✓) и Mekanism (upstream-ветки 26.1/26.2/26.3) — FE/heat providers для адаптеров;
- в `port-scaffolds/mekanism-tfmg-compat` лежит скелет TFMG↔Mekanism.

## 4. Modern Industrialization

| Компонент | Решение 10-02 | Факт | Итог |
|---|---|---|---|
| Modern Industrialization | REBASE/FINISH | AztechMC/Modern-Industrialization, MIT, **upstream-ветка `port/26.1`** | **REBASE на `port/26.1`, FORK-NEW** |
| Tesseract API | USE/QA | NF 26.1.2 ✓ (1.13.5-alpha), ветка 26.1.2 | USE✓ |
| Extended Industrialization | PORT | Swedz/Extended-Industrialization, MIT | **PORT, FORK-NEW** |
| Industrialization Overdrive | PORT | Phantom-n-Co/Industrialization-Overdrive, MIT | **PORT, FORK-NEW** |
| Yet Another Industrialization | PORT | Luligabi1/YetAnotherIndustrialization, Apache-2.0 (на GitHub NOASSERTION) | **PORT, FORK-NEW** |
| MI Tweaks | MERGE | Swedz/MI-Tweaks, MIT | MERGE (форк не нужен) |
| MI Sound Addon | MERGE после license | на Modrinth не найден | ждёт источника |
| MI Hand Crank Power | REF/MERGE | ARR, исходников нет | REF (только идея) |

## 5. Mekanism

| Компонент | Решение 10-02 | Факт | Итог |
|---|---|---|---|
| Mekanism (+ Generators / Tools / Additions) «Version Locked» | USE/forensic QA | официальный mekanism/Mekanism, MIT, **ветки 26.1 / 26.2 / 26.3** | USE + обязательный provenance audit: сверить «VL»-сборки с официальной веткой 26.1 |
| Applied Mekanistics | PORT, высокий | AppliedEnergistics/Applied-Mekanistics, LGPL-3.0, dev/1.21.1, 26.x нет | **PORT, FORK-NEW** |
| Mekanism Extras / Evolved / Evolved Extras | OPTIONAL | Extras: 1.20.1. Evolved: git-em.iglee.fr | OPTIONAL |
| Mekanism: More Machine | OPTIONAL PORT | lostmyself8/Mekanism-MoreMachine, **ветка 26.1 есть** | OPTIONAL, **PORT→REBASE/WAIT** |
| TFMG↔Mekanism | MERGE | scaffold `mekanism-tfmg-compat` | MERGE |

## 6. Ender IO

| Компонент | Факт | Итог |
|---|---|---|
| Ender IO | NF 26.1.2 ✓ (v9.0.6-alpha), upstream-ветки 26.1/26.3 | USE✓ (alpha — QA) |
| Endergy | Team-EnderIO/Endergy, ветка 26.1 (Modrinth выдал не тот проект) | USE/QA по ветке 26.1 (проверить релиз) |
| Ender IO: Evolution | NF 26.1.2 ✓ (4.0.2), ARR | OPTIONAL USE✓ |

## 7. AE2

| Компонент | Факт | Итог |
|---|---|---|
| Applied Energistics 2 | NF 26.1.2 ✓ (26.1.13-beta); наш порт `forks/ae-stack/core/Applied-Energistics-2` (633 dirty) | USE✓ upstream; наш fork — сверить, что ещё нужно сверх upstream (security/identity rounds 25–32) |
| AdvancedAE | NF 26.1.2 ✓ (26.1.7); FORKED | USE✓ |
| Expanded AE (expandedae, не путать с ExtendedAE) | наш порт `worktrees/expandedae-26.1.2` | REBASE/QA |
| ExtendedAE (extendedae, GlodBlock) | CurseForge: ExtendedAE-26.1-1.0.4-neoforge; upstream `26.1.2-neoforge` | USE✓ |
| MEGA Cells | 62832/MEGACells, **ветка 26.1** | **PORT→REBASE/WAIT** |
| AE2 Things | ProjectET/AE2Things — только Fabric, без активности с 2025-02 | **источник под вопросом** (Neo-версии нет) |
| Better P2P | LasmGratel/BetterP2P, GPL-3.0, 1.21 | **PORT, FORK-NEW** |
| Applied Botanics | только 1.20.1; нужен лишь при Botania | WAIT (Botania) |
| AE Compendium: Polymorph, Construction Sticks, Building Gadgets | FORKED: polymorph, ConstructionSticks (26.1), BuildingGadgets2, Applied-Construction-Sticks (26.1.2), PolymorphicEnergistics, GadgetsmeNetwork; Construction Sticks NF 26.1.2 ✓ | MERGE как запланировано |

## 8–11. MineColonies

| Компонент | Наш порт | Итог |
|---|---|---|
| BlockUI → Domum Ornamentum → Structurize → Multi-Piston → MineColonies | FORKED, рабочие ветки 26.1.2: BlockUI `work/26.1.2`, Domum `work/26.1.2-native-emi-plugin`, Structurize `version/26.1.2---port`, Piston-Unlimited `port/26.1`, MineColonies `port/26.1` | sync → rebase → runtime (как в roadmap). У upstream Domum есть своя `port/26.1`, у BlockUI — `port/26` — **сверить с ними** |
| Trade Post | FORKED `colonial-addons/mctradepost-retro` `port/26.1.2` (585 dirty) | REBASE |
| Warehouse Workshop | FORKED (21 dirty, ветка main) | REBASE (завести ветку `port/26.1.2`) |
| Volcanic Mason | источник не найден ни на GitHub, ни на Modrinth | **нужен URL** |
| Pathfinding Edition | FORKED ColonyPathingEdition `port/26.1.2` (66 dirty) | deep PORT после стабилизации core |
| JadeColonies / Jade Crops / colony4cc / MineColonies Compatibility | FORKED (jadecolonies `port/26.1.2`; остальные без 26-веток) | MERGE в Colonial Integrations |
| Civillis | NF 26.1.2 ✓, ARR | USE✓ |
| War N Taxes / War 'n Nobility | исходников на Modrinth нет; на GitHub mchivelli/War-N-Taxes | BLOCKED-LIC (license path) |
| Talking Colonists | talking-colonists/talking-colonists, CoFH DBaJ | experimental |
| Better With MineColonies / Extra Additions Revamped | MIT; recipes only | MERGE recipes (форк не нужен) |
| Byzantine / Shogun / Nile | ARR (Byzantine) / не найдены | content migration, проверить лицензии стилей |

## 12. Draconic Evolution

| Компонент | Факт | Итог |
|---|---|---|
| CodeChickenLib | TheCBProject/CodeChickenLib, LGPL-2.1, master | **PORT, FORK-NEW** |
| Brandon's Core | Draconic-Inc/BrandonsCore, CoFH DBaJ, последний push 2025-10 | **PORT, FORK-NEW** (лицензия DBaJ допускает форк с атрибуцией) |
| Draconic Evolution | Draconic-Inc/Draconic-Evolution, CoFH DBaJ, ветка 1.21 | **PORT, FORK-NEW** |
| Chaotic Energy Crystal | lostmyself8/Chaotic-Energy-Crystal, MIT | **PORT/MERGE, FORK-NEW** |
| Retro Draconic / Draconic Additions / Draconic Insight | не найдены на Modrinth | REF, ждёт источника |

## 13. Avaritia

| Компонент | Факт | Итог |
|---|---|---|
| Re:Avaritia | NF 26.1.2 ✓ (1.4.2), upstream-ветка neo/26.1.2 | USE✓ |
| Extended Crafting | NF 26.1.2 ✓ (8.0.2) | USE✓ |
| Ultimate Avaritia Additions | GitHub SrNadien/Ultimate-Avaritia-Additions (0★); сборки 26.1.2 на Modrinth нет | **USE невозможен → проверить / PORT** |
| Re:Avaritia IO | A8T1N/Re-Avaritia-IO, MIT | MERGE |
| Avaritia Easy / Universal | — | SKIP |

## 14–16. Combat

| Компонент | Факт | Итог |
|---|---|---|
| TaCZ Renovated | на Modrinth не найден; upstream MCModderAnchor/TACZ только 1.20.1 | **источник уточнить** |
| TaCZ Addon | Mafuyu404/TACZ-addon, GPL-3.0 | **PORT, FORK-NEW** (зависит от базового TaCZ на 26.1.2) |
| TACZ NPCs | Corrinedev/tacznpcs_refactor, **лицензия не указана** | BLOCKED-LIC |
| TaCZ Raycast | ARR, исходников нет | audit / REF |
| Superb Warfare | Mercurows/SuperbWarfare, LGPL-3.0, upstream активен (1.21) | WAIT (как в roadmap) |
| Superb Extras / Block Expansion | исходник без лицензии / CC0 без исходников | REF / OPTIONAL |
| Better Combat | NF 26.1.2 ✓ | USE✓ |
| The Hordes | SmileycorpMC/The-Hordes, LGPL-2.1, ветка 1.20 | **USE невозможен → PORT** (форк — после решения по spawn-control) |

## 17. Magic

| Компонент | Факт | Итог |
|---|---|---|
| Occultism / Theurgy / Neo Vitae | NF 26.1.2 ✓ | USE✓ |
| Just Another Witchery Remake | NF 26.1.2 ✓ (0.5.12) | audit → USE✓ |
| Ars Nouveau + Elemental / Additions / Starbuncle Mania / Not Enough Glyphs / Technica | 26.x нет; скелеты в port-scaffolds | WATCH (без форков) |
| Botania | только 1.20.x | WATCH |
| Iron's Spells | ARR, 1.21 | WAIT |

## 18–22. Ecology / worldgen / loot / navigation

| Компонент | Факт | Итог |
|---|---|---|
| Regrowth | FORKED, `port/26.1.2`, собран и проверен в рантайме | готов |
| Dynamic Trees | NF 26.1.2 ✓ (1.8.0-BETA04) | USE✓ для сравнения |
| Oh The Trees You'll Grow | NF 26.1.2 ✓ | USE✓ для сравнения |
| Regions Unexplored | NF 26.1.2 ✓ (0.7.0 beta); наш FORKED `work/26.1.2-neoforge-only` | **USE✓ upstream**, наш форк — только если upstream чего-то не покрывает |
| Lithostitched / Chunky / YUNG ×4 / Dungeons and Taverns / Sparse Structures | NF 26.1.2 ✓ | USE✓ |
| Oh The Biomes We've Gone | upstream-ветки 26.1.2-WIP / 26.1.2-Update | WAIT |
| D&T Mineshaft / Ocean Monument Overhaul | не проверены | проверить |
| Lootr | NF 26.1.2 ✓ | USE✓ |
| GachaAddiction | Wang-Xiao-Jing/GachaAddiction, LGPL-3.0, ветка только fabric-26.2 | **PORT, FORK-NEW** (ключевой элемент Stage Loot) |
| Better Archaeology / Archaeology bridge | не найдены | уточнить источник |
| JourneyMap / JourneyMap Teams / Nature's Compass / Explorer's Compass / Waystones | NF 26.1.2 ✓ | USE✓ |

## 31–33. CC / QoL / performance

| Компонент | Факт | Итог |
|---|---|---|
| CC: Tweaked | NF 26.1.2 ✓ (1.120.0) | USE✓ |
| Advanced Peripherals | IntelligenceModding/AdvancedPeripherals, Apache-2.0, dev/1.21.1 | candidate PORT (без форка) |
| Easy Mob Spawn Control | NF 26.1.2 ✓ | USE✓ / audit |
| Simple Voice Chat | NF 26.1.2 ✓ | USE✓ optional |
| Flashback | только Fabric | **SKIP для NeoForge** |
| spark / Lithium / Sodium / FerriteCore / ModernFix / ImmediatelyFast / Entity Culling / More Culling / I'm Fast / Iris / Distant Horizons | NF 26.1.2 ✓ | USE✓ |
| C2ME | только Fabric (dev/26.1.2) | **SKIP для NeoForge** |
| FTB Backups 3 | CurseForge, ветки 26 нет | проверить CF |
| AutoTrash Slot / Olaf's Relatively Placed Blocks / Not Enough Creepers | источники не найдены | уточнить |

---

## Форки (gh, аккаунт MehanikTMYT)

Критерий: в roadmap стоит PORT или REBASE, нужны собственные правки кода, upstream не ведёт 26.1.2, форка ещё
нет. USE✓, MERGE/REF-доноры, WAIT/OPTIONAL и BLOCKED-LIC без форка (кроме Factory Logistics) не форкаются: их код
мы только читаем — достаточно upstream и зеркала `mod-upstream-watch`.

Результат форков — в разделе «Журнал форков» ниже. Он дописывается по мере выполнения.


## Поправки по CurseForge API (токен mccm, 2026-10-03)

| Компонент | CurseForge: neoforge 26.1.2 | Источник | Итог (заменяет строку выше) |
|---|---|---|---|
| FTB Quests / Ranks / XMod Compat / Teams / Chunks / Library | ✓ (Quests 26.1.2.8, Ranks 26.1.2.4, XMod 26.1.2.4, Teams 26.1.2.4, Chunks 26.1.2.8, Library 26.1.2.9) | FTBTeam/* | **USE✓** |
| FTB Backups 3 | не найден (есть только Backups 2) | — | проверить отдельно |
| TaCZ Renovated | ✓ unofficial (tacz-1.1.8+neoforge.26.1.2.R3-hotfix2) | q14433686-arch/TaCZ_Renovated | **USE✓** (базовая TaCZ для TaCZ Addon) |
| Ultimate Avaritia Additions | ✓ (2.0.0-NeoForge) | исходников нет | **USE✓** + recipe rebalance |
| Create: Automotives | файл помечен 26.1.2, но называется «1.21.1 V2» | исходников нет | QA: проверить, грузится ли на 26.1.2 |
| Volcanic Mason | ✗ | **ferriarnus/VolcanicMason** | **PORT, FORK-NEW** |
| Mekanism «Version Locked» | ✓ (например, MekanismTools-Version-Locked-26.1.2-1.0) — сторонние пересборки **без исходников** | — | USE только после forensic/provenance audit; базовый ориентир — официальные ветки mekanism/Mekanism 26.1 |
| Create: Constellation | ✗ | L1kerr/create-constellation | REF |
| Retro Draconic / Draconic Additions / Draconic Insight | ✗ | Ocle42/Retro-Draconic, FoxMcloud5655/Draconic-Additions, tassis/draconic-insight | REF (форк — когда дойдёт до DE) |
| Starbuncle Mania / Ars Technica | ✗ | Alexthw46/StarbuncleMania, zeroregard/Ars-Technica | WATCH (вместе с Ars) |
| MineColonies Tweaks | ✗ | gisellevonbingen-Minecraft/MineColonies_Tweaks | selective MERGE |
| War 'n Nobility / EasyColony / Olaf's Relatively Placed Blocks / Not Enough Creepers / Create Mob Farming | ✗ | исходников нет | BLOCKED (нет исходников) |
| Applied Generators | ✓ (0.2.5+26.1.2) | sapporo1101/AppliedGenerators | deferred, при необходимости USE✓ |
| D&T Mineshaft / Ocean Monument Overhaul, Superb Block Expansion, Better Archaeology | не найдены по названию | — | уточнить точные названия |

### Форки: вторая волна
GitHub ограничил частоту создания форков («submitted too quickly»): создано 10 из 21. Оставшиеся и Volcanic Mason
создаются с интервалом 90 с. Результаты дописываются ниже.

## Журнал форков
- `DrMango14/Create-The_Factory_Must_Grow` → https://github.com/MehanikTMYT/Create-The_Factory_Must_Grow (fork of DrMango14/Create-The_Factory_Must_Grow)
- `Layers-of-Railways/Railway` → https://github.com/MehanikTMYT/Railway (fork of Layers-of-Railways/Railway)
- `PedroRok/CreateHypertubes` → https://github.com/MehanikTMYT/CreateHypertubes (fork of PedroRok/CreateHypertubes)
- `Cannoneers-of-Create/CreateBigCannons` → https://github.com/MehanikTMYT/CreateBigCannons (fork of Cannoneers-of-Create/CreateBigCannons)
- `DragonsPlusMinecraft/CreateEnchantmentIndustry` → https://github.com/MehanikTMYT/CreateEnchantmentIndustry (fork of DragonsPlusMinecraft/CreateEnchantmentIndustry)
- `hlysine/create_connected` → https://github.com/MehanikTMYT/create_connected (fork of hlysine/create_connected)
- `DragonsPlusMinecraft/CreateIntegratedFarming` → https://github.com/MehanikTMYT/CreateIntegratedFarming (fork of DragonsPlusMinecraft/CreateIntegratedFarming)
- `zznty/CreateFactoryLogistics` → https://github.com/MehanikTMYT/CreateFactoryLogistics (fork of zznty/CreateFactoryLogistics)
- `MisterJulsen/Create-Train-Navigator` → https://github.com/MehanikTMYT/Create-Train-Navigator (fork of MisterJulsen/Create-Train-Navigator)
- `AztechMC/Modern-Industrialization` → https://github.com/MehanikTMYT/Modern-Industrialization (fork of AztechMC/Modern-Industrialization)
- `Swedz/Extended-Industrialization` → {"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}
- `Phantom-n-Co/Industrialization-Overdrive` → {"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}
- `Luligabi1/YetAnotherIndustrialization` → {"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}
- `AppliedEnergistics/Applied-Mekanistics` → {"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}
- `TheCBProject/CodeChickenLib` → {"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}
- `Draconic-Inc/BrandonsCore` → {"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}
- `Draconic-Inc/Draconic-Evolution` → {"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}
- `lostmyself8/Chaotic-Energy-Crystal` → {"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}
- `Mafuyu404/TACZ-addon` → {"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}
- `LasmGratel/BetterP2P` → {"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}
- `Wang-Xiao-Jing/GachaAddiction` → {"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}
- `Swedz/Extended-Industrialization` → {"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/repos#get-a-repository","status":"404"}
