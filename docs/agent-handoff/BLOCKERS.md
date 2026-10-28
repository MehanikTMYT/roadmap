# Блокеры

## Лицензионные
- TFMG — MIT NON-AI + No-AI CONTRIBUTING: ИИ-агенты не трогают код.
- Copycats+ — ARR. Create Factory Logistics — ARR (локальный порт есть, распространение — только с разрешением).
- Create Jetpack — код MIT, но ассеты AR: свои ассеты только вручную.
- Mekanism Covers, Evolved Mekanism (IgleeLibrary ARR) — BLOCKED.
- EMI upstream — ИИ-запрет только на PR в upstream, наши ИИ-правки не публиковать там.

## Технические
- **LDT-деревья и удалённый opcScript (2026-10-28)**: у деревьев с `opcScript` в build.gradle
  (MineColonies, Structurize, колониальные аддоны) удалённый
  `raw.githubusercontent.com/ldtteam/OperaPublicaCreator/ng7/gradle/mod.gradle` больше НЕ
  компилируется Gradle 9.2.1 (groovy macro cache crash). Всегда подставлять локальный
  `-PopcScript=/root/home/forks/OperaPublicaCreator/gradle/mod.gradle` (qa_server.sh и
  patched gradle-bg.sh делают это автоматически; самописные запуски — не забыть флаг).
- Silent Gear runServer probe может занять до 20 минут на NL. Не запускать параллельно другие
  gradle heavy-задач в этом дереве.
- Silent Gear qaJar probe требует runtime Silent Lib (локальный jar есть, его классы подгружаются
  через exec classpath автоматически при runServer).
- Silent Gear build.gradle: sourceSet `qa` объявлен ДО runs-блока потому, что runs DSL
  (`modSource project.sourceSets.qa`) резолвится на этапе конфигурации. Перенос в обратную
  сторону ломает конфигурацию (probe2 FAIL).
- NG userdev 7.1 `modSource` НЕ годится для второго мода в том же run: main+qa получают один
  mod identifier → один композит → дублирующийся `META-INF/neoforge.mods.toml` вытесняет
  основной toml, и silentgear не загружается (probe3 FAIL). Второй мод подключать копированием
  jar в `runs/server/mods/` (FML ModsFolderLocator) — так сделан probe4.
- NeoForge .122 обновление не закоммичено в большинстве паспортных репо (dirty workspace — интегральная часть другого агента). Не переустанавливать.
- Mekanism-Extras: возможно, часть изменений build.gradle/dependencies.gradle исчезла после refactor,
  см. их audit. Мног статьи. Для фоновых сборок Extra мержить не требуется.
- Fire на NeoForge 26.1.2 API меняет названия (например, LootContextParams.ATTACKING_ENTITY)
  относительно 1.20.x: проверять по mc-sources-26.1.2, а не по примерам 1.21.1.
- Ender IO официальный v9.0.6-alpha (26.1.2): НЕ содержит AE2 ME-кондуиты (классы+JSON addon-модуля
  отсутствуют в jar) — в пачке использовать наш port/26.1-nl, офиц. jar только как fallback.
- Silent Gear офиц. 4.2.3 (26.1.2): его ru_ru (675 ключей) НЕ пересекается с нашими en-ключами
  (наша ветка переименовывала ключи) — импорт переводов из релиза бесполезен, разбирать маппинг
  ключей вручную или переводить с нуля. РЕШЕНО 2026-10-28: переведено с нуля (100%).
- lang_apply.py выбирает существующий ru-файл по первому найденному dir без 'generated':
  у деревьев с .fleet-orig/-копиями (mctradepost) он писал в бэкап-каталог — при нестандартной
  структуре всегда указывать --target явно.

## Следить
- Missing GuideME 26.1.15-beta на сервере — как только выйдет maven, привязка изменится.
