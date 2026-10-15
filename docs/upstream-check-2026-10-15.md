# Свежие коммиты оригиналов (10–15 октября 2026)

Источники: `mod-upstream-watch` (93 репозитория, учёт по моменту появления в upstream) + прямой `git fetch` всех
форков с remote `upstream` + новые источники вне наблюдателя (SEMI, polymorph_plus, BG2 21.6, ALI/UEI/JEB, ReplayMod,
AE-аддоны).

## Нужен бэкпорт / обновление
| Проект | Ветка upstream | Что | Действие |
|---|---|---|---|
| Polymorph+ | 26.1.2 | 1.4.0 (4 коммита, zh_cn, PR #8) | пересобрать jar-модуль AE Compendium |
| Structurize | release/1.21 | #847 solid substitution handle, #852 Cleanuppath, #855 fix event | бэкпорт в version/26.1.2---port |
| BlockUI | release/main | #130 ConcurrentModificationException в View | частично уже есть (копия children в View:260) — сверить остальные циклы |
| ColonyPathingEdition | 1.21.1 | «Several bug fixes» | бэкпорт в port/26.1.2 |
| Trade Post (mctradepost-retro) | main (+air_trade) | Ocean Performance, Nullness, …(4) | бэкпорт |
| Modern Industrialization | 1.21.x | 6: блок-инфо в оверлее, описание биом-условия, стиль GuideME-подсказки | бэкпорт |
| Extended Industrialization | 1.21.1 | события для machine config card | учесть при порте |
| AdvancedLootInfo | master / 26.2 | 13 — тесты/инфраструктура, ветка 26.1.2 без изменений | наблюдать |

## Готовые релизы (USE_READY) — просто взять новые файлы
Modonomicon 26.1.2-2.17.1, Occultism 26.1.2-1.256.1, Lootr (mdg-26.1.2: датапак отключения конверсии горшков).

## Без изменений
SEMI 26.1, BG2 21.6, ALI/UEI/JEB 26.1.2, ReplayMod stable, MEGA Cells, Better P2P, AE2 Things, Domum, MineColonies
(новое только в feature-ветках), все прочие colonial-аддоны. AE2 main — 4 коммита про сайт-гайд (не игровые).

## Прочее
- CharacterAndWardrobe: remote не настроен / недоступен — проверить источник.
- На NL (локальная машина) другими агентами: InControl (port/26.1.2, jar готов, PORTING.md), Staaaaaaaaaaaack
  (port/26.1.2, в работе — mixed aggregation, PORT_REPORT.md), Regrowth (port/26.1.2, 35 изм.), EMI-Compendium
  (+BreedingModule 11.10). На FI: GachaAddiction (Codex, /root/Documents/Codex/2026-10-04/…).
