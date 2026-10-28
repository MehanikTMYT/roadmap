# Блокеры

## Лицензионные
- TFMG — MIT NON-AI + No-AI CONTRIBUTING: ИИ-агенты не трогают код.
- Copycats+ — ARR. Create Factory Logistics — ARR (локальный порт есть, распространение — только с разрешением).
- Create Jetpack — код MIT, но ассеты AR: свои ассеты только вручную.
- Mekanism Covers, Evolved Mekanism (IgleeLibrary ARR) — BLOCKED.
- EMI upstream — ИИ-запрет только на PR в upstream, наши ИИ-правки не публиковать там.

## Технические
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

## Следить
- Missing GuideME 26.1.15-beta на сервере — как только выйдет maven, привязка изменится.
