# Журнал QA

| Дата | Проверка | Результат | Доказательства |
|---|---|---|---|
| 2026-10-27 | EMI Compendium 0.2.0 clean build, JAR-аудиты, dedicated server smoke | PASS | ports-audit-20261027/AUDIT.md, emi-*.log; SHA256 361c07ce... |
| 2026-10-27 | Universal Resources build + dedicated server | PASS | universal-build*.log |
| 2026-10-27 | Volcanic Mason build + qaJar + colony packet регрессия | PASS | volcanic-*.log, colony-packet-{before,after}.log |
| 2026-10-27 | warehouseWorkshop build + 4 JUnit + server smoke | PASS | warehouse-build.log |
| 2026-10-27 | greenhousegardener fix 496d82d + 32 tests + dedicated server | PASS | greenhouse-build.log, greenhouse-build-fixed.log |
| 2026-10-27 | ExpandedAE build с и без AE2WTLib | PASS | expandedae-*.log |
| 2026-10-27 | Applied Mekanistics 1051 функциональных assertions | PASS | mekanism-port-queue/QA_REPORT_applied-mekanistics.md |
| 2026-10-28 | Silent Gear compileJava+compileQaJava+qaJar после fix 5cd2bdd4 | PASS | EXIT=0 на NL |
| 2026-10-28 | Beheading NeoForge compileJava (Java 25, 26.1.2.122) после правок API 26.1.2 | PASS | `./gradlew compileJava` SUCCESSFUL (10 ошибок исправлены) |
| 2026-10-28 | Beheading JUnit BeheadingCalculator | PASS | `./gradlew test` — tests=7, failures=0, errors=0 |
| 2026-10-28 | Beheading мод 0.2.0 (Java) | коммит d98b6c7 (main) | см. COMMITS.md |
| 2026-10-28 | Silent Gear build.gradle конфигурация после переноса qa sourceSet | PASS | `./gradlew help` без ошибок (раньше: unknown property 'qa') |
| 2026-10-28 | Silent Gear runServer probe3 с `modSource qa` | FAIL: silentgear не загрузился — NG 7.1 объединяет main+qa в один композит, дублирующийся `META-INF/neoforge.mods.toml` вытесняет основной; FML: "Mod sgqa requires silentgear... not installed" | silentgear-runserver-probe3.log |
| 2026-10-28 | Silent Gear runServer probe4 (qaJar через mods/-папку) | PASS (7/8): найден дефект no-op smithing — matches() пропускал дубликат upgrade, рецепт съедал ингредиенты без результата | silentgear-runserver-probe4.log |
| 2026-10-28 | Silent Gear smithing no-op fix | коммит 2f47afd7 (fleet/26.1.x) | matches+assemble защищены: дубликат/невалидный input не потребляет ингредиенты |
| 2026-10-28 | Silent Gear runServer probe5 после fix 2f47afd7 | **PASS 13/13 + SGQA COMPLETE** | silentgear-runserver-probe5.log; smithing-контракт runtime-подтверждён |
| 2026-10-29 | ThermaDucts 1.0.2 dedicated сервер (26.1.2.122, Java 25, изоляция srv26-therma) | PASS старт (Done 21.5/9.7 s), kqueue-noise не модовый | agent-work/thermaducts-qa-20261029/server-test1.log |
| 2026-10-29 | ThermaDucts: сети itemducts 100/500/1000 + 17 резонант-серво + 305 energy ducts | PASS: TPS 20,00–20,03 (vanilla /debug 600–1204 тиков), JFR ~20–25 % тика; ~/1,1 ГБ RSS |thermaqa*.jfr + build*.log |
| 2026-10-29 | ThermaDucts item E2E: basic 11 труб; impulse 10 труб; рестарт-проверки | PASS delivery (source опустел, приёмник получил 64/стик) | /data get NBT в server-test1.log |
| 2026-10-29 | ThermaDucts energy-механика: чтение MIT-кода + NBT (EnergyShare, GridEnergyStorage, SuperConductorGrid) | факты зафиксированы в docs/thermaducts-qa.md; FE-перенос между машинами требует клиента | docs/thermaducts-qa.md |
| 2026-10-30 | Super-Laminar halving найден и чинен: per-op SnapshotJournal танка + FIFO close-order NeoForge; `FluidGridTank` → один персистентный journal (коммит `8ffb075`) | PASS: приёмник=1 → int-max mB/тик; 2 приёмника → ровно 50/50 (Δ81 mB/~260 G); totals=поставке | logfix-1030/, jar `138bc992…` |
| 2026-10-30 | Item-flight persistence: два mid-flight рестарта (chest→40 труб→barrel) | PASS: приёмник собрал ровно 256/256 стиков, без дублей/потерь | logfix-1030/final-jar-server.log |
| 2026-10-30 | Energy-буфер при unload/reload: заряд resonant-сети (donor push 125 000) → stop → region-дамп → reload | PASS: `EnergyShare=125000` на диске; после reload `pushedTotal` не растёт (буфер полный) | logfix-1030/region-bes.txt |
| 2026-10-30 | Стресс на fix jar: ~2100 Super-Cryo + fluid/item сети + активные доноры | PASS: TPS 20,01 (1202 тика/60 с), JFR в тике 9,9 %, RSS ~1,7 ГБ | fixstress2.jfr |
| 2026-10-30 | Финальный чистый build fix-ветки без debug-логов | PASS: unit 176/176; jar SHA `138bc992…`; debug-билд `87b9c3c5…` сохранён | qa-fixes-final-sha256.txt |
| 2026-10-30 | DynamiDucts 1.2.0 26.1.2: прямое CF-скачивание (без ключа), SHA 586cc47b, старт 26.1.2.122 (Done 28 c), swap мягкий | сравнение по дефект-матрице done (§12): same-deffects structurally; halving в dyna отсутствует; servo headless не поднялся | qa-артefакты logfix-1030/dynamiducts-compare.log.gz |
| 2026-10-28 | Beheading `./gradlew build` | PASS | beheading-0.2.0.jar (42 файла; mods.toml, GLM json, heads, trait, lang) |
| 2026-10-28 | Beheading runServer smoke1 | FAIL: JPMS ResolutionException — silent-gear jar (shadowed) уже содержит классы Silent Lib; отдельный silent-lib мод дублирует пакеты | beheading-runserver-smoke1.log; фикс df6e039 (localRuntime только silentgear jar) |
| 2026-10-28 | Beheading runServer smoke2 (после df6e039) | FAIL: silentgear мод загрузился, но требовал silentlib (required-зависимость в mods.toml) — single-jar вариант не работает | beheading-runserver-smoke2.log |
| 2026-10-28 | Beheading runServer run3 (clean SG jar + отдельный silent-lib) | запущен; результат не заявлен | beheading-runserver-run3.log |
| 2026-10-28 | Beheading run4 (после GLM-дефекта): GLM `Couldn't parse 'beheading:mob_heads'` — условие писалось ключом `type`, в 26.1.2 нужен `condition` (LootItemCondition.TYPED_CODEC dispatch) | FAIL → коммит 060fef2 (условие удалено полностью: код сам проверяет requirePlayerKill/allowAutomationKills, конфиг динамический) | beheading-runserver-run4.log |
| 2026-10-28 | Beheading config timing: `refreshBalance()` в конструкторе читал конфиг до его загрузки (IllegalStateException + Invalid config warn с run3) | FIX → коммит c218ce7 (статический DEFAULT до Loading/Reloading событий) | run4.log строки 21408-21414, run3.log 21408 |
| 2026-10-28 | Beheading run5/6 (после 060fef2 + c218ce7): GLM парсится, `Invalid Beheading config` отсутствует, сервер поднялся | PASS | beheading-runserver-run6.log |
| 2026-10-28 | SG Pack Materials: run6 — мод sgpackmaterials 1.0.0 (data-only, entrypoints []), SG Materials loaded 131→190, все 59 декодированы без ошибок | PASS | beheading-runserver-run6.log (Decoding sgpackmaterials ×59, line 21651+ отсутствует) |
| 2026-10-28 | SG Pack Materials run5: wood-материалы с item-id ingredient — FAIL старта сервера: DataResourceManager декодирует в VanillaRegistries (без модовых предметов) | FAIL → коммит 3bec2da (per-wood теги sgpackmaterials:wood/<name>) | beheading-runserver-run5.log 21651 |
| 2026-10-28 | Silent-Gear артефакт-аудит | fleet.1 jar противоречив: Silent Lib классы вшиты, но mods.toml требует silentlib → jar не работает как мод. Для runServer нужен non-shadowed артефакт (пересборка — задача fleet-сборщика) | build/libs/silent-gear-...-fleet.1.jar vs pack-libs/compat/silent-gear-...-4.2.3.jar |
| 2026-10-28 | Ender IO: базовая сборка ветки 26.1 (без изменений, NeoForge 40-beta) | PASS | baseline-build.log: BUILD SUCCESSFUL in 10m38s, GRADLE-EXIT=0 |
| 2026-10-28 | Ender IO: сборка на нашем NeoForge 26.1.2.122 (коммит b2ff370b, ветка port/26.1-nl) | PASS | neo122-build.log: BUILD SUCCESSFUL in 5m17s, GRADLE-EXIT=0; правок кода не потребовалось |
| 2026-10-28 | Ender IO: dedicated server смоук (dev, :enderio:runServer) | PASS | smoke-core: STARTED, saved=yes; моды incl. AE2 26.1.6-alpha/RS/Jade/JEI; 3731 рецепт; Jade loot_table-ERROR — Jade-сайд |
| 2026-10-28 | Ender IO: gametests upstream (:enderio:runGameTestServer) | **PASS 114/0** | gametest-summary-20261028.md: item/fluid/energy кондуиты, Alloy Smelter, SAG Mill, Soul Binder, CapBank merge/remove/split, регрессии 1211/1309/1436 |
| 2026-10-28 | Ender IO: пробы регистрации (setblock/data get: alloy_smelter, sag_mill, vat, conduit) | PASS | smoke-persist-place/verify: BE-данные (Energy/Items/IOConfig/RedstoneControl) пишутся и переживают рестарт мира |
| 2026-10-28 | Ender IO: datapack-реестр enderio:conduit (give с цитированным значением) | PASS (parse) | smoke-format-probe-rcon.txt: `enderio:conduit="enderio:me"` парсится → запись реестра существует |
| 2026-10-28 | Ender IO: официальная Modrinth v9.0.6-alpha (26.1.2) на нашем .122 (srv26-окружение) | PASS старт / **нет ME-кондуитов** | eio-official: Done 15.4s рядом с нашим AE2 fork; в jar отсутствуют классы+JSON AE2-модуля (только RS) — наш порт перекрывает |
| 2026-10-28 | MineColonies: 10 cherry-pick upstream version/1.21 + 1 skip | compile после пикапов — валидация отдельной сборкой (см. mc-upstream-picks-build3.log) | хэши в COMMITS.md |
| 2026-10-28 | Structurize: 6 cherry-pick upstream version/1.21 + 1 skip (#855 уже в порту) | compile после пикапов — валидация отдельной сборкой | хэши в COMMITS.md |
| 2026-10-28 | LDT-деревья (MineColonies/Structurize): eval crash «getDisablePropertyName/MacroCallTransformingVisitor» | НЕ код — удалённый opcScript ng7 не компилируется gradle 9.2.1; фикс: локальный -PopcScript (patched gradle-bg.sh) | mc-upstream-picks-build2 vs build3/help с OPC: BUILD SUCCESSFUL |
| 2026-10-28 | Диск NL 99% (2 GB) → регрессивные падения конфигурации | cleaned: ng_execute, nfrt intermediate_results, старые build/ → 11 GB | df, список в STATE.md |
| 2026-10-28 | Локализация: финальный аудит 43 namespaces активных портов | **PASS: 21 089 ключей en, 0 пропущенных** | final-audit2.txt; по-репо детали в localization.md |
| 2026-10-28 | Локализация: Mekanism 4 ns | PASS 100% (было 59/69/59/40%) | mekanism/tools/additions/generators ru_ru.json, коммит ad131a5b7 (только lang-файлы; чужой staged JEI-стейт восстановлен) |
| 2026-10-28 | Локализация: MI 100% | PASS | миграция 315 tag-ключей + 41 ручной, сломанных 0 |
| 2026-10-28 | Локализация: Silent Gear 100% + SilentLib 100% | PASS | +586 ключей, 3 сломанных формата исправлены (part.type.main, blueprint_book.selected, repair_kit.material) |
| 2026-10-28 | Локализация: TFC firmavanilla 100% + mctfc 100% | PASS | генератор по словарям TFC-глоссария (20 камней ×5 форм, 32 дерева, 16 цветов, медь, лампы) |
| 2026-10-28 | Локализация: остальные 30+ ns | PASS 100% | mctradepost/MEGA/AE2WTLib/ae2colonies/colonylink/cpe/gacha×2/colortooltips/confluence/treasurebags/greenhouse/fastbench/moreculling/particle_core/UEI/hordes/create/ponder/flywheel/ae2/MC/BG2-26 (миграция)/tweaks/compat/warehouse/ae2things |

## Замечания по beheading (актуальные, не блокеры)

- ~~GLM-JSON условие `minecraft:killed_by_player`~~ — исправлено (060fef2): условие удалено,
  поведение определяется конфигом в коде MobHeadLootModifier.
- Карта heads содержит 6 ванильных мобов; datapack/другие моды добавляют остальных.
- Русский перевод мода полон для текущего контента (en_us = ru_ru, 4 ключа: зачарование, desc, SG-трейт, desc).

## Не выполненные проверки (все остаются открытыми)

- Клиентский QA: EMI Compendium / Universal Resources / Volcanic Mason / greenhousegardener / warehouseWorkshop (Windows ПК).
- SGQA runServer результат — не объявлен до чтения лога probe3.
- Beheading: Silent Gear upgrade-адаптер (SilentGearHeadBonus.upgradeLevel() всегда 0 — не реализовано;
  трейт-уровень подтверждён runtime-декодом, но числовой бонус в бою не проверен) и runtime-проверка
  upgrade-модулей beheading — ждёт non-shadowed fleet jar.
- Beheading: поведение при нескольких убийствах подряд; проверять в runServer через /kill.
- SG Pack Materials: в SG GUI материалы видны только при наличии их тегов в рантайме —
  клиентская проверка крафта (верстак SG) не выполнена; серверный run6 подтверждает только загрузку данных.
- Mekanism Extras: сборка после незакоммиченных изменений (другой агент) — не перепроверена.
- Palette Swap standalone (без MineColonies).
- YAI: Kotlin→Java, серверные проверки после 9aaa462.
- GuideME: клиентская проверка resource-pack, Ponder bridge, EMI bridge.
- Ender IO: порт ветки 26.1 не начат (клон-референс в upstream-refs/enderio; SG-материалы уже готовы).
