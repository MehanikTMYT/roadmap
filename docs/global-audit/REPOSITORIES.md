# Единый каталог репозиториев — 2026-10-28

Собрано фактическим git-свайпом (`git -C ... log -1`, `rev-parse --abbrev-ref HEAD`, `rev-list --count @{u}..HEAD`, `status --porcelain`). Формат: `Ветка | dirty | Ahead | Последний коммит (дата) | Сообщение`. Ahead = непушеные коммиты относительно origin (на момент свайпа); `na` = без upstream-remote.

## PC (MEHTMYT)

- Рабочая папка текущей сессии: `Проект по умолчанию` (содержит подкаталог `port/` и `build-local.log`) — инвентаризация завершена в рамках аудита; собственных Git-репо разработки сборки на PC не обнаружено (работы ведутся через `ssh nl`).
- Исторические Windows-данные переданы на NL: `agent-work/windows-handoff/verified/Mekanism-Port-Batch` (см. AGENT_ACTIVITY / ADDON_CANDIDATES).

## NL — `/root/home/roadmap` (GitHub MehanikTMYT/roadmap)

| Параметр | Значение |
|---|---|
| Ветка | main = origin/main = **d2a178d** (19:43 10-28) |
| Последние коммиты | d2a178d lang: ru_ru complete; cc18e36 enderio port base + upstream sync + lang audit + handoff; 35f1de5 beheading GLM+config fixes... |
| Дерево | чистое; docs/agent-handoff/{STATE,TASKS,GRAPH,QA,COMMITS,BLOCKERS,NL,PL,FI}.md |
| Данные | `data/mods.yaml` (278 модов, обновлён 10-28 18:55 в cc18e36), `data/availability.json` (⚠ обновлён 2026-10-26/3302044) |

## NL — `/root/home/forks` (топ-уровень, git)

| Репо | Ветка | dirty | ahead | последний коммит |
|---|---|---|---|---|
| beheading | main | 0 | na | c218ce7 10-28 10:34 «do not read config in the mod constructor» |
| sg-pack-materials | main | 0 | na | 3bec2da 10-28 10:49 (wood tags) |
| modpack-guide | integration | 0 | na | cd652fc 10-27 23:32 (FI работа) |
| MineColonies | port/26.1 | 1 (gradle.properties) | **13** | ebd515a132 10-28 19:26 lang ru |
| Structurize | version/26.1.2---port | 1 | **5** | 1312edb81 10-28 18:37 |
| The-Hordes | 1.21 | 0 | 1 | 52d2d8a 10-28 19:28 |
| GachaAddiction | port/neoforge-26.1.2 | 2 | 1 | 5a64e20 10-28 19:33 |
| EMI-Compendium | feature/beacons-conduits | 0 | **1** | 4627b1f 10-26 23:14 (0.2.0, SHA-фиксирована) |
| AE-Compendium | main | 5 | 0 | 4a5d975 10-23 (ledger build) |
| InControl | port/26.1.2 | 0 | 0 | 9357899 10-23 Build NF .122 |
| Food-Compendium | main | 0 | 0 | bd87e74 10-23 (FD+Fruits jar) |
| Colonial-Compendium | main | 0 | 0 | 2787aa7 10-23 |
| colony-curios | port/26.1 | 0 | na | 7be631a 10-24 (quickPlay entry) |
| Colony-Build-Mode | port/26.1 | 0 | na | cbe635d 10-25 |
| Better-With-Minecolonies | port/26.1 | 0 | na | 15c3ceb 10-25 (невязка с FI 5b78a77) |
| Extra-Additions-Revamped | port/26.1 | 0 | na | 4bda351 10-25 |
| RegionsUnexplored-Expansion | port/26.1 | 0 | na | f32e7e1 10-26 |
| ColonialSuite | HEAD | 0 | na | (мета-репо) |
| RU-official | main | 0 | 0 | 20e1172 10-24 (RU 0.7.0 JiJ) |

## NL — стеки 2-ого уровня (специализированные деревья)

| Репо | Ветка | dirty | ahead | последний коммит | Примечание |
|---|---|---|---|---|---|
| upstream-refs/enderio | **port/26.1-nl** | 1 (graphify-out, untracked) | na | b2ff370b 10-28 (NF .122) | origin=Team-EnderIO/EnderIO; форк ещё не создан (N10) |
| silent-stack/Silent-Gear | fleet/26.1.x | 3 (build.gradle, gradle.properties, src/qa/ untracked) | **3** | 03da9e23 10-28 lang 100 % | SGQA-QA-выходы не закоммичены (см. BLOCKERS) |
| silent-stack/SilentLib | 26.1.x | 0 | 1 | 7f7a27c 10-28 | |
| mi-stack/Modern-Industrialization | port/26.1.2 | 0 | 1 | a8729d93a 10-28 18:59 lang 100 % | KubeJS 8 восстановлен (b19e7ba9d) |
| mekanism-stack/Mekanism | fleet/backport-26.3 | **65** | na | 69e64c99b 10-28 19:17 lang 4 ns | раздутый dirty — требуется разбор (PING N3-связанный) |
| mekanism-stack/Mekanism-Extras | port/26.1-nl | **18** | na | 7e07b3d 10-14 | работа другого агента; SOURCE_PROVENANCE_NL.md (N3) |
| mekanism-stack/Mekanism-MoreMachine | rebase/26.1-nl | 0 | 1 | 48e51b90 10-26 | EMI-интеграция отключена в репо |
| mekanism-stack/Applied-Mekanistics | port/26.1-nl | 0 | 1 | 68e6dc6 10-27 (10.8 transactions) | build+server PASS, jar в exports |
| mekanism-stack/Applied-Mekanistics-VL-reference | main | 0 | 0 | 4451b4b (референс) | |
| yai-stack/YetAnotherIndustrialization | port/26.1-pl | 7 | na | 9aaa462 10-26 | Kotlin→Java незавершён |
| emi-addons/AdvancedLootInfo | fleet/26.1.2 | 0 | 0 | 14e7e2ca1 (26.1.2 merge) | lang отложена (datagen) |
| emi-addons/UniversalEnchantmentInfo | 26.1.2 | 1 | 1 | cedfc27 10-28 lang ru | |
| emi-addons/JustEnoughBreeding | fleet/26.1.2 | 2 | 0 | d924607f snapshot | |
| emi (верхний) | port26.1 | 0 | 0 | snapshot 1.21.1 (историч.) | активный tree = SEMI/EMI (см. roadmap) |
| SEMI | fleet/26.1 | 1 | 0 | snapshot | база EMI-форка |
| Domum-Ornamentum | work/26.1.2-native-emi-plugin | 1 | 0 | snapshot | |
| compendium-donors/* | — | 0 | 0 | доноры (Polymorph, EMIffect, STV, EMIProfessions) | |
| character-wardrobe-donors/* | — | 0 | 0 | доноры | |
| colonial-addons/* | — | см. свайп | — | Tweaks/Compatibility/AE2Colonies/ColonyLink/ColonyPathing/tfc/gardener/warehouse/UDR…: ru-язык коммиты 10-28 | |
| optimization/* | — | — | — | ParticleCore/FastWorkbench/MoreCulling: ru-коммиты 10-28 | |
| gacha-deps/* (Confluence-Magic-Lib, Treasure-Bags, ColorTooltips) | — | — | 1 | ru-коммиты 10-28 | |
| kubejs-addons/KubeJSDelight | port/26.1.2 | 0 | 0 | 334d25e (порт QA ✓) | |
| прочие (BlockUI, JourneyMap-API, flywheel-26, registrate-26, ponder-26, create-refs, ModUpdater, Domum, Regrowth, Piston-Unlimited, SEMI, emi, tabletop/*) | snapshot/старые | — | — | инфраструктурные/донорские | |

## NL — worktrees (`forks/worktrees`, 22 шт.)

Активные/актуальные: expandedae-26.1.2 (round16/neo-26.1.2 → **f088488**, ahead 1), volcanicmason-26.1.2.81 (port validated), minecolonies-emi-fluid, jadecolonies-hud, jade-crops-hud, create-26.1.2 (cloud prep, ahead 2, lang fix 10-28 19:35), betterp2p-java25, emi-compendium-20261027 (audit copy). WIP/сквозные: fruits-delight-26.1.2 (+codex-followup), cultural-delights-26.1.2 (+followup), l2harvester-26.1.2 (+followup), compat-fruits-colonists, compat-emi-fluid-fd, create-26.1.2-baseline, stxck-integration, minecolonies-compat-1.21.1-audit, round19-* (2 шт).

## FI — `/root/home/forks`

| Репо | Ветка | последний коммит | Назначение |
|---|---|---|---|
| Better-With-Minecolonies | 1.21 | 5b78a77 09-29 «Port to 1.21.1» | устаревшая копия (актуально на NL port/26.1 15c3ceb) |
| EMI-Compendium | feature/beacons-conduits | e1fcc2b 10-26 «finish Compendium namespace migration and EMIffect integration» | **источник коммита**, уже перенесён на NL 4627b1f (SHA 0.2.0 совпадает) |
| (не-git) CharacterAndWardrobe, EMI-Compendium-land, Optimization-Compendium, Staaaaaaaaaaaack, emi-addons, optimization, upstream-refs | — | — | справочные/донорские |

- `/root/home/agent-work/mekanism-win-fi/Mekanism-Port-Batch` — копия Windows-пакета аддонов (PORT_QUEUE/Turrets/MoreModules/Neutron-Activator/FactoryInformation + upstream/dependencies/references/exports).

## PL

- Репозиториев нет ни в одном из стандартных путей (проверено find по /root, /home, /opt, /srv — AUDIT 10-27 подтверждается).
- `/tmp/opencode/beheading-sg-adapter` — рабочий каталог PL-агента (rsync-копия beheading + SG-адаптер, 15:59 10-28): **не git, не опубликован**, см. AGENT_ACTIVITY и DUPLICATES_AND_CONFLICTS.

## Дубликаты копий (обзор)

- EMI-Compendium: FI e1fcc2b → NL 4627b1f → экспорт `exports/ports-audit-20261027/emi-compendium-0.2.0-26.1.2-neoforge.jar` (SHA 361c07ce). Копии согласованы; FI-копия историческая.
- Better-With-Minecolonies: FI 5b78a77 — предок NL 15c3ceb (без FI-надстроек).
- Обновления NeoForge .122 в gradle.properties множества репо — dirty, относятся к общей незавершённой работе другого агента (правило BLOCKERS §2).
- Mek-порт-батч существует в 2 копиях (windows-handoff/verified + mekanism-win-fi).

