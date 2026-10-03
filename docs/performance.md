# Производительность

Поштучные статусы — разделы «31–33» и «33a» в [`STATUS.md`](../STATUS.md); профиль модуля указан в заметках
(`stable` / `experimental` / `experimental-gpu`).

## Профили

```
stable
├── Sodium · Lithium · FerriteCore · ModernFix · ImmediatelyFast · Entity Culling · More Culling
├── ServerCore · FastSuite · FastWorkbench · FastFurnace · Clumps
└── quick pack · Packet Fixer · Neruina

experimental  (= stable +)
├── C2ME · ScalableLux · Alternate Current
├── Carbonfast · Ksyxis
└── C2ME OpenCL   [отдельный GPU-профиль]
```

C2ME — QA: NeoForge 26.1.2 артефакт есть, блокер — совместимость с Regions Unexplored, BWG, YUNG, Lithostitched,
MineColonies, Structurize, Create, Chunky, ScalableLux.

## Modpack Performance Suite (собственные модули)

```
Modpack Performance Suite
├── Performance Bootstrap
│   ├── mod discovery cache · JAR metadata index · resource index
│   ├── startup profiler · cache fingerprints
│   ├── deferred initialization
│   └── optional Java CDS integration
│
└── Performance Core
    ├── common configuration · compatibility
    ├── persistent caches · recipe/progression indexing
    ├── event-driven systems · dirty-graph recomputation
    ├── packet coalescing
    ├── performance profiles
    ├── benchmark/regression framework
    └── targeted pack-specific patches
```

Не заменяет Sodium/Lithium — закрывает то, что специфично для этой сборки.

## Regression-метрики

| Метрика | |
|---|---|
| cold / warm startup time | |
| main-menu-ready time | |
| world-entry time | |
| `/reload` time | |
| RAM в меню / после входа в мир | |
| server MSPT | |
| client FPS / 1% low | |
| chunk generation throughput | |
| recipe reload / indexing time | |
| Progression Analyzer cache hit/miss | |

Шейдеры (Iris) и Distant Horizons — отдельное решение, см. обсуждение 2026-10-03 (вопросы по профилю по умолчанию,
серверной генерации LOD и диску ещё открыты).
