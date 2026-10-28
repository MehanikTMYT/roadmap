# Beheading — «Обезглавливание»

Статус на 2026-10-28: **математическое ядро реализовано и проверено; мод-оболочка 0.2.0 собрана (коммит d98b6c7, ветка main); runServer smoke и runtime-подтверждение Silent Gear trait ещё не выполнены**. Независимая расширяемая система для Minecraft 26.1.2 / NeoForge 26.1.2.122 / Java 25.

## Найденные основания и открытые вопросы

Silent Gear: локальный 4.2.3-fleet.1 (012ffa34), Silent Lib 11.2.0. Найдены TraitEffect, реестр TraitEffectTypes, AttachDataComponentsTraitEffect, TraitBuilder, UpgradeGearPart / UpgradePartBuilder, TraitHelper, GetTraitsEvent и существующие loot modifiers. Это кандидаты API: конкретная схема улучшений и поведение одинаковых частей ещё не проверены. Исходники `/root/home/forks/silent-stack/Silent-Gear`.

Нужно закончить инвентаризацию Just Mob Heads и других поставщиков голов по реальной сборке, исследовать текущие зачарования/loot API, Looting и атрибуцию смерти. Отсутствие совпадений в отдельных каталогах не доказывает отсутствия мода. Новый upstream Silent Gear master на 26.2 не является основанием менять нашу целевую версию; 26.1.x не изменилась.

## Архитектура и баланс

Общий Core: BeheadingCalculator, HeadDropRegistry, MobHeadResolver, BeheadingConfig. Отдельные optional-адаптеры Silent Gear, vanilla и реально найденных head-модов. Данные: зачарование/теги, рецепты, карты сущность→голова, loot-конфигурация, ru_ru/en_us. Разделить серверную механику и клиентские подсказки.

Предварительные значения пользователя: зачарование I/II/III = +5/+10/+20 процентных пунктов; модуль уровней 1–4 = +10/+17/+22/+25 п. п. Материальный trait — настраиваемый, не добавлять всем материалам. Это проектные значения, не уже применённый баланс.

По умолчанию `gearBonus = max(traitBonus, upgradeBonus)`, `finalBonus = max(enchantmentBonus, gearBonus)`. Добавлять его к исходному шансу в едином механизме с настраиваемым пределом; Looting учитывать в исходной механике, не начислять дважды. Режим сочетания источников конфигурируемый. Гарантированную оригинальную добычу и заряженного крипера не уменьшать ограничителем бонуса.

Ключевой инвариант: если другой мод/loot table уже бросает шанс головы, изменять этот бросок, **не добавлять независимый**. Если безопасной точки нет — явно отключить бонус для такого провайдера и описать альтернативу; не выдавать несовместимость за рабочую интеграцию. Различать существующий дроп, предмет головы без дропа и отсутствие головы. Последняя категория не получает произвольный предмет без настройки.

## Этапы

| № | Этап | Результат / критерий |
|---|---|---|
| 1 | Исследование — выполняется | Точные версии, лицензии, head-моды, зачарования, trait/upgrade/datapack APIs, точки loot/kill без дублирования |
| 2 | Проектирование | Контракт расчёта и владения броском, карта Java/datapack, источники бонусов, безопасная optional-загрузка |
| 3 | Базовая реализация | Единый калькулятор, современное зачарование I–III, теги мечей/топоров/совместимого оружия, настройки и Looting |
| 4 | Silent Gear | Пользовательский материальный trait и datapack при поддержке; четыре уровня upgrade, замена уровня если одинаковые части не складываются |
| 5 | Совместимость | Vanilla, datapack heads, фактически найденные моды; единственный бросок, сохранение guaranteed/charged-creeper loot |
| 6 | Баланс и рецепты | Раннее слабое зачарование, поздние upgrade; реальная стоимость/ресурсы, без обязательных Create/Draconic зависимостей |
| 7 | Проверки и поставка | Автотесты и доступные runtime-сценарии, исправления, инструкции build/install, ограничения |

Не менять ядро Silent Gear, если хватает аддона. Не копировать несовместимо лицензированный код. Совместимость зачарований настраивать стандартными игровыми механизмами. Прогрессию и стоимость уточнять по фактической сборке; не менять посторонний баланс.

## Конфигурация

Предусмотреть enableEnchantments, enableSilentGearIntegration, enableMaterialTraits, enableUpgradeModules, enchantmentBonuses, upgradeBonuses, maximumHeadDropChance, stackingMode, requirePlayerKill, allowProjectileKills, allowAutomationKills, enableVanillaHeads, enableModdedHeads, mobBlacklist, mobWhitelist. Формат адаптировать к проекту, валидировать диапазоны. Клиентское отображение отделить от серверного баланса.

По умолчанию только допустимое убийство игроком с подходящим оружием. Проверить меч, топор, крит, Silent Gear, DOT, огонь, снаряд, другого игрока, моба и автоматизацию. Одна смерть — не более одного начисления системой; учитывать несколько loot modifiers.

## Приёмка — тесты нового мода ещё не выполнялись

Все три enchantment-уровня и четыре upgrade-уровня; enchantment+upgrade, trait+upgrade; оружие без эффекта; отсутствие головы; guaranteed head; Looting; Just Mob Heads при наличии; отсутствие двойной добычи; dedicated server; сохранение оружия после reload мира. Границы 0%, 100% и configured cap; отсутствие optional-зависимостей. ru_ru/en_us: названия, описания, подсказки несовместимости и шансы в Silent Gear/EMI.

Итоговый отчёт: созданные компоненты, использованные API, работа enchantment и установка/повышение модуля, формула, адаптеры, ограничения, реальные результаты тестов, сборка/установка и дальнейшие возможности. Для каждого этапа перечислять файлы и доказательства; запланированное не отмечать реализованным.

## Дополнение аудита API — 2026-10-27

`GearSmithingRecipe.assemble` копирует входное оружие и вызывает `applyUpgrade` с этим результатом. Текущий `UpgradeSmithingRecipe.applyUpgrade` создаёт ещё одну локальную копию, добавляет часть в неё и не возвращает её: исходный результат остаётся неизменным. Это установленный по коду дефект существующего порта; runtime-регрессия и исправление ещё предстоят.

`MISC_UPGRADE.maxPerItem=256` не означает разрешение одинаковых частей: рецепт проверяет `!GearData.hasPart`. Возможный путь аддона — отдельный smithing recipe с последовательной заменой собственного модуля и использованием GearData/PartInstance; это пока проектное решение. `UpgradeGearPart.getType()` всегда возвращает MISC_UPGRADE, поэтому задать собственный тип слота только полем JSON недостаточно.

`AttachDataComponentsTraitEffect` действительно поддерживает DataComponentPatch.CODEC/STREAM_CODEC и применяет компоненты после recalculation. Для эффекта от материала нужно проверить очистку компонента при удалении trait; без такой проверки сохраняемый компонент нельзя считать надёжным источником текущего бонуса. Альтернатива — чтение актуальных traits через TraitHelper.

## Реализованный инкремент

NL `/root/home/forks/beheading`: BeheadingCalculator, immutable BeheadingConfig, StackingMode, тесты и scripts/build-core.sh. Java 25 build PASS; **10277 assertions** проверили уровни/сочетания, выключение источников, invalid inputs, cap и сохранение base chance. По умолчанию MAX; дополнительные режимы ADD_CAPPED, ENCHANTMENT_ONLY, GEAR_ONLY. Калькулятор не вызывает RNG и не выдаёт предметы. Base chance уже включает оригинальный Looting; cap не уменьшает исходный шанс.

Этап 3 выполнен только для расчёта. Enchantment и runtime adapters не реализованы. JAR — библиотека, не устанавливаемый мод; число assertions не является результатом игровых тестов. Документы: forks/beheading/docs/AUDIT.md и VALIDATION.md.

### Инкремент 0.2.0 (2026-10-28, PC OpenCode сессия 1)

Игровая оболочка мода реализована и закоммичена (`d98b6c7`, ветка `main` на NL):
- зачарование `beheading:beheading` — data-driven (`data/beheading/enchantment/beheading.json`);
- `MobHeadLootModifier` — NeoForge global loot modifier, единственная точка броска; пропускает бросок, если лут уже содержит любой head item из карты (без двойных дропов поверх других head-систем);
- карта `mob → head item` из `data/<ns>/heads/*.json` (в jar — `default.json`, datapack переопределяет); несоответствие = «нет головы», предметы не придумываются;
- серверная конфигурация: бонусы зачарования (3 уровня), Silent Gear upgrade (4 уровня), максимальный шанс, режимы наложения (MAX / ADD_CAPPED / ENCHANTMENT_ONLY / GEAR_ONLY), ванильные/моддовые мобы, blacklist/whitelist;
- optional Silent Gear интеграция: `ModList.get().isLoaded("silentgear")` guard + ленивый nested `Impl`, trait `beheading:beheading` через `TraitHelper.getTraitLevel`, бонус уровня × `MATERIAL_TRAIT_BONUS_PER_LEVEL`;
- адаптация под API NeoForge 26.1.2.122: `SimpleJsonResourceReloadListener.apply(T, ResourceManager, ProfilerFiller)`, `ModList.get()`, `NeoForge.EVENT_BUS`, `ModConfigEvent.Loading/Reloading`, `ModContainer.registerConfig(...)`;
- `./gradlew compileJava` + `./gradlew test` PASS (JUnit 7/7: границы, режимы, invalid input, immutable snapshot, сетка 101×101 base×cap).

Ещё не подтверждено runtime-запуском: загрузка мода на dedicated server, actual Silent Gear trait-уровень на собранном инструменте, производственный smoke (один убийство = максимум один дополнительный head). Задачи N2 (см. docs/agent-handoff/TASKS.md).
