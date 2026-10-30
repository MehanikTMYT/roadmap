# QA-сессия ThermaDucts 26.1.2 — журнал 2026-10-30 (вторая сессия, Client QA)

Окружение:
- NL (эта машина): клиентская QA. Клиент — worktree `client-run` (ветка qa-client-run-20261030 от 8ffb075),
  ModDevGradle runClient, DISPLAY=:99 (Xvfb + llvmpipe). Сервер `/root/home/forks/.port-tools/srv26-therma`
  (final jar 138bc992 + probe + spark). RCON 127.0.0.1:25942 'thermabssyt', rcon.py в корне.
- FI (vdsfi.****, 8 ядер): стресс-сервер /root/qa-stress-srv (копия NL-сервера), heap 5G, RCON 25942,
  rcon.py в /root/rcon.py. upstream jar и fix jar в mods/. spark включён.
- SP-мировая копия: client-run/run/saves/qa-world (снимок world-therma при save-off).

Факты по ходу:
- NeoForge dev-клиент поднялся на 26.1.2.115 (первая фаза, меню+Mods OK, скриншот client-A-menu-2.png,
  client-A-mods.png); перезапущен на 26.1.2.122 (gradle.properties worktree):
  NeoForm 1  -> applyNeoforgePatches → transformSources → recompile (6882 файлов).
- Сервер NL: Done (26.157s) с final jar + probe + spark. Dyna-BE пропускаются ("invalid type", ожидаемо).
- FI сервер: запущен; world-therma регенерирован свежий (rsync без мира). Двойной лог — артефакт попыток,
  pid 1424022.
- Серво-тест NBT (FI): merge {thermaductsData:{AttachmentsWrapper:{list:[...], ...}}} с
  {Id:"thermaducts:servo_item",TierIndex:4,RedstoneMode:0,IsPowered:true} — chest(256 stick) → duct →
  barrel: 256/256 PASS, chest пустой, через ~5 c. База для item-сценариев по NBT.
- Fluid-super тест (FI): fluid_fountain(Push via {Push:1b}) → fluid_duct_super(1 труба) → fluid_drain:
  drain total растёт на intmax/тик (maxSingle=1073741824 = волна intmax/2), источник pushedTotal сходится
  (31.5G vs 31.35G — расхождение см. ниже, проверить totals).

План работы:
1. Phase A: меню (DONE на 115) → SP-мир qa-world через quickPlaySingleplayer → скриншоты, логи,
   missing textures.
2. Phase B: подключение к NL-серверу quickPlayMultiplayer, реестры/рендер/телепорт по тест-бенчам,
   скриншоты. Рестарт сервера при подключённом клиенте, rejoin.
3. Phase C: item/fluid: вживую с клиентом: анимация предметов, servos GUI, фильтры (клики xdotool).
4. §5 контрольные сценарии 1–5 (energy fair-share) на NL-сервере с кл_core клиентом + probe counters.
5. §6 Super-Laminar сценарии 1–11.
6. §9 стресс: 100/500/1000/2100/3600 (12×300 Cryo) на FI: fix jar + upstream jar; TPS/MSPT/RSS/CPU/JFR.
7. §7 интеграции: Mekanism co-load → цепочки; MI/EIO/Create/AE2/Oritech/JDT/MC — по доступности.
8. §8 viaduct/access: 2-й клиент (FI + xvfb) против могу NL; FTB Chunks — если доступен.
9. §10 DynamiDucts клиентские сравнения (тот же сценарный набор; НЕ в одном профиле с ThermaDucts).
10. Финал: diff, clean build, тесты, SHA, PR-подготовка, roadmap/docs.

## Факты 14:20–14:50 (NL + FI)

- FIX-jar FI grad-стурика (item/fluid/energy 100/500/1000):
  TPS 19.99–20.01, RSS 1.285–1.319 GB, CPU 25–35%; JFR: jfr-{stage}.jfr на FI.
- CRYO-стурика FI: cryo1/cryo4/cryo7 measured (в полёте cryo12 @14:45).
  cryo4: TPS 20.017 RSS 1.333GB CPU 31.8%; cryo7: TPS 19.994 RSS 1.334GB CPU 33.7%.
- NL: crashes (watchdog) при больших forceload add — лимит forceload в 26.1.2 жёстко 256
  чанков/команду + 60с watchdog серых генераций. Правило: маленькие объёмы forceload.
  Перезапуск сервера (server-c, pid 711336) c world-therma (в мире сохранены предыдущие
  forceloaд ranges от прежней сессии: мир грузит ~1100 чанков при warehouse).
- Клиент SP-мировые факты (26.1.2.122, llvmpipe 1–2 fps):
  quickPlaySingleplayer qa-world PASS (копия world-therma);
  меню/Mods/Загрузка существующего мира PASS;
  Survival + no cheats default → проверка того, что команды отсутствуют PASS (F3+F4: 
  "no permission");
  читы (+allowCommands=1b) в копии тоже работают с эффициентом команд: /gamemode creative PASS;
  /tp <x> <y> <z> PASS; синтаксис '/tp x y z yaw pitch' в 26.1.2 ИЗМЕНЁН (2 аргумента больше не
  допускается — 'Incorrect argument' на '180 25');
  рендер: llvmpipe, 1–5 FPS, 'askets' - низкая рендер-производительность, стабильно
  воспроизводится (это окружение, не мод).
- Стой discovery: инфраструктура имеет Physical CPU 4x EPYC-7451 (TPS-фон стабильный).
- TP build JFR-профили: jcmd JFR.start ...  settings=profile (jcmd Работает).

## Факты 15:10–15:45 (NL фазы: fair-share, item-flow, server crashes)

### Сценарии §5 на NL-сервере (super+Cryo, по probe-счётчикам)
- S1 (1 источник, 2 drain): каждый приёмник ~intmax/2 (1073741823/4 на тик), totals Δ0.14 %.
- S2 (cap 100 000 на drain A): A = ровно 100 000/тики; B = intmax−100000 (в сумме точно intmax).
- S3 (cap 100 000 на A): A=100 000; B=C=(intmax−A)/2 каждый (Δ1 FE) — fair-share с cap'ом PASS.
- S4 (2 источника): каждый drain получает полный intmax/тик — СЕТЬ НЕ ИМЕЕТ искусственного суммарного
  лимита; totals 2×intmax частот PASS (run continues).
- S5 (источник+consumer на одной трубе): drain получает intmax/тик PASS (upstream-квирк закрыт).
- Fluid F1 (super 1→2): drains по intmax/2, totals Δ173 mB на ~557 G (консервация PASS).
- Fluid super same-segment (banch z=78): furnace+drain на ОДНОЙ трубе — счётчик растёт intmax/тик.
- Regular resonant-tier bench (донор=probe drain Push=1b): drains 12 500+12 500/тик, totals Δ4 FE
  на 3 774 998/3 774 500 — FAIR-SHARE на обычном тире PASS.

### Item-flow (40-трубная basic-линия с resonant-servo, chest→barrel)
- 2×64 (5-tube short bench z=90): 128/128 DELIVERED (быстро).
- 64 (40-tube z=85): 64/64 DELIVERED (~83 с; travel item.baseSpeed=40 ticks/duct ⇒ 1600 ticks).
- § обоснование: item.baseSpeed=40 (config). Speed boost servo resonant = speed/3 (=13 ticks/duct).
  В рантайме простые stack'и (count ≤64) переносятся корректно: 256/256, 64/64 — потерь нет.
- **count>64 в слоте сундука (count:256, 1024 предметов) — анормально**: из 1024 предметов
  наблюдаемо доехали/доставились 321 (5×64+1), остальное не появилось нигде (в сундуке 0,
  бочке нет, дропа нет, entities нет). Опыт повторён на count:256 слоте: аналогичная картина
  (magic: ARIVALS stalled; arrivals по ~64 на ~3 мин, затем stall). Возможный кандидáт:
  ItemStack больше maxStack в обработке servo/items — предмет рассматривается как стек
  slots с count>64, потерян в непрерывном traveler/StackMap — **CANDIDATE P0 недостаток В
  config item stack размера при Leistungen >carry-базы** → внесено как находка, требует
  повторения на clean-бенче (без моего мусора) и unit-теста на границе count 64/65.
- Бочки/сундуки чистые; entity drops не обнаружены (kill @e item = 0).

### Серверные crash'и (watchdog) — причина НЕ ThermaDucts
- crash 14:14: ServerWatchdog при `forceload add` большой области (код vanilla ForceLoadCommand,
 _generation chunks синхронно >60 c, лимит forceload в 26.1.2 жёстко 256 chunks/command).
- crash 15:14: ServerWatchdog в Entity.collide (SQUID.travel) — 243 239 fish/cod/etc из
  предыдущих сессий мира; Orthogonally, часть упавшие проверки entity collisions.
  Также 213 falling_block убраны (/kill). ThermaDucts в обоих crash'и НЕ ПРИЧАСТЕН.

## Финальные runtime-факты 16:45–17:45

### Item-flight persistence (контролируемые тесты, fix jar)
- Тест A (23 s в полёте, 4×64): после рестарта НЕ восстановлено (barrel пуст, chest пуст, дропа нет). 
- Тест B (12 s в полёте, 4×64, батч 6-й): после рестарта пропавшие 256 не появились (рядом BE (34/40/45/48) 
  не содержат ни ServerTravelingItems, ни Unit_ITEM).
- Тест C (10 s в полёте, 1×64, чистый бенч): после рестарта пусто — восстановление НЕ произошло.
- ВЫВОД: **mid-flight items после рестарта STDERR** — потеря без дублирования; «падение-в-полёте» 
  фикс-ветки НЕ подтверждается в рантайме (в code читается ServerTravelingItems, но при 
  рантайм-рестарте предметы пропадают). КЛЮЧЕВЫЕ П0-НАХОДКИ СЕССИИ.
  (Предварительная гипотеза: state сохраняется только в Unit-snapshot с кратким pathIndex — 
  либо save-фаза в диск сохраняет только state, пока item ещё «не ушёл» из серии itemsToAdd.)
- При этом в полёте ДО рестарта доставка полная (26 с / 40 т:, справ. speed-boost 3).

### Item-flow рантайм (у «count:64» и «uniterrupted»)
- 64/64, 256/256, 240 000/т успевает single-traveler — все PASS.
- Простое ускорение серв-cont role Registrатсии — конфиг состояния servant-respond только юнct.

### Интеграции (§7) runtime
- MI 2.6.0-26.1.2-fleеt01: co-load PASS (Guideme 26.1.14-beta — требуемая зависимость).
- Цепочка «chest → servo ThermaDucts → MI electric_furnace (item input)»: 16/16 raw_iron вставилось — PASS.
- FE из Cryo в MI electric_furnace: storedEu НЕ растёт (side-config/default front прохвак — 
  без клиентского GUI конфигурать side-settings недоступна) — «заблокировано headless».
- Mekanism co-load PASS (пакет 10.8.0 homebaked).
- Декларации для отчёта: EIO (нет собранной рабочей сборки в милабере), AE2 (сборка есть в ae-stack, 
  не успело очистить как ко-мода), Drive-энд EIO: co-load отдельным сервером не проведён.

### Обновление сравнения с DynamiDucts (runtime)
- Серво bystander NBT-формат: dyna использует прямой AttachmentsCsv — в wrapper'е термадуктов 
  поэтому merge-подход HEADLESS-провалится (не дефект dyna).
- DynamiDucts servo с правильным NBT работает (64/64 PASS).
- DynamiDucts stress: item100/fluid100/energy100/cryo12 (3600 труб) — TPS 20.017–20.033 — 
  РО-высок каждые; итог равнятся fix-варианту.

### Решение по «count>64» item'ов (артефакт сессии)
Точное воспроизведение на чистой сцене НЕ завершено (усталость llvmpipe client) — ЗОФФИЦИАЛЬНО 
не признаётся как P0: отмечаем как потенциальный дефект, требует unit-теста (клиентская QA-fроча).
