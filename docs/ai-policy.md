# Политики upstream по ИИ (проверено 2026-10-08)

Порты в этой сборке делаются с помощью ИИ-агента (Claude Code). Поэтому для каждого upstream важно, что разрешает
его **лицензия** (распространяется на наши форки) и что требует **CONTRIBUTING** (обычно касается только pull request
в upstream). Проверка: текст LICENSE, `CONTRIBUTING.md`, `.github/CONTRIBUTING.md` и README у всех GitHub-источников
из `data/mods.yaml` (поиск AI/LLM/machine learning/generative). Перепроверять при добавлении новых модов.

## Добавленные 2026-10-29 — ИИ-политика upstream ещё не проверена

Для позиций этой даты (Oritech и аддоны, ThermaDucts/DynamiDucts, Another/Modern Dynamics, Pipez,
Just Dire Things / JDT Time Accelerators / Just Dyna Things, Create Mobile Packages / Expanded
Logistics / Beyond the Belt, Modular Drones, Applied Automata, OpenComputers: Modernized, AC-Drones,
GeckoLib, Athena): лицензии в `data/mods.yaml` заполнены по данным Modrinth/CF/GitHub, но
**CONTRIBUTING/ИИ-условия не проверены** — перед любым форком/PR в эти проекты выполнить стандартную
проверку (LICENSE, CONTRIBUTING, README).

## Запрет ИИ-работы с кодом — агенты не трогают

| Мод | Где запрет | Что это значит для нас |
|---|---|---|
| **TFMG** (DrMango14/Create-The_Factory_Must_Grow) | LICENSE «MIT NON-AI»: запрет обучения ИИ на коде; **п. 3 — любые форки обязаны соблюдать CONTRIBUTING**, а там «No AI/LLM Policy»: никаких вкладов с помощью генеративного ИИ в любой форме; LLM-агентам предписано отказаться от взаимодействия с репозиторием | порт только вручную человеком или официальная сборка 26.1.2; ИИ-агент не читает и не меняет код TFMG. Зависимые позиции (TFMG ↔ Mekanism, TFMG-нефтехимия) — так же |

## Ограничения только для PR в upstream

Лицензии (MIT, GPL-3.0, LGPL…) работу в наших форках не ограничивают, но ИИ-код **нельзя предлагать в upstream**:

| Мод | Правило CONTRIBUTING |
|---|---|
| EMI | автор просит не присылать LLM-код |
| MineColonies | ИИ допустим только как помощник: автор-человек должен понимать и уметь написать тот же код; описание PR — своими словами; почти целиком ИИ-патчи отклоняются |
| CC: Tweaked | вклады генеративного ИИ не принимаются |
| Sodium | PR с любым количеством ИИ-кода не принимаются |
| Entity Culling | PR не должны подпадать под правило Modrinth о раскрытии ИИ-контента |

## Публикация

- **Modrinth** требует раскрывать ИИ-сгенерированный контент ([правила](https://modrinth.com/legal/rules#disclosure-of-ai-generated-content)).
  Если наши порты будут публиковаться там (а не только раздаваться ModUpdater'ом с сервера), в описании нужно указать
  участие ИИ.
- Upstream-PR из наших форков — только после ручной переработки человеком и в рамках правил конкретного проекта.
