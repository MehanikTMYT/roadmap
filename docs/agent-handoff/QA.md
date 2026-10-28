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
| 2026-10-28 | Silent Gear runServer probe (SGQA, probe3) | запущен; результат не заявлен | /root/home/agent-work/ports-audit-20261027/silentgear-runserver-probe3.log |
| 2026-10-28 | Silent Gear runServer probe (probe2) | FAIL (конфигурация: sourceSet qa объявлен после runs DSL) | silentgear-runserver-probe2.log; исправлено переносом sourceSet до runs |

## Не выполненные проверки (все остаются открытыми)

- Клиентский QA: EMI Compendium / Universal Resources / Volcanic Mason / greenhousegardener / warehouseWorkshop (Windows ПК).
- SGQA runServer результат — не объявлен до чтения лога probe3.
- Beheading: runServer smoke мода, Silent Gear upgrade-адаптер (уровни 1-4 в коде есть,
  math покрыта тестами; runtime-подтверждение трейта отсутствует).
- Beheading: поведение при нескольких убийствах подряд; проверять в runServer через /kill.
- Mekanism Extras: сборка после незакоммиченных изменений (другой агент) — не перепроверена.
- Palette Swap standalone (без MineColonies).
- YAI: Kotlin→Java, серверные проверки после 9aaa462.
- GuideME: клиентская проверка resource-pack, Ponder bridge, EMI bridge.
