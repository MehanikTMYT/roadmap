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
