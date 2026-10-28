# Зависимости и Graphify — 2026-10-28

## Graph A — мод-координационный охват (обновление 22:20)

- Файл: `data/graphs/mods-graph.json` (roadmap): **278 узлов** (все моды `mods.yaml` с id/section/plan/status/source/fork) + **316 рёбер** (303 derivation/reference/implementation из полей source/fork + 13 интеграционных, извлечённых из аудита DEPENDENCY_GRAPH).
- Статусный разрез сходится: DONE 1, USE_READY 67, USE_OURS 2, QA 76, PORT 32, MERGE 27, REF 14, WAIT 18, OPTIONAL 13, SKIP 9, BLOCKED_LICENSE 14.
- Разделы: settings 51 tools, 37 minecolonies, 32 world, 29 core, 28 create (EXTERNAL/DO_NOT_TOUCH), 20 food, 18 ae2, 13 combat, 12 magic, 8 mi, 7 mekanism/draconic/bootstrap, 6 avaritia, 3 enderio.
- Create-стек сознательно не пушился; в Graphify он остаётся внешним узлом.

## Фактическая установка Graphify (не «какая-то hypothetical»)

- CLI: `/root/.local/bin/graphify` (сим리нк → `~/.local/share/uv/tools/graphifyy/bin/graphify`).
- Рабочее пространство: `/root/home/forks/.graphify-workspace` (graphs: global, overview, packages, plan, self, with-deps; scripts: inventory.py, deps-query.py; registry: `projects.yaml` — единственный hand-edited файл).
- Регистри реестр проектов (18 активных tier A): blockui, structurize, multipiston, domum-ornamentum, minecolonies, operapublicacreator, palette-swap, create, ponder, catnip, registrate, flywheel, vanillin, emi, journeymap-api, ae2, modern-industrialization, enderio.
- Примеры вызовов (из handoff GRAPH.md): внутри дерева `graphify query "<q>"`; через workspace `graphify query "<q>" --graph .graphify-workspace/graphs/with-deps/<p>/graphify-out/graph.json`; `deps-query.py dependents <project>`.

## Опубликованные графы

- Публикация: `/var/www/graph` (index.html; 90 опубликованных артефактов, 51 large viewers) + зеркало на PL (`pl:/var/www/graph/`).
- Масштабы: overview/packages — 634 nodes / 2969 edges; overview/plan — 83 nodes / 143 edges; enderio self 9865/38676, with-deps (ae2+emi) 34516/129923.

## Сопределённые зависимости (deps-query примеры, 10-28)

- `dependents ae2` → advanced-ae (build.gradle api), colonylink (optional_compat), …
- `dependents minecolonies` → colony-pathing-edition (implementation file:…/minecolonies-1.1.1397-…jar), colonylink (optional_compat), …
- `dependents emi` → advanced-ae (compileOnly+runtimeOnly dev.emi:emi-neoforge), ae2 (EMI plugin), …

## Технологические кластеры сборки (по фактическим деревьям)

### Промышленность
- Create-блок: worktrees/create-26.1.2 (+baseline), create-stock-bridge, upstream-refs/{create-official, create-fabric, create-fly, create-26x-candidate}, deps: flywheel-26, registrate, ponder-26, catnip.
- Modern Industrialization: mi-stack/Modern-Industrialization (port/26.1.2, KubeJS 8 восстановлен), MIGuide (совм. GuideME) — ключ к справочникам.
- Mekanism: mekanism-stack (Mek fleet/backport-26.3, Extras, MoreMachine, Applied-Mekanistics + VL-референс) — общий бэкено-тир химии: `Capabilities.CHEMICAL = ResourceHandler<ChemicalResource>`, HEAT — краеугольный контракт для EO.
- Ender IO: port/26.1-nl (база) — зависимость на AE2 (ME-кондуиты), RS (RS-кондуиты в офиц.), Mek (новое).

### Хранение и логистика
- AE2 (наш fork 26.1.12-SNAPSHOT) + MEGA Cells + AE2Things + AE2WTLib + ExpandedAE + Applied-Mekanistics (химия в AE2) — главный тиер сетей.
- Refined Storage 3.2.1 (runtime compat с EO; поддерживать RS-кондуиты только как минимум.features).
- Storage Drawers / Staaaaaaaaaaaack / ae-stack/core.
- AE2Colonies / colonylink / colony4cc — мосты колонии↔AE2/CC.

### Строительство и колонии
- MineColonies (port/26.1, 1.1.1397+) + Structurize (version/26.1.2---port) + Domum Ornamentum + BlockUI + multipiston — база; аддоны: colony-curios, Colony-Build-Mode, jadecolonies, MineColonies-Jade-crops, Tweaks, Compatibility, Universal-Resources, VolcanicMason, warehouseWorkshop, greenhousegardener, minecolonies-tfc (firmavanilla+mctfc), colonial path, BuildingServerActions, FTB-quests-bridges…

### Руководства и рецепты
- GuideME (26.1.14-beta локальный; 26.1.15-beta публично упоминается — task F1) + Ponder (26) + EMI/SEMI/EMI-Compendium/AE-Compendium/Optimization-Compendium/Food-Compendium/Colonial-Compendium + PolyMorph доноры + our `modpack-guide` (resourcepack книга).
- Политика: EMI = единственный просмотрщик рецептов (JEI/REI выпилены); наша `modpack_guide` — GuideME-книга (data-driven).

### Оружие/инструменты/материалы
- Silent Gear (fleet/26.1.x) + Silent Lib + sg-pack-materials (59 материалов; ingred: SG optional_tag для исходных модов AE2/RS/UG/RU/MI/Mek-Extras/EO) + Beheading (зачарование+GLM+SG trait) + silent-stack (кластер).
- Прочее: см. MOD_STATUS.md (полные статусы по кластерам).

## Критический путь (график фактов)

```
NF .122 стек (gradle.properties dirty в большинстве репо)

EO база (b2ff370b) ─► EO Mek-кондуиты (N7) ─► EO fork+push (N10) ─► pack-интеграция EO + SGPM (EO материалы открыть)
SG smithing fixes (5cd2bdd4/2f47afd7, SGQA 13/13) ─► Beheading SG адаптер (PL работа) ─► Beheading in-game QA (PC)
MineColonies+Structurize compile после пиков ─► полные builds+server smoke (N15) ─► push (N11) ─► Мирный клиент QA
lang ru 100 % (21k) ─► push (N11) ─► клиентская проверка терминов/кириллицы (PC)
modpack-guide книга (статич. PASS) ─► GuideME runtime smoke (PC) ─► Ponder bridge (F2) ─► EMI bridge (F3) ─► kit-справочные цепочки
```

Больший рычаг: **N11 push** (разблокирует пакетную интеграцию и клиентский QA ещё 25+ репо) и **PC7 волна клиентского QA** (закрывает «NOT_RUN» для ~10 модов).
