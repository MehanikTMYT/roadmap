# Индекс доказательств — 2026-10-28

Каждая существенная улика: путь/SHA/сессия. Все пути — ssh-адреса (ssh nl / pl / fi) если не указано иное.

## Git / коммиты

| Улика | SHA/значение | Где |
|---|---|---|
| Roadmap HEAD (опубликован) | d2a178dcf81b3a4fe2992141e401ee6b07146069 (2026-10-28 19:43) | nl:/root/home/roadmap (origin/main==HEAD, git status чисто) |
| Пред-финальный | cc18e36 «enderio port base + upstream sync + lang audit + handoff» | roadmap история |
| Ключевой handoff | 35f1de5 beheading GLM+config fixes; SGPM 1.0.0; EO 26.1 reference | roadmap история |
| Ender IO порт | b2ff370b (NeoForge .122) на port/26.1-nl выше e0a4647f (26.1) | nl:/root/home/forks/upstream-refs/enderio |
| Silent Gear фикс | 5cd2bdd4 + 2f47afd7 (fleet/26.1.x, ahead 3 incl. lang 03da9e23) | nl:/root/home/forks/silent-stack/Silent-Gear |
| Beheading | d98b6c7, df6e039, 9885220, 060fef2, c218ce7 (main) | nl:/root/home/forks/beheading |
| SGPM | 32e4e83 + 3bec2da (main) | nl:/root/home/forks/sg-pack-materials |
| MineColonies | 93f90d58ad base + 11 cherry-picks: 009db20ca9 … 80773c7bd0; lang ebd515a132 | nl:/root/home/forks/MineColonies (ahead 13) |
| Structurize | 77b005d4d + picks 911c9dae3, 9dc3a3aad, 608028623, 0bc681a3d, 318836e30; 1312edb81 | nl:/root/home/forks/Structurize (ahead 5) |
| EMI Compendium | FI e1fcc2b → NL 4627b1f (SHA jar 361c07cedf2174edc…) | nl forks/EMI-Compendium; fi forks/EMI-Compendium |
| greenhousegardener | 496d82d (+ lang a574f42) | nl forks/colonial-addons/greenhousegardener |
| ExpandedAE guard | f088488 (worktrees/expandedae-26.1.2, ahead 1) | nl forks/worktrees |
| warehouseWorkshop | 64a436b (+ lang 4e0490a) | nl forks/colonial-addons/warehouseWorkshop |
| Volcanic Mason | 1fb51af (worktree port/26.1.2.81-validated) | nl |
| Universal Resources | 35b34a8 | nl forks/colonial-addons/MineColonies-Universal-Resources |
| Applied Mekanistics | 68e6dc6 (port/26.1-nl, ahead 1) | nl mekanism-stack |
| MI (lang+KubeJS) | a8729d93a, b19e7ba9d | nl mi-stack/Modern-Industrialization |
| Mekanism | 69e64c99b lang 4 ns (fleet/backport-26.3, dirty 65) | nl mekanism-stack/Mekanism |
| Silent Lib | 7f7a27c | nl silent-stack/SilentLib |
| modpack-guide (FI) | 531e0d4 (книга) + cd652fc (guidance) | nl forks/modpack-guide (integration) |
| KubeJS Delight | 334d25e | nl food-addons/KubeJSDelight |

## Push-партии 2026-10-28 (N13 — 26 репо + 6 форков + beheading)

Общие правила партий: pre-push diff-скан секретов (regex `api_key|token|BEGIN (RSA|OPENSSH|EC) PRIVATE` — хиты 0 во всех партиях); force-push не использовался.

| Репо (nl:) | Ветка | ref-update (push-лог) |
|---|---|---|
| silent-stack/Silent-Gear | fleet/26.1.x | 012ffa34..03da9e23 |
| GachaAddiction | port/neoforge-26.1.2 | 2d3e333..5a64e20 |
| colonial-addons/MineColonies_Tweaks | port/26.1.2 | 460115a..f460023 |
| colonial-addons/warehouseWorkshop | main | 8bac912..4e0490a |
| colonial-addons/mctradepost-retro | port/26.1.2 | e8153cdc..f51dda1e |
| colonial-addons/ColonyPathingEdition | port/26.1.2 | 254e51b4..a8ea5aee |
| colonial-addons/greenhousegardener | main | f6961c7..a574f42 |
| colonial-addons/minecolonies-tfc | port/26.1.2 | 552d2ac..6789be5 |
| colonial-addons/MineColonies_Compatibility | port/26.1.2 | 96640688..43fc9573 |
| colonial-addons/AE2Colonies | port/26.1.2 | fe95c19..807d88d |
| colonial-addons/VolcanicMason | port/26.1.2 | 5968063..1fb51af |
| colonial-addons/ColonyLink | port/26.1.2 | 551ac86..5337d14 |
| optimization/ParticleCore | fleet/26.1-java | a9fcebc..9a86b5f |
| optimization/MoreCulling | fleet/26.1 | 455139c..fa22239 |
| gacha-deps/Confluence-Magic-Lib | port/neoforge-26.1.2 | 9cb449d..81cf602 |
| gacha-deps/Treasure-Bags | port/neoforge-26.1.2 | 3b37544..87170b9 |
| gacha-deps/ColorTooltips | port/neoforge-26.1.2 | 77651f5..a728cef |
| mi-stack/Modern-Industrialization | port/26.1.2 | b19e7ba9d..a8729d93a |
| ae-stack/core/Applied-Energistics-2 | main | 4ef3aa810..57288ed4a |
| ae-stack/core/BuildingGadgets2-26 | fleet/21.6 | 050fa42..ac54310 |
| ae-stack/addons/AE2WTLib | fleet/26.1.2 | 1c6decc9..b810ccca |
| ae-stack/addons/MEGACells | fleet/26.1 | d147587..f1f3510 |
| ae-stack/addons/AE2Things | fleet/master | 1a57a0d..c4c0589 |
| EMI-Compendium | feature/beacons-conduits | 31c5433..4627b1f |
| MineColonies | port/26.1 | a2de8ded5d..ebd515a132 |
| Structurize | version/26.1.2---port | 77b005d4d..1312edb81 |
| SilentLib (форк новый) | 26.1.x | bea6a1f..7f7a27c |
| FastWorkbench (форк новый) | 26.1 | 1dd2f31..c7f2ddb |
| Mekanism-MoreMachine (форк новый) | rebase/26.1-nl | new branch |
| Applied-Mekanistics (форк новый) | port/26.1-nl | new branch |
| UniversalEnchantmentInfo (форк новый) | 26.1.2 | 7cf870f..cedfc27 |
| The-Hordes (форк новый) | 1.21 | 2105b3f..52d2d8a |
| beheading (репо создан MehanikTMYT/beheading) | main + feature/sg-upgrade-adapter | new branch (c218ce7 / a32d948) |
| EnderIO (форк новый, N10/N17) | port/26.1-nl | new branch (b2ff370b, подтверждён ls-remote) |

REQUIRES_FORK-остатки: flywheel-26 (Create-стек — не пушим). Артефакт PL-адаптера: `nl:/root/home/agent-work/sg-adapter-20261028.tar.gz` sha256 `95f35067a22eb79650e34f78315dd1c470a8728338244e142de16c2a99f6ca88`. QA-набор PC7: `nl:/root/home/agent-work/mcqa-2612-mods-A.tar.gz` (90 636 480 B, 22 файла) → PC `...\Temp\opencode\mcqa-2612\mods\`.

## Логи (без содержимого в отчётах — только refs)

- EO: nl:`/root/home/agent-work/enderio-port-20261028/{baseline-build.log, neo122-build.log, gametest-run1.log, gametest-summary-20261028.md, smoke-core.log, smoke-setblock{,2,3}-*, smoke-persist-*rcon.log, smoke-format-probe-rcon.txt, eio-official-url.txt, publish-web.log, mc-upstream-picks-build{,2,3}.log, stx-upstream-picks-build*.log}`.
- Beheading/SGPM/SG: nl:`/root/home/agent-work/ports-audit-20261027/{beheading-runserver-{smoke1,smoke2,run3,run4,run5,run6}.log, silentgear-runserver-probe{,2,3,4,5}.log, silentgear-qa-build.log, greenhouse-build{,-fixed}.log, universal-build{,-noassets}.log, colony-packet-{before,after}.log, emi-build.log, emi-server-smoke.log, expandedae-*.log, AUDIT.md, upstream-live.json}`.
- Локализация: nl:`/root/home/agent-work/lang-ru-20261028/` (lang_apply-скрипты, json-миграции); финальный аудит `final-audit2.txt` (в forks/lang контексте; цитируется в STATE/QA).
- Graphify: publish nl:`/root/home/agent-work/enderio-port-20261028/publish-web.log`; web `nl:/var/www/graph` (+pl mirror); workspace nl:`/root/home/forks/.graphify-workspace` (graphs/plan/plan.dot, projects.yaml, scripts/deps-query.py).

## Артефакты

- nl:`/root/home/exports/ports-audit-20261027/{greenhousegardener-01.02.004.jar, warehouseworkshop-01.01.002.jar, minecolonies-1.1.1397-26.1.2.jar, emi-compendium-0.2.0-26.1.2-neoforge.jar, universal_resources-1.3.4-26.1.2.jar, expandedae-26.1.2-2.1.2.jar, SHA256SUMS}`.
- nl:`/root/home/exports/mekanism-port-queue/2026-10-27/{applied-mekanistics-26.1.2-1.6.0-port1-nl.jar(+sources), QA_REPORT_applied-mekanistics.md, NEXT_STEPS_applied-mekanistics.md, SHA256SUMS_applied-mekanistics.txt}`; 2026-10-26 `mekmm-26.1.2-2.0.0.jar`.
- nl:`/root/home/forks/beheading/build/libs/beheading-0.2.0.jar` (10:33, 31 304 B); nl:`/root/home/forks/sg-pack-materials/build/libs/sg-pack-materials-1.0.0.jar`.
- nl:`/root/home/forks/pack-libs/compat/{silent-gear-26.1.2-neoforge-4.2.3.jar (10-28 15:44, изменён), .backup-silent-gear-…-clean-oct16.jar, .backup-…-fleet.1-shadow-20261028.jar, silent-lib-26.1.2-neoforge-11.2.0.jar}`.

## OE-сессии (opencode.db на узлах)

- NL: ses_e7e6c4de6ffeVsmlsqIvv91TDG (11:15–19:43, «Ender IO 26.1 port and remaining mods», завершена 19:43, idle-success).
- PL: ses_e7e647b3dffeYtjDO3SvGBWu4t (11:23–16:01, «Beheading и Silent Gear»; без финальной сводки).
- FI: ses_e7e58abf9ffeizaN2wbz5z4Dfl (11:36–12:15, «Modpack Guide Integration»); до этого: ses_e839ea5c1ffe (Mek-Port-Batch, 10-27).
- PC: след в roadmap STATE («PC OpenCode сессия 1»).

## Артефакты на PL (вне git)

- pl:`/tmp/opencode/beheading-sg-adapter/` (не-git, локальный workspace; SilentGearHeadBonus split-trait; beheading_upgrade_{1..4}.json; файлы датированы 10-28 15:59).

## Документы агентов

- nl roadmap: docs/agent-handoff/{STATE,TASKS,GRAPH,QA,COMMITS,BLOCKERS,NL,PL,FI}.md; docs/modpack-guide-integration.md; docs/localization.md.
- nl modpack-guide: docs/AUDIT.md, docs/VALIDATION.md.
- agent-work/windows-handoff/verified/Mekanism-Port-Batch: PORT_QUEUE.md (7-мод-аудит).

## Непроверенное (то, что нельзя подтвердить в аудите)

- Фактический runtime-контекст на PC сверх перечисленных артефактов: наличие JDK25/значение JAVA_HOME при сборках не зафиксировано.
- Silent Lib: статус переводов (часть ключей `part.type.*` и сопутствующие) — по данным lang-аудита, без повторной выборочной проверки.
- EO: rcon-пробы применены по логам, без снапшотов окружения (логи сохранены).
- Mekanism: повторная runtime-проверка после dirty-работы другого агента (ЗАБЛОКИРОВАНА активным агентом — не трогать).
