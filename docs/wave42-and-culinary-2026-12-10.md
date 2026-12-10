# Статус интеграций: Culinary Compendium, ColonyLink и AEMCBridge

Проверено 2026-12-10 на DE. Проекты ColonyLink и AEMCBridge различны; результаты одного не являются проверкой другого.

## Culinary Compendium

- Локальный `culinary-compendium` main: `d323773`, на четыре коммита впереди локального origin/main; не считать эти коммиты опубликованными. `1c16c5e` содержит MI food automation, `d323773` — работу по Farmer's Cutting: Regions Unexplored. Для окончательной приёмки необходима отдельная проверка.
- Ocean's Delight: worktree `worktrees/culinary-compendium-od-20261208`, ветка `feature/oceansdelight-merge`, коммит `e327856`; не в основном main. `QA_REPORT.md` сообщает о 29 неразрешённых ссылках в существующих MI assembler-рецептах и противоречивых сведениях о лицензии (`REQUIRES_PERMISSION` в аудите против MIT в прежнем roadmap). Не считать права на распространение установленными без разрешения вопроса.
- MekanismDelight: отдельный worktree `worktrees/culinary-compendium-md-20261208`, ветка `feature/mekanismdelight-integration`, коммит `937ed4c`; не в основном main. Наличие коммита не доказывает приёмку.

## ColonyLink

Основное дерево `colonial-addons/ColonyLink` на `port/26.1.2`, HEAD `07bbb58`. Отдельный worktree `worktrees/colonylink-180-20261126`, ветка `audit/colonylink-180-20261126`, HEAD `6910f29`, чистый на момент проверки. Запись сессии PL по 1.8.0 закончилась ошибкой лимита; текущие результаты сборки и функциональной приёмки 1.8.0 не проверены.

## AEMCBridge: Stage 3.1.3 Wave 4.2

- Отдельный worktree с исправлением discovery hut-owned запросов; собранный JAR SHA-256 `8e928e100451b3cf4f685728d5e0c0fd4c72558e4e891a3b7e1bfad74fdfb2ae`. Unit tests: 288/288, по отчёту тестов.
- Матрица доставки до хижины: 8/8 на NeoForge `.126`/`.130` в INACTIVE и дополнительно 4/4 на `.126` в ACTIVE. Это не полная матрица ACTIVE на обеих версиях.
- P1 на `.126` и `.130`: две постройки уровня 1, 90 целевых блоков, ledger 128 = 19 сеть + 19 рейка + 90 блоков. Проверка Hammer не доказывает, что блок поставлен именно молотком, а не NPC.
- Осталось: корректный Hammer oracle, конкуренция за последние материалы, отмена/пересоздание, restart, реальный AE2 autocrafting; проверить дедуп разных объектов с одним token. Постройки без работников вне охвата текущего сканирования. RC-3 не подготовлен и не принят.
- Evidence на DE: `/root/home/forks/.agent-sandbox/wave42-e2e-20261209/WAVE42-E2E-RESULTS.md` и `../wave42-fix-20261209/WAVE42-P0-FIX-VERIFICATION.md`; зеркало NL: `/root/home/forks/.agent-sandbox/wave42-sync-de-20261210/`.
