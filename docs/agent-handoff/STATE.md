# STATE — фактическое состояние (2026-10-28, PC OpenCode сессия 1)

## Выполнено в этой сессии

1. **Silent Gear**: дефект `UpgradeSmithingRecipe`/`CoatingSmithingRecipe` — оба наследника
   `GearSmithingRecipe.applyUpgrade(stackToModify, upgradeItem)` игнорировали контракт: работали
   только с локальной копией `stackToModify.copy()`, которую затем не использовали. Рецепт
   "применялся", но результирующий предмет не менялся. Исправлено: оба метода теперь мутируют
   переданный `stackToModify` (в `assemble()` это уже копия).
   Коммит: `5cd2bdd4` на `fleet/26.1.x` в `/root/home/forks/silent-stack/Silent-Gear`.
   Сборка `compileJava compileQaJava qaJar` — PASS (EXIT=0); qaJar содержит runtime-мод `sgqa`
   (`UpgradeProbe`), который проверяет, что result содержит установленную part.
   Дополнительно: в `build.gradle` добавлены `modSource project.sourceSets.qa` в `runs.configureEach`
   и перенос объявления sourceSet `qa` до runs-блока (runs DSL резолвит modSource энергично).
   Эти правки build.gradle — часть незакоммиченной QA-работы (см. COMMITS.md): без них sgqa
   не загружается при runServer, что и показал первый probe (мод не был в modSource).
   SGQA runServer probe запущен (`silentgear-runserver-probe3.log`), результат см. QA.md.

2. **Beheading мод 0.2.0** (`/root/home/forks/beheading`, ветка `main`, коммит `d98b6c7`):
   - зачарование `beheading:beheading` — data-driven (`data/beheading/enchantment/beheading.json`);
   - `MobHeadLootModifier` — NeoForge global loot modifier, единственная точка броска;
     пропускает бросок, если в луте уже есть любой head item из карты (без двойных дропов);
   - карта `mob → head item` из `data/<ns>/heads/*.json` (в jar — default.json, datapack переопределяет);
   - серверная конфигурация (NeoForge ModConfig.Type.SERVER): бонусы зачарования/апгрейдов,
     максимальный шанс, режимы наложения, вкл/выкл зачарований/SilentGear/трейтов/апгрейдов,
     ванильные/моддовые мобы, blacklist/whitelist;
   - optional Silent Gear интеграция: guard `ModList.get().isLoaded("silentgear")` + ленивый
     nested `Impl` (trait `beheading:beheading`, уровень × `MATERIAL_TRAIT_BONUS_PER_LEVEL`);
   - локализация `en_us`/`ru_ru`; trait data `data/beheading/silentgear_traits/beheading.json`;
   - правки под API NeoForge 26.1.2.122: `apply(T, ResourceManager, ProfilerFiller)` у
     `SimpleJsonResourceReloadListener`, `ModList.get()`, import `NeoForge.EVENT_BUS`,
     `ModConfigEvent.Loading/Reloading` слушатели, `modContainer.registerConfig(...)`;
   - JUnit-тесты `BeheadingCalculator` — 7 тестов (границы, режимы, invalid input, immutable
     snapshot, сетка 101×101 base×cap), `./gradlew test` — BUILD SUCCESSFUL;
   - `compileJava` под Java 25 — PASS. ядро-математика (`core/`) не менялась.

3. **agent-handoff**: каталог `docs/agent-handoff/` в roadmap repo (GitHub MehanikTMYT/roadmap):
   STATE/TASKS/GRAPH/PL/NL/FI/QA/COMMITS/BLOCKERS — опубликован (см. COMMITS.md).

## Открытые задачи

Полный список — в TASKS.md. Ключевые:
- SGQA runServer probe — результат SGQA (Silent Gear);
- Beheading: `./gradlew build` + runServer smoke нового мода; upgrade-адаптер (4 уровня) как
  следующий инкремент;
- клиентский QA подтверждённых портов (Windows ПК);
- Mekanism Extras: сверка незакоммиченныой работы другого агента;
- Modpack Guide Integration: Ponder/EMI adapters (FI);
- Palette Swap standalone; YAI конверсия.

## Замечания

- `gradle.properties` (dirty в большинстве fork-репозиториев) — это обновления NeoForge до
  .122 от другого агента. Не коммитить/не перезаписывать без его задачи.
- Незакоммиченные правки в `mekanism-stack/Mekanism-Extras` (`port/26.1-nl`) — работа другого
  агента; SOURCE_PROVENANCE_NL.md объясняет происхождение. Не объединять.
- В `silent-stack/Silent-Gear` untracked `src/qa/` (SGQA probe) + правки build.gradle
  (qa sourceSet + qaJar) — незакоммиченная работа предыдущего агента (QA-режим), совместимая
  с fix `5cd2bdd4`. См. NL.md, прежде чем трогать.
