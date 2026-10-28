# STATE — фактическое состояние (2026-10-28, PC OpenCode сессия 1)

## Выполнено в этой сессии

1. **Silent Gear**: дефект `UpgradeSmithingRecipe`/`CoatingSmithingRecipe` — оба наследника
   `GearSmithingRecipe.applyUpgrade(stackToModify, upgradeItem)` игнорировали контракт: работали
   только с локальной копией `stackToModify.copy()`, которую затем не использовали. Рецепт
   "применялся", но результирующий предмет не менялся. Исправлено: оба метода теперь мутируют
   переданный `stackToModify` (в `assemble()` это уже копия).
   Коммит: `5cd2bdd4` на `fleet/26.1.x` в `/root/home/forks/silent-stack/Silent-Gear`.
   Второй дефект, найденный SGQA probe: `matches()` пропускал no-op апгрейды (дубликат части
   или невалидный input) — стол съедал добавку при неизменном результате. Исправлено: `matches()`
   требует реальной применимости (`canApplyTo`), `assemble()` возвращает EMPTY при no-op,
   перекрытие (re-coat) легально. Коммит: `2f47afd7` на `fleet/26.1.x`.
   **SGQA runServer: 13/13 PASS + SGQA COMPLETE (probe5)** — контракт подтверждён на живом
   сервере (NeoForge 26.1.2.122, Java 25). Способ запуска probe: qaJar копируется в
   `runs/server/mods/`; `modSource qa` в NG 7.1 не работает (композит-коллизия toml).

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

## Выполнено во второй сессии (2026-10-28)

4. **Beheading — GLM-фикс** (`060fef2`, main): GLM-JSON `mob_heads.json` писал условие
   ключом `type` — в NeoForge 26.1.2 `LootItemCondition.TYPED_CODEC` диспатчит по ключу
   `condition`, поэтому GLM не парсился (run4: `No key condition in MapLike`) и мод
   работал без бонус-броска. Условие удалено полностью (`conditions: []`): поведение
   (`requirePlayerKill`/`allowAutomationKills`) определяется конфигом в
   `MobHeadLootModifier` — datapack-условие было бы статическим и конфликтовало бы
   с динамическим конфигом.

5. **Beheading — config timing-фикс** (`c218ce7`, main): `HeadChanceRoller.refreshBalance()`
   в конструкторе мода читал конфиг до его загрузки (SERVER-конфиг грузится с сервером) —
   `IllegalStateException: Cannot get config value before config is loaded`, warning
   `Invalid Beheading config` с run3, мод работал на DEFAULT. Начальное значение —
   статический DEFAULT; реальные значения берутся в `ModConfigEvent.Loading/Reloading`.

6. **SG Pack Materials 1.0.0** (`/root/home/forks/sg-pack-materials`, ветка `main`,
   коммиты `32e4e83` + `3bec2da`): data-only NeoForge мод (без Java) — 59 Silent Gear
   материалов для модов, уже портированных в модпаке; инструменты/оружие/броня из них
   собираются в SG станциях. Состав: AE2 (certus_quartz, fluix), Refined Storage
   (silicon), The Undergarden (cloggrum, froststeel, forgotten_metal, utherium + 4 дерева),
   Regions Unexplored (23 дерева), Modern Industrialization (stainless_steel, chromium,
   tungsten, iridium), Mekanism Extras (naquadah, cosmic_alloy), Ender IO (8 сплавов +
   6 кристаллов по ветке `26.1` + 5 легаси-сплавов на optional_tag «про запас»: copper_alloy,
   crystalline, crystalline_pink_slime, melodic, stellar — скрыты до возврата тегов).
   Mekanism-металлы (osmium, refined_obsidian, refined_glowstone, steel, bronze, lead, tin,
   uranium) уже покрыты материалами самого Silent Gear. Техника: файлы в
   `data/sgpackmaterials/silentgear_materials/` (SG сканирует все namespace — конфликтов
   с `silentgear:*` нет); ingredients — `silentgear:optional_tag` (мод отсутствует →
   материал скрыт); harvest tiers — ванильные `minecraft:incorrect_for_*_tool` теги;
   деревья — `parent: silentgear:wood` + собственные теги `sgpackmaterials:wood/<name>`
   (SG декодирует материалы против VanillaRegistries, где модовые item-id не резолвятся —
   run5 FAIL → 3bec2da); переводы en_us/ru_ru (59 ключей).
   **run6: Materials loaded 131→190, все 59 декодированы, сервер поднялся.**

7. **Ender IO upstream-клон** (`/root/home/forks/upstream-refs/enderio`, depth-1):
   default (1.21.1, `52dfc93`) + ветки `26.1` (таргет ровно MC 26.1.2 + NeoForge
   26.1.2.40-beta — база будущего порта), `26.3`, `1.20.1`. Сверка материалов по веткам:
   наборы тегов (8 ingots + 6 gems) одинаковы в 1.21.1/26.1/26.3; `copper_alloy` и
   легаси-сплавы удалены upstream — включены в SG-пак «про запас» на optional_tag.

8. **Русский перевод**: beheading ru_ru полон для текущего контента (4/4 ключа);
   sg-pack-materials — 59/59 материалов на en+ru.

## Открытые задачи

Полный список — в TASKS.md. Ключевые:
- Beheading: SG upgrade-адаптер (SilentGearHeadBonus.upgradeLevel() всегда 0 — не реализовано);
  клиентский QA мода (Windows ПК);
- SG Pack Materials: клиентская проверка SG-верстака (видимость материалов в GUI);
- клиентский QA подтверждённых портов (Windows ПК);
- Mekanism Extras: сверка незакоммиченной работы другого агента;
- Modpack Guide Integration: Ponder/EMI adapters (FI);
- Palette Swap standalone; YAI конверсия;
- Ender IO порт (ветка 26.1) — не начат, референс и материалы готовы.

## Замечания

- `gradle.properties` (dirty в большинстве fork-репозиториев) — это обновления NeoForge до
  .122 от другого агента. Не коммитить/не перезаписывать без его задачи.
- Незакоммиченные правки в `mekanism-stack/Mekanism-Extras` (`port/26.1-nl`) — работа другого
  агента; SOURCE_PROVENANCE_NL.md объясняет происхождение. Не объединять.
- В `silent-stack/Silent-Gear` untracked `src/qa/` (SGQA probe) + правки build.gradle
  (qa sourceSet + qaJar) — незакоммиченная работа предыдущего агента (QA-режим), совместимая
  с fix `5cd2bdd4`. См. NL.md, прежде чем трогать.
