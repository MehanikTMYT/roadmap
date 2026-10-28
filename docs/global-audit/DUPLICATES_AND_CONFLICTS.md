# Дубликаты и конфликты между агентами — 2026-10-28

## D1. Beheading SilentGearHeadBonus: две версии (PL vs NL)
- Репозиторий: `forks/beheading` (NL, main, чисто у c218ce7).
- PL версия: `/tmp/opencode/beheading-sg-adapter/src/.../ru/mehtm/beheading/sg/SilentGearHeadBonus.java` (split-trait: читает уровень из установленных parts и SilentGearBonus; поддерживает parts `beheading_upgrade_{1..4}.json`), плюс правки build.gradle/gradle.properties.
- NL версия (опубликованная): trait-level путь (`TraitHelper.getTraitLevel` в старой версии файла — уровень = трейту).
- Причина: PL-агент не имел доступа к коммиту своей версии (не оформил ветку/коммит) и работал в /tmp; NL-агент не видел PL-правок.
- Рекомендация: PL оформляет патч в отдельной ветке (`feature/sg-upgrade-adapter`) в `forks/beheading`, либо передаёт diff на NL; merge вручную с runServer-проверкой 4 уровней. Риск: низкий (уникальные файлы), но требует осознанного выбора логики (parts vs trait).
- **Статус (обновление 22:05): RESOLVED-PUBLISH.** PL-набор перенесён в git: ветка `feature/sg-upgrade-adapter`, коммиты `0219788` (25 файлов, +315/−17) и `a32d948` (qa-sourceSet build.gradle); `compileJava` PASS (EXIT=0, deprecation-note only); ветка запушена в origin `MehanikTMYT/beheading`. Слияние в main НЕ выполняется — ожидает серверной прогон-проверки (P3). Оригинал PL: `nl:/root/home/agent-work/sg-adapter-20261028.tar.gz` (sha256 `95f35067…`); файлы PL не удалены.

## D2. Silent Gear jar «состояние вне Git» (PL-операция)
- Факт: `forks/pack-libs/compat/silent-gear-26.1.2-neoforge-4.2.3.jar` изменён (mtime 10-28 15:44), рядом созданы 2 backup-jar (-clean-oct16 и -fleet.1-shadow-20261028). Это каталог библиотек вне Git.
- Причина: PL возился с блокером «non-shadowed Fleet jar» (fleet.1 jar содержит Silent Lib классы, но mods.toml требует silentlib — битый для runtime).
- Рекомендация: пересобрать чистый не-shadowed артефакт задачей fleet-сборщика (Silent-Gear build с shadow off) и регенерировать jar по сохранённым исходникам; затем вернуть pack-jar из надёжного источника (build/libs) — оформить интеграцию коммитом/скриптом, а не ручной правкой jar.

## D3. rsync-inцидент PL (потеря правок и восстановление)
- PL делал rsync NL→local над собственной копией: «The refresh from NL replayed over my local edits — rsync overwrote the modified files (new files survived)». Правки восстанавливались повторной аппликацией.
- Правило будущее: работа в git-ветке на NL (или git-репо на PL с удалённым), НЕ rsync-refresh поверх локальных изменений.

## D4. Тройная структура EMI-деревьев (историческая, уже учтённая)
- forks/EMI (work/26.1.2-native-emi), forks/SEMI (fleet/26.1), forks/emi (port26.1, старый), EMI-Compendium отдельным аддоном. Политика: активная EMI = SEMI-база (1.1.24-4524a4bf), старый tree заморожен; roadmap задокументировала. Клиентский QA уже пройден (8956 рецептов, плагины).
- Статус: RESOLVED (документировано; деревья не трогать).

## D5. Mek-аддон-батч (Windows ↔ NL ↔ FI копии)
- Оригиналы на Windows (PORT_QUEUE из windows-handoff), переданы в NL `agent-work/windows-handoff/verified/Mekanism-Port-Batch` и копия на FI `agent-work/mekanism-win-fi/Mekanism-Port-Batch`.
- Статус: связано с незавершённой очередью (ничего собрано не было) — НЕ конфликт, только дубликат бюрократии; в NEXT_ACTIONS определён единственный владелец (FI/WIN — опционально).

## D6. MineColonies/Structurize upstream-пикапы (2026-10-28 NL)
- Не конфликт «агент-агент», но расхождение с опубликованным handoff: все находки временно локальны до push (ahead 13/5). См. BLOCKERS §1.

## D7. FI-EMI Compendium e1fcc2b ↔ NL 4627b1f
- Перенос сделан (am), SHA 0.2.0 совпадает; FI-копия остаётся устаревшей (label: REF). Статус: RESOLVED (10-27 audit).

## D8. Дублированные worktrees (следы прежних Codex-агентов)
- worktrees/*: fruits-delight ×2, cultural-delights ×2, l2harvester ×2, minecolonies-compat… — инвентаризированы; НЕ удалять (незакомм. WIP в ряде: fruits 23 dirty файлов, cultural 60). Объединение — отдельная задача, с соблюдением Codex follow-up-протокола.

## D9. gradle.properties (.122) — общая политика
- Не конфликт как файлы, но риск если один агент решит «откатить грязь». Кл. правило BLOCKERS §2. Статус: POLICY (соблюдать).

## D10. Наименьший конфликт: roadmap «REBASE?» кандидатные записи
- Ender IO / Silent Gear отмечены «REBASE?» из-за чего требуют решения USE/REBASE — по факту аудита: EO содержимое upstream-отличий + официальный jar без ME-кондуитов ⇒ REBASE с нашим портом; SG official 4.2.3 ru-перевод не на наши ключи ⇒ наша ветка остаётся (переведена с нуля) — оформить в mods.yaml при refresh.
