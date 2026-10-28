# Кандидаты-аддоны (Mekanism и прочие) — 2026-10-28

Все — **кандидаты**, не утверждённые порты. Основа: `agent-work/windows-handoff/verified/Mekanism-Port-Batch/PORT_QUEUE.md` (аудит 2026-10-26) и NL upstream-watch сессии 10-26 («Upstream: ветки, лицензии, релизы 7 модов», «Modrinth/CurseForge: community-порты 26.1.2», «Upstream lostmyself8 + EvolvedMekanism»).

## Очередь Mek-аддонов (Windows batch, аудит завершён, сборки НЕ начаты)

| # | Мод | Источник | Статус | Действие / примечание |
|---|---|---|---|---|
| 1 | Mekanism Turrets | x3rdev/MekanismTurrets (1.21, v2.2.3) | REBASE | порт на 26.1.2; GeckoLib 4→5.5.2; NF 21.1→26.1. Метки Modrinth «26.1» неверны |
| 2 | Mekanism Factory Information | veedeee/Mekanism-Factory-Information (main) | PORT | AE2 наш + Jade 26.1.12 |
| 3 | Mekanism: MoreModules | shuangfas/MoreMekasuitUnits | PORT | TaCZ/Thirst отдельно проверять (отсутствие не валид) |
| 4 | Mekanism: Neutron Activator | michanIDE/Mekanism-Neutron-Activator | PORT | |
| 5 | Mekanism: Extra Modules | Lumysia/mekanism-extra-modules | PORT | DE → optional/BLOCKED |
| — | Evolved Mekanism Extras | evolvedmekanism | BLOCKED_DEPENDENCY | IgleeLibrary ARR + зависит от mekanism_extras (PL—akan) |
| — | Mek Energistics | — | BLOCKED_DEPENDENCY | блокер снят частично: Applied Mekanistics port1 готов на NL (jar + QA_REPORT) |

- Источники и SHA — в `Mekanism-Port-Batch/upstream` и `Mekanism-Port-Batch/dependencies` (копии на NL и FI); аналитика — в `AUDIT.md`/`DEPENDENCY_MATRIX.md`.
- Правила батча (из PORT_QUEUE.md): один мод за раз, ветка `port/26.1-win`, артефакты `exports/`, отчёты per-mod (PORT_NOTES/LICENSE_AUDIT/SOURCE_PROVENANCE/QA_REPORT/NEXT_STEPS).

## Прочие кандидаты (upstream watch, 10-26 сессии NL)

| Мод | Найдено | Примечание |
|---|---|---|
| Community-порты 26.1.2 (7 модов) | Modrinth/CurseForge | категоризация: USE_READY/REBASE/свои порты; список в roadmap mod-upstream-watch |
| lostmyself8 аддоны | upstream | лицензии проверяются по каждому шагу |
| Smithing Template Viewer | upstream ветка 26.1.2 появилась | roadmap уже предложил PORT→REBASE |
| Collapsible Groups | upstream ветка 26.1.2 | PORT→REBASE? |
| Just Enough Filters | upstream ветки 26.1.2/26.2 | PORT→REBASE? |
| Endergy / Evolution (EO addons) | НЕ начаты | запрещено до устойчивой EO-базы (инструкция NL-сессии) |

## Классификация кандидатов (контекст roadmap)

- **готовые релизы под 26.1.2**: см. USE_READY-список в roadmap (включая community-ports аудит).
- **нуждающиеся в порте**: Mek §1–5 (выше); Smithing Template Viewer/Collapsible Groups/Just Enough Filters (REBASE вместо PORT).
- **доноры отдельных механик**: EMIProfessions (профессии-модуль уже в EMI Compendium), JEB (в очереди roadmap MERGE).
- **требующие ребаланса**: Factory Information (инфо-utils, баланс не меняет), Turrets (GeckoLib).
- **заблокированные лицензией**: Evolved Mekanism (ARR), Mek Cover'ы (ARR), TFMG (No-AI), Create Jetpack assets, Copycats+ ARR.
- **зависящие от отсутствующих**: Mek Energistics (ждать AppMek — уже есть на NL), Evolved Mek Extras (ждать mekanism_extras).
- **необязательные/не желательные**: DE-интеграции Extra Modules (optional); SG-datapack-фикс сериализатора `bonsaitrees2:sapling_*` нужен только при отсутствии Bonsai Trees.
