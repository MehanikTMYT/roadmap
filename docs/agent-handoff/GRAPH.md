# Граф зависимостей и порядок работ

# Команды Graphify (актуальное на NL):
# cd /root/home/forks/<mod> && graphify query "<question>"                     # внутри одного мода
# graphify query "<q>" --graph /root/home/forks/.graphify-workspace/graphs/with-deps/<project>/graphify-out/graph.json
# python3 /root/home/forks/.graphify-workspace/scripts/deps-query.py dependents <target>
# graphify explain "plan::<id>" --graph /root/home/forks/.graphify-workspace/graphs/plan/graphify-out/graph.json

## Сводный граф задач (развернуто в TASKS.md)

```
SilentGear fix Wed 5cd2bdd4
      │
      ├─► SGQA runServer probe ────► Beheading runtime enchatment/loot increment
      │                                   │
      │                                   └─► SilentGear adapter (trait) — требует SGQA подтверждения контракта upgrade
      │
- Beheading ↔ Silent Gear: инкремент мода читает trait через Silent Gear API
  (`net.silentchaos512.gear.util.TraitHelper.getTraitLevel`) — тот же кластер кода, чей smithing
  fix сделан (`5cd2bdd4`). SGQA runServer подтверждает контракт upgrade — после этого
  Beheading upgrade-ветка (4 уровня) полностью включена и проверяемая на сервере.

Palette Swap :replacements build ──► required MineColonies-local jar present ✅
      │
      └─► нужна отдельная проверка standalone (уже учтено в TASKS)

EMI Compendium 0.2.0 ──► клиентский QA EMI (на Windows ПК)
        │
        └─► GuideME/ modpack-guide resource pack (этап 3 начат) ──► Ponder/EMI/quests adapters
MineColonies ColonyNetworkData commit 93f90d58ad (неуловленный clientest) ──► клиентская регрессия
```

Ключевая зависимость Beheading ↔ Silent Gear: инкремент мода читает trait через SilentGear API
(`net.silentchaos512.gear.util.TraitHelper.getTraitLevel`) — тот же код, чей smithing fix сделан Wed.
Если SGQA runServer подтвердит контракт upgrade (УГОД upgrade через applyUpgrade в прямой результат),
Beheading upgrade-частица (4 уровня) — следующий инкремент.
