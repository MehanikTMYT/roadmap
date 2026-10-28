# Блокеры — 2026-10-28 (в порядке силы влияния)

## 1. Публикация локальных работ (высший приоритет)
- ~25 репо с ru_ru коммитами в ветках не запушены (evidence: sweep ahead 1–13, e.g. Silent-Gear ahead 3, MineColonies ahead 13, Structurize ahead 5, MI a8729d93a ahead 1, и ещё 20+ `ahead=1`); N11.
- Отсутствуют GitHub-форки для наших QA-портов (roadmap «fork not found on GitHub»: Advanced Loot Info, UEI, JEB, STV, Collapsible Groups, JEF, AE2Colonies, KubeJS Delight, Polymorph, Building Gadgets 2, AE Compendium, AE2WTLib, MineColonies Tweaks, Silent Gear, Beheading, sg-pack-materials; Ender IO — fork Team-EnderIO не создан, N10. Сноска: EMI Compendium — форк уже есть, `MehanikTMYT/EMI-Compendium`).
- Риск: потеря неподтверждённых коммитов при пересоздании деревьев/cleaning на NL (диск забит частично).

## 2. Кросс-агентная координация dirty gradle.properties (.122)
- У большинства паспортных репо `gradle.properties`/`build.gradle` содержат НЕ закоммиченные правки «NeoForge update до .122» — документировано как интегральная работа другого агента (не коммитить/не откатывать без его задачи) — риск перезаписи при механической чистке.

## 3. PL работа по Beheading SG-адаптеру не опубликована
- Файлы только в `/tmp/opencode/beheading-sg-adapter` на PL (не git): переписанный SilentGearHeadBonus (split-trait), 4 upgrade-JSON, build.gradle/gradle.properties правки.
- Уже был инцидент потери правок (rsync NL→local затёрло; восстановлено вручную).
- Наряду с изменённым артефактом на NL: `forks/pack-libs/compat/silent-gear-26.1.2-neoforge-4.2.3.jar` (mtime 15:44) модифицирован вне Git (backup-копии созданы) — jar в пакете может расходиться с тем, что видно в Git. Требуется решение: либо оформить изменения в beheading-репо отдельной веткой, либо включить их в non-shadowed сборку Silent Gear (fleet) и перегенерировать pack-libs jar строителем.

## 4. Волна клиентского QA (Windows PC)
- ~10 модов с серверными PASS ждут GUI/рендер/рецепты проверки (см. QA_MATRIX NOT_RUN).

## 5. Ender IO Mek-кондуиты (N7) — большой объём (~1.9k строк)
- Upstream 26.1-модуль Mek-кондуитов закомментирован и написан под старые API (IChemicalHandler legacy). Требуется против homebaked Mek 10.8.0 (`Capabilities.CHEMICAL = ResourceHandler<ChemicalResource>`). План-шаблон AE2-модуля готов.

## 6. Актуализация данных roadmap
- `data/availability.json` (10-26) отстаёт от `mods.yaml` (10-28): выполнить scripts/refresh.py (или run в окно без конфликтов с NL-агентом).
- STATUS.md divergence list («fork not found», EO/Silent Gear «REBASE?») нуждается в применении после публикаций.

## 7. Ресурсы серверов
- FI: 3,8 ГБ свободно на 96 %-заполненный диск — до сборок обязательно чистка.
- NL: 9,8 ГБ свободно после вчерашних сборок (было 11) — не запускать параллельные тяжёлые gradle; правило «одна тяжёлая сборка единовременно».

## 8. Лицензионные (из handoff, подтверждены)
- TFMG (MIT NON-AI + No-AI contributing) — ИИ-агентам код трогать нельзя.
- Copycats+ (ARR), Create Factory Logistics (ARR, локальный порт без распространения), Create Jetpack (код MIT/assets AR), Mekanism Covers + Evolved Mekanism (IgleeLibrary ARR) — BLOCKED.
- EMI upstream: ИИ-запрет только на PR в upstream.

## 9. Технические мелкие
- LDT opcScript: часть upstream-пиков не компилируется с Gradle 9.2.1 — использовать `-PopcScript` (patched gradle script); проверить на mc-upstream-picks-build2 vs build3.
- NG 7.1 `modSource` не позволяет второй мод в run (probe3 FAIL) — qaJar через `runs/server/mods/` (probe4/probe5 паттерн).
- Beheading jar-of-shadows: silent-gear fleet.1 jar не годится для runtime (silent-lib дублирование); для тестов использовать clean jar + отдельный silent-lib.
- SGPM: SG datapack reference `bonsaitrees2` serializer (`silentgear:sapling/netherwood` parse error при отсутствии Bonsai Trees) — добавить проверку/условие в SG (upstream-фикс) или зафиксировать как carve-out.
- lang_apply.py fallback выбора ru-файла: при нестандартных деревьях всегда `--target` явно.

## 10. Waiters
- GuideME 26.1.15-beta (maven artifact) — как только выйдет, фикс-update (F1).
- Silent Gear official 4.2.3 (26.1.2) — база для USE? было решено: наша ветка с переименованиями ключей; официальный jar держим как fallback для pack (не для кода).
