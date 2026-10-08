# 2026-10-08 — бэкпорт upstream-дельты, политики EMI/JourneyMap, ModUpdater, план работ


Граф плана (зависимости работ): **https://graph.mehhost.ru/overview/plan/graph.html** — Graphify workspace, `graphs/plan/`,
узлы `plan::*`, связи `about` с проектами-форками. Подробности бэкпорта — в локальном
отчёте `UPSTREAM_MAINTENANCE_2026-10-03.md`, разделы от 2026-10-08.

### Политики (решения пользователя)

| Политика | Что сделано |
|---|---|
| Просмотрщик рецептов — только **EMI** | JEI/REI удалены из всех портов (MineColonies, Domum, AE2, AdvancedAE, ColonyLink, ConstructionSticks, MI, Create Stock Bridge); недостающие интеграции переписаны на EMI. EMI-Compendium дополнять по необходимости — пока не понадобилось |
| Карта — только **JourneyMap** (MapFrontiers — аддон JM, остаётся) | В Create удалена интеграция карты FTB Chunks (`FTBChunksTrainMap`, ветки в `TrainMapEvents`, runtime-зависимости). Строку FTB Chunks в разделе 1 читать как «без карты» |
| CharacterAndWardrobe — отдельный проект | вынесен из активных проектов графов (`projects.yaml` → `parked`) |

### Изменения статусов

| Компонент | Было (10-03) | Стало (10-08) |
|---|---|---|
| **Create** | QA в работе | выделенный сервер исправлен (ловушки `@OnlyIn`/верификатора), все `@OnlyIn` удалены, опубликован в mavenLocal; бэкпорт `mc1.21.1/dev` (Nullbound Express, фильтры, шалкеры, fluid fill, saw-crops, water_wheel_planks) — compile ✓; финальный клиентский QA продолжается |
| **Create Stock Bridge** (новый) | — | FORK-NEW `MehanikTMYT/Create-Stock-Bridge` (MIT), порт на 26.1.2: compile, runClientData, выделенный сервер ✓; JEI/REI удалены; осталось — клиентский QA потока AE ↔ Create |
| **AE2** (наш форк) | сверить с upstream | бэкпорт ветки `26.1` (22 коммита: pattern restock, CPU suspend icon, IO port, spatial, тултипы…) |
| Expanded AE | REBASE/QA | upstream 002/003 перенесены (mixin rework, AdvancedAE modid); 001 (tape whitelist) — после компиляции |
| **Modern Industrialization** | REBASE на `port/26.1` | REBASE выполнен ранее + бэкпорт `1.21.x` (SizedIngredient, multiblock-достижения, boiler config, FTB Quests кеш) — compile ✓. Задача FTB Quests «multiblock built» запаркована до FTB Quests 26.1. Дальше — заглушки `TODO 26.1` и серверный QA |
| **MineColonies** | sync → rebase → runtime | бэкпорт `version/1.21` (Cavalry 4of4, кладбище, таверна, JourneyMap force-loaded overlay, request/fulfill, ресторан…) — jar ✓; EMI-интеграция переписана полностью (crops/tools/fishing/flowers, teaching handlers) |
| Trade Post (mctradepost-retro) | REBASE | прежняя точка синхронизации оказалась неверной; пересобран 3-way merge HEAD..upstream (Stew plus, ритуал knowledge, поощрения, rare finds blacklist…) — **компиляция в работе** |
| Warehouse Workshop | REBASE | недостающая функция Research Supplies + breadcrumbs влиты 3-way merge — компиляция впереди |
| Greenhouse Gardener / ColonyPathingEdition | — / deep PORT | бэкпорт upstream (горчица и блюда, pickup-логика, healer) — компиляция впереди |
| Structurize / ConstructionSticks | — | upstream-коммиты перенесены; нужны compile и `runData` |
| upstream-remote / watchlist | — | remote `upstream` добавлены всем портам без него; в `mod-upstream-watch` +11 зеркал |

### Новый собственный мод: ModUpdater

`/root/home/forks/ModUpdater`, NeoForge 26.1.2. Один jar для клиента и сервера:
- выделенный сервер раздаёт свой набор модов по HTTP (порт 25566; + клиентские моды из `modupdater/client-mods/`)
  и сообщает адрес игрокам при входе;
- клиент при каждом запуске, **до загрузки остальных модов**, приводит папку `mods` в **полное соответствие** с
  сервером (режим `mirror` по умолчанию: докачать/перезаписать, удалить всё, чего нет на сервере, кроме
  `protectedFiles`); обновлённый набор грузится в том же запуске, собственный jar меняется после выхода.

Это канал распространения сборки (узел «Релиз» на графе).

### Порядок работ (см. граф)

1. **Сейчас:** компиляция колониальных аддонов (mctradepost → greenhouse → warehouse → CPE), затем Structurize /
   ConstructionSticks (`runData`), ExpandedAE (+001).
2. **Следующее:** выровнять NeoForge baseline на 26.1.2.100; новая сборка EMI (убрать 2 `@Environment`) и обновить
   потребителей; клиентский QA Create и CSB; серверный и клиентский QA MineColonies с аддонами; решение по rebase Domum
   на upstream `port/26.1`; MI — заглушки `TODO 26.1`; обновить графы (graphify).
3. **Потом:** порты аддонов Create → Create Compendium → Hybrid Kinetics; MI-аддоны; Mekanism provenance audit →
   Applied Mekanistics, TFMG↔Mekanism; AE-аддоны; Colonial Integrations; CCL → Brandon's Core → Draconic Evolution;
   GachaAddiction; TaCZ Addon.
4. **Финал:** modlist + конфиги/рецепты → общий QA сборки → релиз через ModUpdater.
5. **Ждут:** BLOCKED-LIC (Copycats+, Factory Logistics, Jetpack, TACZ NPCs…), FTB Quests для 26.1 (MI quest task).
