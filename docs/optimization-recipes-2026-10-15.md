# Recipe performance: FastSuite / FastWorkbench / FastFurnace (26.1.2) — audit, benchmark, packaging (2026-10-15)

## Audit
| Mod | Version (official) | License | Depends | Mixin targets | Cache |
|---|---|---|---|---|---|
| FastSuite | 26.1.2-7.0.0 | MIT | Placebo (config) | `RecipeMap.getRecipesFor` (+ JS coremod) | per-`RecipeMap` pivot index; whitelist crafting/smelting/blasting/smoking; only vanilla recipe classes + vanilla/NeoForge ingredients indexed, everything else "always checked"; order = vanilla priority. Rebuilt with every RecipeMap (reload, KubeJS) |
| FastWorkbench | 26.1.2-10.0.0 | MIT | Placebo | `CraftingMenu`, `InventoryMenu`, `AbstractCraftingMenu`, Quark backpack, client `CraftingScreen` | result-slot recipe reuse; grid recompute on a 5-tick window; shift-craft loop until the recipe stops matching |
| FastFurnace | 26.1.2-10.0.0 | MIT | Placebo (declared, not used) | `AbstractFurnaceBlockEntity` | per-furnace last recipe + last failed input — **never invalidated** (bug, fixed in fleet build) |
| Placebo | 26.1.2-10.0.2 | MIT | — | anvil, datagen, ItemStack, client container screen/chat | library |

Overlaps in the pack: `AbstractFurnaceBlockEntity` and `CraftingMenu` are also targeted by Polymorph+ — it ships
FastFurnace and FastWorkbench integrations (1.3.3/1.4.0); `RecipeManager` also by ModernFix (reload exceptions only);
`ItemStack` also by EMI. No other optimizer touches recipe lookup. Codex/other agents' patches: none in these classes.

## Benchmark (dedicated server, MI + AE2 dev pack: 5194 recipes, 2398 crafting; vdsfi, one run per mode)
| | A vanilla | B FastSuite | C +FastWorkbench | D +FastFurnace (official) | E +FastFurnace (fleet fix) | Ox Optimization Compendium |
|---|---|---|---|---|---|---|
| crafting lookup p50 / p95 / p99 µs | 149 / 443 / 683 | 10 / 45 / 82 | 12.6 / 56 / 91 | 16.6 / 69 / 115 | 12.1 / 51 / 89 | 18.7 / – / 133 |
| alloc per crafting lookup | 10.9 KB | 1.2 KB | 1.4 KB | 1.4 KB | 1.4 KB | – |
| smelting lookup p50 µs | 8.3 | 3.6 | 1.46 | 1.41 | 1.05 | – |
| same recipes as vanilla (4331 inputs) | ref | ✓ | ✓ | ✓ | ✓ | ✓ |
| shift-craft 64 logs p50 / p99 ms | 18.0 / 44.4 | (run1: 1.2 / 9.3) | 0.77 / 5.7 | 0.61 / 7.1 | 0.68 / 8.5 | 0.60 / – |
| alloc per shift-craft | 370 KB | – | 137 KB | 138 KB | 138 KB | – |
| items conserved, shulker keeps contents | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 1024 furnaces MSPT mean / p95 / p99 | 1.73 / 2.29 / 5.89 | (run1) | 1.74 / 2.32 / 7.54 | 2.03 / 2.84 / 8.90 | 1.70 / 2.32 / 5.75 | 2.15 / – / 8.89 |
| furnace output in 60 s | 6144 iron | 6144 | 6144 | 6144 | 6144 | 6144 |
| recipe changed by datapack → output | gold ✓ | gold ✓ | gold ✓ | **iron ✗ (stale cache)** | gold ✓ | gold ✓ |
| /reload ms | 2888 | 3652 | 3402 | 2611 | 2610 | 3167 |
| first lookup (index build) ms | 1.3 | 23 | 18 | 22 | 24 | – |
Raw JSON: forks/.port-tools/qa-out/recipebench/ (run1 = first round incl. B; run2 = A C D E Ex with the corrected
shift-craft step). Ox includes ModernFix/ServerCore/etc. — its MSPT is not comparable to C–E.
With Polymorph+ (Ex): selection by Polymorph unchanged, outputs and invalidation correct.

## Findings
- FastSuite: ~12–19× faster crafting lookups, 8× less allocation, results identical to vanilla. Index rebuilt per
  RecipeMap ⇒ safe with /reload, datapacks, KubeJS. Unknown recipe types are not indexed (whitelist kept default).
- FastWorkbench: shift-craft ~25× faster, 2.7× less allocation; Data Components preserved; no dupes.
- FastFurnace: no measurable MSPT gain on 1024 steady-state furnaces (vanilla's CachedCheck already caches), and the
  official build keeps stale recipes after a data reload. Fleet fix (generation counter on server data load) makes it
  correct; kept because Polymorph+ integrates with it and it is harmless after the fix.
- Not tested in-world (no client automation for it): MineColonies teaching, Domum Architect's Cutter, AE2 crafting/
  pattern terminals with Polymorph widget, Mekanism/MI machines (own recipe types — not in FastSuite's whitelist),
  Create (no 26.1.2 Create port in QA yet), KubeJS (not in the dev pack; datapack reload covers the same mechanism).

## Packaging decision
Optimization Compendium = FastSuite + FastWorkbench + FastFurnace(fleet) + Placebo + Clumps + Alternate Current +
ServerCore + FerriteCore + ModernFix in one jar, built losslessly by `forks/.port-tools/merge-modjars.py`
(`forks/Optimization-Compendium/build.sh`): mod ids, configs, mixins, ATs (renamed), coremods, jar-in-jar, services,
licenses (LICENSES/, NOTICE) preserved; no class duplicates. Independent variant = the official jars (+ fleet
FastFurnace). Both cannot be installed together — NeoForge refuses duplicate mod ids.
Other notes: Clumps ↔ ServerCore XP merging is compatible (ServerCore only tunes vanilla merge fraction/radius,
require=0). FastCraft (ARR, closed) — no code used; its areas are covered by the current set (see README).
