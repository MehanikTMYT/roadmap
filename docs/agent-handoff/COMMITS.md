# Коммиты, ветки и расположение исходников

Обновление: 2026-10-28 (OpenCode PC сессия 1).

## NL (ssh nl, /root/home/forks)

| Проект | Путь | Ветка | Коммит | Состояние |
|---|---|---|---|---|
| Silent Gear | silent-stack/Silent-Gear | fleet/26.1.x | 5cd2bdd4 + 2f47afd7 (fix smithing ×2) | SGQA 13/13 + COMPLETE. Незакоммиченное: src/qa/ (SGQA probe) + build.gradle (qa sourceSet до runs, qaJar) — QA-работа предыдущего агента |
| Beheading | beheading | main | d98b6c7 (mod 0.2.0) + df6e039 + 9885220 (runtime deps) + 060fef2 (GLM JSON fix) + c218ce7 (config timing fix) | build PASS; run6 smoke — GLM загружен без parse-ошибок, config-warn отсутствует |
| SG Pack Materials | sg-pack-materials | main | 32e4e83 (1.0.0, 59 материалов) + 3bec2da (fix wood tags) | data-only мод; run6: Materials loaded 131→190, все 59 декодированы; Ender IO материалы скрыты до порта EO |
| Ender IO | upstream-refs/enderio | **port/26.1-nl** | e0a4647f (26.1 ветка) + b2ff370b (NeoForge .122) | Порт базово готов: build PASS, gametests 114/0, смоуки+пробы PASS; Mek-кондуиты — переписать (N7) |
| MineColonies | MineColonies | port/26.1 | 93f90d58ad + 11 upstream-пикапов 2026-10-28 | пикапы: 009db20ca9, a617e69c70, 39c4ec3697, 199ae0983b, a1da6a4bf9, a216171eff, a0a686a76e, cff9f2c906, 4f2155dbc9, 3cdf6c15f2, 80773c7bd0; skip: c83894095b (наш фикс полнее); gradle.properties dirty (.122) не трогать |
| Structurize | Structurize | version/26.1.2---port | 77b005d4d + 6 upstream-пикапов 2026-10-28 | пикапы: 911c9dae3, 9dc3a3aad, 608028623, 0bc681a3d, 318836e30 (+пустой resolve #855); gradle.properties dirty (.122) не трогать |

## Локализация ru_ru (2026-10-28, NL-сессия 3)

| Репозиторий | Коммит | Что |
|---|---|---|
| mi-stack/Modern-Industrialization | lang: complete ru_ru | 433 ключа (миграция тегов + ручные) |
| mekanism-stack/Mekanism | ad131a5b7 | 4 ns ru_ru: 2063 строки (Mekanism 1297, tools 481, generators 155, additions 149) |
| silent-stack/Silent-Gear | lang: complete ru_ru | +586 ключей + фикс 3 форматов |
| silent-stack/SilentLib | 7f7a27c | ru_ru добавлен (5) |
| colonial-addons/minecolonies-tfc | lang: complete ru_ru | firmavanilla 410 + mctfc 97 |
| colonial-addons/MineColonies_Tweaks | lang: add ru_ru | 117 |
| colonial-addons/MineColonies_Compatibility | lang: add ru_ru | 168 |
| ae-stack/core/BuildingGadgets2-26 | lang: add ru_ru | 114 (миграция value-match из 1.21-форка) |
| ae-stack/core/Applied-Energistics-2, MineColonies, ponder, warehouseWorkshop, The-Hordes, AE2Things | lang: fill missing | мелкие добивки |
| flywheel-26, UEI, MEGACells, mctradepost-retro, AE2WTLib, AE2Colonies, GachaAddiction, ColorTooltips, Confluence-Magic-Lib, Treasure-Bags, greenhousegardener, FastWorkbench, MoreCulling, ParticleCore | lang: add/complete ru_ru | средние пачки |
| colonial-addons/ColonyLink, ColonyPathingEdition, worktrees/create-26.1.2 | lang: fill/complete | 45/15/13 (+ фикс формата Create) |

Итог: 21 089 en-ключей, 0 пропущенных по всем активным портам (final-audit2.txt).
Не закрыто намеренно: ALI (datagen-структура), Mek-Extras/MoreMachine («= англ.», чужие деревья).
Все коммиты ЛОКАЛЬНЫЕ (push — задача N11).
| Ender IO (upstream reference) | upstream-refs/enderio | depth-1 клон (default=1.21.1 HEAD 52dfc93) + ветки 26.1/26.3/1.20.1 | — | Ветка 26.1 таргетирует ровно MC 26.1.2 + NeoForge 26.1.2.40-beta — база будущего порта EO; наборы тегов 8 сплавов + 6 кристаллов одинаковы в 1.21.1/26.1/26.3; copper_alloy и легаси-сплавы (crystalline/melodic/stellar) удалены upstream |
| MineColonies | MineColonies | port/26.1 | 93f90d58ad (ahead 1) | colony packet serialization fix; gradle.properties dirty (neo .122) |
| EMI Compendium | EMI-Compendium | feature/beacons-conduits (ahead 1: 4627b1f) | 0.2.0 | build/SHA PASS; клиентский QA остаётся |
| Universal Resources | colonial-addons/MineColonies-Universal-Resources | port/26.1.2 | 35b34a8 (+dirty gradle.properties) | build/server PASS ранее; тестовые сценарии ждут |
| Volcanic Mason | colonial-addons/VolcanicMason (worktree volcanicmason-26.1.2.81) | 1fb51af | build + qaJar PASS ранее; сохранения колонии — задача N5 |
| warehouseWorkshop | colonial-addons/warehouseWorkshop | main | 64a436b | build+4 JUnit+server smoke PASS |
| greenhousegardener | colonial-addons/greenhousegardener | main (ahead 1) | 496d82d | build+32 tests+dedicated server PASS |
| ExpandedAE | ae-stack/platform/expandedae | neo/1.21.1 | e97c684 | f088488 fix присутствует в истории |
| Palette Swap | colonial-addons/minecolonies-tfc | port/26.1.2 | 552d2ac | только :replacements портированы; standalone-проверка не выполнена |
| Mekanism-Extras | mekanism-stack/Mekanism-Extras | port/26.1-nl | 7e07b3d + много dirty | IN PROGRESS другого агента: SOURCE_PROVENANCE_NL.md |
| YAI | yai-stack/YetAnotherIndustrialization | port/26.1-pl | 9aaa462 | Kotlin→Java незавершён |
| Modern Industrialization | mi-stack/Modern-Industrialization | port/26.1.2 | b19e7ba9d | KubeJS-интеграция восстановлена |

## Roadmap (GitHub MehanikTMYT/roadmap)

- `docs/agent-handoff/` — STATE/TASKS/GRAPH/NL/PL/FI/QA/COMMITS/BLOCKERS — коммит этой сессии
  (см. git log docs/agent-handoff). Push: origin/main, без force.

## FI (ssh fi, /root/home/forks)

Только сверка: путь /root/home/forks, EMI/SEMI/GuideME и др.
- EMI Compendium e1fcc2b перенесён на NL 4627b1f — done 2026-10-27.

## PL (ssh pl)

Репозиториев не найдено (AUDIT 2026-10-27). Задачи только аудиторские (см. PL.md).

## 2026-11-06 (de)

- forks/mi-stack/Ae2EmiQuickFill `port/26.1.2`: d9740fa (порт), 76c25c5 (QA-фиксы runs + ae2 side=CLIENT).
- forks/mi-stack/Industrialization-Overdrive `port/26.1.2`: e66fb69, 7d84c01, f8b9e59, 4e24b14.
  Синк апстрима +8 применён (DIRTY, новых коммитов нет — по регламенту); build + серверный smoke PASS.
- forks/mi-stack/tesseract-neoforge `port/26.1.2-mi`: 2d0e957/b68c05c/…, d704c45 (MIT в sources).
- forks/worktrees/create-deps-26.1.2/ponder `fleet/mc26.1/dev`: 8ec3910 (merge upstream +11), 51769c6 (catalog fix).
- roadmap: обновлены data/mods.yaml (ae2emiquickfill→QA, industrialization-overdrive→QA, заметки
  по 6 записям + Ponder), STATUS.md перегенерирован, agent-handoff STATE/COMMITS.
- forks/mi-stack/Extended-Industrialization `port/26.1.2`: b5963a4b, e4b54ba8, 1cf72964, a3fbaac (порт завершён: 0 error:, build PASS, jar 0.0.0-port.1+26.1.2).
