# Технологические интеграции и прогрессия — реальное состояние 10-28

Данные собраны из логов/деревьев сборки и handoff-документов (см. EVIDENCE_INDEX.md). Баланс-пункты раздела «Rebalance-рекомендации» — только рекомендации; любое изменение согласуется с владельцем.

## Энергетика

- **Ender IO (port/26.1-nl, HEAD `b2ff370b`)**: собственная EEJ-подобная система (Capacitor Bank, энерго­кондуиты). Gametest: 114/0 PASS (baseline и neo122, run`neo122-build` 10-28). Кондуиты покрыты тестами: item/fluid/energy — round-robin, приоритеты, фильтры.
- **Mekanism 10.8 (homebaked, NF 26.1)**: химические/тепловые капабилити как `Capabilities.CHEMICAL` = `ResourceHandler<ChemicalResource>` и `Capabilities.HEAT` — совместимы с NF-слоем; базовые статусы — по `mods.yaml`. Детальная матрица Mek→NF-интеграций — см. MOD_STATUS.md.
- **Modern Industrialization 2.6.0 (fork `a8729d93a`)**: собственный EU + steam. UI/справочник живой через GuideME; ин­теграция с pack-страницами не тестировалась на клиенте.
- **FE-конверсия между системами**: единый FE↔EEJ↔EU мост отсутствует; конверсия идёт только на «чужих» совместимых линиях (BC-energy-like tunnels, official mod-capabilities). Рецептов/целевых значений конверсии для pack не утверждено — см. N7.
- Рекомендация (только предложение): не строить «единый EU»; использовать_COM_recepspec существующий Mek-tender-подход для пунктов openness с COM-интеграцией; это обсуждается на встрече с владельцем (UNCHANGED, запись в EVIDENCE_INDEX не проверялась ⇒ UNVERIFIED).

## Транспортировка

- **EO кондуиты**: item/fluid/energy PASS (см. выше); ME-кондуиты поддержаны нашим fork (upstream‑официальный 9.0.6-alpha их НЕ содержит ⇒ держать port/26.1-nl как источник для pack). RS-кондуиты — официальные (без наших правок).
- **AE2 / RS автокрафт-сети**: согласованы, маркеры SM-run PASS использовались как smoke-точки входа (AE2 26.1.12-SNAPSHOT + MEGA-cells; см. AGENT_ACTIVITY.md). Автокрафтинг не покрывается gametest — это runtime-функциональность (UNVERIFIED/не тестировалось в game).

## Химия/материалы — дубликаты

- **Задокументировано** в SGPM: 59 материалов для портируемых модов (AE2 certus/flux, RS silicon, UnderGarden 4+4 wood, Regions_Unexplored 23 wood, MI stainless/chromium/tungsten/iridium, Mek-Extras naquadah/cosmic-аллой, EO 8 сплавов + 6 кристаллов, 5 legacy-материалов «про запас»).
- Отказ/усы: Mek-металлы покрыты нативными материалами Silent Gear — НЕ дублировать их в SGPM (исключено из объёма пакета данных по handoff, см. BLOCKERS.md D5-строку для SGPM-tags).
- Горизонт дубликатов MI↔EO (сталь, кристаллы): предполагаемые коллизии зафиксированы; точная таблица дублей не сверена ⇒ UNVERIFIED, не вносится в roadmap как факт.

## Системы руководств

- **GuideME 26.1.14-beta**: data-driven книга через `assets/<ns>/guideme_guides/<path>.json` (+ `_ru_ru/`-страницы). Наша книга `modpack_guide:book` (5 глав, branch `integration`, коммиты `531e0d4` + `cd652fc`), VALIDATION/AUDIT-скрипты PASS. Runtime/клиентская генерация книги на 26.1 не проверена.
- **Ponder (наш планированный слой)**: реестр требует component-ID (`SceneRegistryAccess.doScenesExistForId / compile(Identifier)`); `PonderUI.of` без регистрации грузит пустой список ⇒ перед использованием сценария обязателен pre-check; скрипты-check в репо отсутствуют (FI-артефакты PonderLink в репо не найдены ⇒ UNVERIFIED as "not realized yet").
- **EMI Compendium 0.2.0 (`4627b1f`)**: мосты для маяков/профессий и др.; использование как EMI-плагин для pack-сценариев. Джей/REI удалены из pack — политика «EMI-only viewer»; при портах не добавлять JEI-адаптеры (соглашение handoff, соблюдается).

## Колонии

- **MineColonies 1.1.1397 + кластер аддонов**: Tweaks, Compatibility, AE2Colonies, ColonyLink, Pathing, CC (universal resources), VolcanicMason, warehouseWorkshop, greenhousegardener, minecolonies-tfc — крупнейший кластер форков в pack (см. REPOSITORIES.md). Визуальная QA колонии PASS 10-25 (см. QA_MATRIX.md Q8).
- Building Tool-интеграция идёт через `BuildingServerActions` версии 1.21-snapshot — НЕ портирована; вопрос в backlog равенный к N7/N14 (только наблюдение, не автоправка).

## Известные тех. дефекты в pack (подтверждённые)

- **SG datapack `silentgear:sapling/netherwood`** — run6 isolate: «Unknown registry key recipe_serializer: bonsaitrees2:sapling_*» — SG-внутренний datapack тянет Bonsai Trees-сериализатор. План: split/optional-ficated PR в нашем SG-fork (низкий приоритет, нужен только когда Bonsai Trees в pack отсутствовет).
- **SGPM wood-теги**: TagLoader-ERROR по wood-тегам (regions_unexplored/undergarden отсутствуют в изолированном run). Внутри SGPM есть механизм самоизоляции optional_tag, но для плана надо перепривязать list на `plank`-теги (или item-based ingredient с optional) — задача в плане SGPM v.x (см. NEXT_ACTIONS.md N9).
- **EO official @ .122**: грузится и работает, но БЕЗ ME-кондуитов (официальный 9.0.6-alpha). Это же нам даёт основание держать fork как источник в pack — см. QA_MATRIX.md и MOD_STATUS.md (EO = DONE 1 шт.).

## Rebalance-рекомендации (только предложения, без автоправок)

1. Генерация энергии: сопоставить рецепты EO-процессоров vs MI-генераторов vs Mek-генераторов; таблица баланса создаётся при сверке конкретных рецептов (данные лежат в build-деревьях); пока БЕЗ автоправок.
2. Материалы: закрыть дубли Mek-металлов в SGPM (уже сделано — не дублируются); проверить дубли камня/дерева MI/EO при первой сборке полного pack-датастжика (без автоколлапса).
3. Quest/прогрессия: не выдавать «автом-прогрессию» через тех-интеграции; связи «мод ↔ мод» отражать явно в quest-файлах.
