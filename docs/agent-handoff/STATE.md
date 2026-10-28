# STATE — фактическое состояние (2026-10-28, PC OpenCode сессия 1)

## Обновление 2026-10-28 22:35 — вторая волна (PC-агент)

- N13: 33 push-а (26 репо + 6 форков + beheading репо main/feature) — см. docs/global-audit/EVIDENCE_INDEX «Push-партии 2026-10-28»; секрет-скан 0 хитов.
- N15: Structurize full build PASS 4м42с (wrapper 9.4.0 + opcScript); MineColonies full build PASS 3м05с (9.2.1 + opcScript); без обхода — FAIL (groovy-cache getDisablePropertyName).
- N10/N17: EO форк MehanikTMYT/EnderIO; port/26.1-nl (b2ff370b) опубликована (ls-remote OK).
- PL-адаптер: спасён в Git (beheading feature/sg-upgrade-adapter 0219788 + a32d948; compileJava/qaJar PASS; merge в main — только после server probe). /tmp-архив PL сохранён (sha256 95f35067…).
- N18: Mekanism-Extras — 17 dirty-файлов = работа другого NL-агента по Version-Lock 7e07b3d (provenance в корне репо); НЕ трогать, push/merge — за владельцем.
- PC: JDK25 найден (jdk-25.0.4.101-hotspot); QA-Set A (20 jar + SHA) доставлен; PC7 GUI NOT_RUN (ручной запуск); handoff PC.md добавлен.
- Graph A: data/graphs/mods-graph.json (278 узлов / 316 рёбер) готов к коммиту после refresh.
- N14: scripts/refresh.py идёт в фоне (PID 176990, лог /tmp/refresh-20261028.log; CurseForge пропущен).

## Выполнено 2026-10-28 (NL-сессия 2: Ender IO + апстрим-сверка + локализация)

9. **Ender IO — порт запущен и базово валидирован** (`upstream-refs/enderio`, ветка `port/26.1-nl`):    - базовая сборка неизменённой upstream-ветки 26.1 (e0a4647f, NeoForge 26.1.2.40-beta): BUILD
      SUCCESSFUL 10m38s (baseline-build.log);
    - NeoForge поднят на наш стек 26.1.2.122 — коммит `b2ff370b`; сборка PASS без единой правки
      кода (API-дрейф .40-beta→.122 компиляцию не ломает);
    - dev dedicated server смоук: STARTED + saved=yes; загрузились enderio + modded-conduits +
      upstream AE2 26.1.6-alpha + RS 3.0.5 + Jade/JEI/Curios/Athena/GuideME (только dev-зависимости);
      3731 рецепт; ошибка Jade (shearable collector) — Jade-сайд, косметика;
    - gametests upstream (`runGameTestServer`): **114 Passed / 0 failed** — item/fluid/energy
      кондуиты (round-robin, приоритеты, фильтры, break), Alloy Smelter, SAG Mill, Soul Binder,
      Capacitor Bank (merge/remove/split), регрессии 1211/1309/1436, fire crafting;
    - пробы регистрации (RCON setblock/data get): alloy_smelter, sag_mill, vat, conduit ставятся,
      BE-данные машин (RedstoneControl/Energy/Items/IOConfig/CraftingTaskHost) пишутся; перезапуск
      того же мира — машины и их данные сохраняются; datapack-реестр `enderio:conduit` резолвится
      (give с цитированным значением парсится);
    - **сравнение с официальной Modrinth v9.0.6-alpha (26.1.2)**: jar стартует на .122 в
      srv26-окружении (Done 15.4s, рядом наш AE2 26.1.12-SNAPSHOT и пр.), НО в официальной сборке
      addon-модуль содержит ТОЛЬКО RS-кондуиты — AE2 ME-кондуитов (классы+JSON) нет вообще;
      наш порт (свежая 26.1-ветка) содержит и ME, и RS. Вывод: REBASE с нашим портом обоснован;
    - модуль Mekanism-кондуитов в upstream 26.1 полностью закомментирован и написан под старые API
      (IChemicalHandler, legacy ConduitDataType) — нужен переписанный модуль против нашего
      homebaked Mek 10.8.0 (Capabilities.CHEMICAL = ResourceHandler<ChemicalResource>,
      transfer API 26.x). Объём ~1.9k строк; план переписи готов (шаблон — AE2-модуль);
    - AE2-совместимость ME-кондуитов: все используемые appeng-символы есть в API-jar нашего форка
      (26.1.11-SNAPSHOT): AECapabilities.IN_WORLD_GRID_NODE_HOST, GridHelper, AEItemIds/Components
      FACADE, AEColor, AECableType, GridFlags, IManagedGridNode, IGridNode(Listener).

10. **Апстрим-сверка «самые свежие против наших»** (по таблице 2026-10-27):
    - MineColonies version/1.21: дельта от нашей базы — 38 коммитов; отобрано и перенесено 11
      (список в COMMITS.md), arrow-crash пропущен (наш hurtServer-фикс полнее); крупные фичи
      (armour render, ladder tracking, JM overlay, tavern music, graveyard qol, build order,
      request fixes, pickup-security) — оценены, перенесём по мере надобности;
    - Structurize version/1.21: 7 коммитов; 6 cherry-pick, fault-tolerant BE render уже был в
      порту (пропущен);
    - Ender IO: 26.3-ветка существует (MC 26.3), feat-ветки machine-crafting-rewrite —
      референс для следующих шагов; базой остаётся 26.1 (ровно наш MC);
    - Silent Gear master (порт 26.2) — не переносить (целевая 26.1.x); офиц. 4.2.3 (26.1.2)
      и 4.3.0 (26.2) есть на Modrinth;
    - ExpandedAE forge/1.20.1 (EMI recipe tree) — только оценка, целевая neo/1.21.1.

11. **Локализация ru_ru (задача пользователя «все порты до 100%»)**: свежий аудит 42 namespaces
    (`lang-audit-full-20261028.txt`); официальный импорт дал: MI 78/431 (2.5.11), остальное —
    релизы без ru (SG 4.2.3: 0 совпадений ключей — у нашей ветки другой набор ключей, разбирать
    отдельно; Mek офиц. 10.7.19 — 1287 ключей новее любой официальной RU). Ручной backlog
    ~4.6k строк, приоритеты: Mekanism core/tools/additions/generators → MI остаток → TFC
    (firmavanilla+mctfc) → Silent Gear → остальные мелкие. Список — в TASKS.md (N8).

12. **Инфраструктура NL**: диск был 99% (2 GB) — почищены regenerable-кэши (ng_execute,
    neoformruntime/intermediate_results, старые build/ ворквудов) → 11 GB свободно;
    **удалённый opcScript ng7 сломал конфигурацию LDT-деревьев** (Groovy macro cache crash) —
    gradle-bg.sh теперь автоматически подставляет локальный
    `-PopcScript=/root/home/forks/OperaPublicaCreator/gradle/mod.gradle` (как и qa_server.sh);
    Graphify: enderio зарегистрирован (projects.yaml), self-граф 9865/38676, with-deps (ae2+emi)
    34516/129923; plan-граф +3 шага (eio_base/eio_conduits/eio_qa); graphs опубликованы
    (/var/www/graph + PL-зеркало).

## Выполнено 2026-10-28 (NL-сессия 3: русская локализация портов)

13. **Локализация: 21 089 ключей en, 0 пропущенных** по 43 namespaces активных портов
    (аудит `final-audit2.txt`). Детали и список коммитов — в docs/localization.md и QA.md.
    Закрыты: Mekanism-стек полностью (3161+472+370+800), MI (1861), Silent Gear (1200),
    TFC-группа firmavanilla+mctfc (507), MineColonies Tweaks/Compatibility (285), mctradepost,
    MEGA Cells, AE2WTLib, ae2colonies, colonylink, colonypathing, gacha-группа, optimization,
    UEI, Hordes, Create/Ponder/Flywheel мелочь. Исправлены 5 сломанных плейсхолдеров
    (SG ×3, Hordes, Create time_of_day).
    Отложено намеренно: ALI (1485, datagen-структура), Mek-Extras/MoreMachine («= англ.»,
    чужие деревья в работе).
    Коммиты в 25+ репозиториях, все локально (push не выполнялся — см. TASKS.md N11).

## Выполнено в этой сессии (PC OpenCode сессия 1)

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
