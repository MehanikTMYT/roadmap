# Minecraft 26.1.2 — roadmap сборки

Живой roadmap модпака на **Minecraft 26.1.2 / NeoForge 26.1.2.x / Java 25**.

> `Character & Wardrobe` сюда не входит — это отдельный проект.

## Активные задачи

[Порты, upstream и общий порядок работ](docs/active-work-2026-10-27.md) · [Modpack Guide Integration](docs/modpack-guide-integration.md) · [Beheading](docs/beheading.md). Статусы этапов и критерии проверки обновлены 2026-10-27.

## Где что лежит

| Файл | Что это | Кто меняет |
|---|---|---|
| [`STATUS.md`](STATUS.md) | **текущее состояние** каждого мода: план, статус, есть ли сборка neoforge 26.1.2, upstream-ветки 26.x, наш форк и расхождения | генерируется `scripts/refresh.py` |
| [`data/mods.yaml`](data/mods.yaml) | **план** — по одной записи на мод: раздел, решение (`plan`), текущий `status`, источники, форк, заметки | вручную, через PR или commit |
| `data/availability.json` | **факты**, собранные автоматически: Modrinth, CurseForge, GitHub | `scripts/refresh.py` |
| [`docs/architecture.md`](docs/architecture.md) | собственные системы: Compendium-моды, Hybrid Kinetics, Progression Core/Analyzer, Unification, Colonial-* | вручную |
| [`docs/progression.md`](docs/progression.md) | целевая progression и иерархия tiers | вручную |
| [`docs/localization.md`](docs/localization.md) | русская локализация: инструменты и покрытие по форкам | `scripts/lang_audit.py` |
| [`docs/ai-policy.md`](docs/ai-policy.md) | политики upstream по ИИ: где ИИ-работа запрещена (TFMG), где нельзя отправлять ИИ-код в PR | вручную, при добавлении модов |
| [`docs/performance.md`](docs/performance.md) | профили stable/experimental, собственный Performance Suite, regression-метрики | вручную |
| [`docs/industrial-logistics-plan.md`](docs/industrial-logistics-plan.md) · [`docs/compact-industry-design.md`](docs/compact-industry-design.md) · [`docs/drones-and-robotics.md`](docs/drones-and-robotics.md) | промышленно-логистическое направление: ThermaDucts/энергия/Cryo, собственный мод Compact Industry, дроны и роботы | вручную |
| [`docs/thermaducts-qa.md`](docs/thermaducts-qa.md) | QA ThermaDucts 1.0.2 на 26.1.2.122: механика сетей (буфер/Pass-through Cryo), тиры FE, производительность, известные дефекты и открытые сценарии | вручную, за сессией QA |
| [`docs/cofh-assets-license-audit.md`](docs/cofh-assets-license-audit.md) · [`docs/industrial-balance-matrix.md`](docs/industrial-balance-matrix.md) | лицензии CoFH-ассетов и баланс/тесты промышленного направления | вручную |
| [`docs/port-complexity-2026-11-04.md`](docs/port-complexity-2026-11-04.md) | рейтинг сложности портов на 26.1.2 (EASY/MEDIUM/HARD по размеру `.java` и миксинам), моды списка портов с уже готовой официальной сборкой, кандидаты QA→USE | вручную, из Modrinth/CurseForge API 2026-11-04 |
| [`docs/history/`](docs/history) | зафиксированные снимки master-list | только добавлять |
| [**Граф плана**](https://graph.mehhost.ru/overview/plan/graph.html) | шаги работ, статусы и зависимости (Graphify, узлы `plan::*`); исходник — `graphs/plan/plan.dot` в Graphify workspace | вручную + `scripts/plan-graph.py` |
| [**Доска (GitHub Projects)**](https://github.com/users/MehanikTMYT/projects/1) | kanban по статусам, фильтр «Нужна работа», таблица — по карточке на мод | `scripts/sync_project.py` из `data/mods.yaml` |
| Issues | рабочие задачи: порт, rebase, лицензия, QA (карточку на доске можно превратить в issue) | вручную |

## Как это «живёт»

1. Решения меняются в `data/mods.yaml`: поле `plan` — решение пользователя, `status` — где мы сейчас.
2. `scripts/refresh.py` раз в неделю (GitHub Actions, см. `.github/workflows/refresh.yml`) и по кнопке
   **Run workflow** проверяет каждый мод:
   - **Modrinth** — есть ли версия `neoforge` для 26.1.2;
   - **CurseForge** — то же самое (нужен секрет `CF_API_KEY`); FTB и часть модов есть только там;
   - **GitHub** — ветки 26.x у upstream, лицензия, архивность и существует ли наш форк.
3. `STATUS.md` пересобирается. Раздел **⚠ Расхождения** показывает, где план устарел. Например:
   - мод в PORT, а у автора уже вышла сборка 26.1.2 → достаточно USE;
   - у upstream появилась ветка 26.x → PORT превращается в REBASE;
   - мод в USE, а сборка пропала.

4. `scripts/sync_project.py` переносит план и факты на [доску](https://github.com/users/MehanikTMYT/projects/1):
   колонки — статусы, у карточек есть поля «Раздел», «План», «Сборка 26.1.2», «Upstream», «Наш форк» и «Расхождения».
   Карточки ищутся по полю `ID`, поэтому повторный запуск обновляет их, а не дублирует. **Правда — в
   `mods.yaml`**: статус, перетащенный на доске вручную, при следующей синхронизации вернётся к значению из
   yaml. В Actions синхронизация работает, только если задан секрет `PROJECT_TOKEN` (classic PAT со scope `project`):
   встроенный `GITHUB_TOKEN` не может писать в Projects пользователя.

Локальный запуск:

```bash
pip install pyyaml
GH_TOKEN=$(gh auth token) CF_API_KEY=... python3 scripts/refresh.py          # всё
python3 scripts/refresh.py --only create-big-cannons tfmg                     # отдельные моды
python3 scripts/refresh.py --offline                                          # только перерисовать STATUS.md
python3 scripts/sync_project.py                                               # обновить доску (токен с scope project)
python3 scripts/sync_project.py --only regions-unexplored-expansion             # только выбранные карточки
```

## Статусы

| Статус | Значение |
|---|---|
| 🟢 USE_READY | есть официальная сборка neoforge 26.1.2, нужен только QA |
| ✅ DONE | наш порт готов и проверен в рантайме |
| 🟢 USE_OURS | используем нашу сборку (форк) |
| 🧪 QA | сборка есть или порт завершён, идёт проверка |
| 🔁 REBASE | код под 26.1 уже существует (upstream-ветка или наш порт) — синхронизируем и доводим |
| 🛠️ PORT | нужен перенос на 26.1.2 / NeoForge |
| 🧩 MERGE | функциональность поглощается нашим Compendium/Core |
| 📚 REF | донор идей, механики или архитектуры |
| ⏳ WAIT | ждём ветку или релиз либо решение по зависимости |
| 🔒 BLOCKED_LICENSE | упирается в лицензию: ARR, нестандартная или отсутствует |
| 🧱 BLOCKED_DEPS | упирается в зависимости: Create-экосистема, ждёт 26.1.2-сборки Create |
| ❓ BLOCKED_SOURCE | нет исходников или не найден источник |
| ➖ OPTIONAL | необязательная ветка |
| ⛔ SKIP | сознательно не используем |

`plan` хранит исходное решение из master-list (USE / PORT / REBASE / MERGE / REF / WAIT / OPTIONAL / SKIP).
Если `status` с ним расходится, значит, его изменили факты.

## Связанные репозитории

- Наши форки портов — в аккаунте [MehanikTMYT](https://github.com/MehanikTMYT); ссылки на каждый — в колонке «Наш форк»
  в `STATUS.md`.
- Порт Create: [MehanikTMYT/Create-26.1.2](https://github.com/MehanikTMYT/Create-26.1.2).
- EMI 26.1.2: [MehanikTMYT/emi](https://github.com/MehanikTMYT/emi), EMI Compendium:
  [MehanikTMYT/EMI-Compendium](https://github.com/MehanikTMYT/EMI-Compendium),
  AE Compendium: [MehanikTMYT/AE-Compendium](https://github.com/MehanikTMYT/AE-Compendium).
