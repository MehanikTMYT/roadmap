# Глобальный аудит сборки Minecraft 26.1.2 — 2026-10-28

Инвентаризация и сверка работы агентов на узлах **PC (MEHTMYT)**, **NL (NL14305)**, **PL (vdspl)**, **FI (vdsfi)**.

- Источник истины roadmap: ssh nl `/root/home/roadmap` (GitHub `MehanikTMYT/roadmap`), HEAD `d2a178d` (2026-10-28 19:43), опубликован (origin/main = HEAD, дерево чистое).
- База этого аудита: фактическое чтение Git, логов, конфигураций и opencode-сессий на всех четырёх узлах (2026-10-28, 18:30–20:40 UTC+3). Отчёты агентов (`docs/agent-handoff/*`) сопоставлены с фактически проверенными данными; расхождения помечены в `EXECUTIVE_SUMMARY.md` и `DUPLICATES_AND_CONFLICTS.md`.

## Файлы аудита (BP: docs/global-audit/, ветка `audit/global-audit-2026-10-28`)

| Файл | Содержимое |
|---|---|
| EXECUTIVE_SUMMARY.md | Сводка состояния, показатели, риски, приоритеты |
| SERVER_INVENTORY.md | Инвентаризация серверов |
| REPOSITORIES.md | Каталог репозиториев и worktree |
| AGENT_ACTIVITY.md | Деятельность агентов PC/NL/PL/FI с доказательствами |
| MOD_STATUS.md | Состояние модов |
| QA_MATRIX.md | Матрица подтверждённых/неподтверждённых проверок |
| DEPENDENCY_GRAPH.md | Результаты Graphify и зависимости |
| BLOCKERS.md | Блокеры по силе влияния |
| DUPLICATES_AND_CONFLICTS.md | Дубликаты, затёртые правки, unresolved-расхождения |
| TECHNOLOGY_INTEGRATION.md | Межмодовые интеграции и технологические пересечения |
| ADDON_CANDIDATES.md | Кандидаты-аддоны Mekanism (Windows batch) и другие |
| NEXT_ACTIONS.md | Новые задачи NL / PL / FI / PC |
| EVIDENCE_INDEX.md | Указатель доказательств (SHA, логи, пути) |

## Правила сверки, применённые в аудите

- Каждое PASS имеет команду/лог/SHA и дату; в противном случае — NOT_RUN / UNVERIFIED.
- Статусы Roadmap не принимаются «на слово»: проверено наличие веток/коммитов/логов в репозиториях.
- Незакоммиченные и неопубликованные работы помечены отдельно (не «готово»).
- Сборка (`BUILD SUCCESSFUL`) не считается доказательством игровой совместимости.
