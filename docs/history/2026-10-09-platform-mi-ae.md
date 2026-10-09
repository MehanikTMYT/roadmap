# 2026-10-09 — платформа, Domum, MI, AE-аддоны

## Сделано
- **Платформа:** все порты на NeoForge 26.1.2.114; тяжёлые сборки и смоук-тесты — на vdsfi
  (`forks/.port-tools/remote-build.sh`, с очисткой), визуальный QA под Xvfb со снимками (`mi-visual-qa.sh`).
- **Domum Ornamentum** → upstream `port/26.1` (их новый рендер/датаген), наш EMI-плагин и ru_ru сохранены.
- **MineColonies:** нумерация версии upstream (1.1.1397-26.1.2); стили-моды (Byzanti) грузятся после исправления
  поиска стилей в jar в Structurize.
- **Modern Industrialization:** закрыты функциональные TODO 26.1 (трубы↔машины, топливо, бочки/баки, броня на игроке,
  бочка-предмет, Jade, подсветка мультиблоков, сетка ключа, AE2-совместимость в dev-runtime); визуально подтверждено
  снимками. Не подтверждено: жидкость в большом баке.
- **AE-аддоны:** MEGA Cells (upstream 26.1) собран без правок; Better P2P портирован (Kotlin, KFF 6.3.0) — build ✓,
  клиент грузится.
- **Решения владельца:** TFMG ждём официальную 26.1.2, нефтехимию пока закрывает MI; Domum — на upstream-ветку;
  MineColonies Tweaks — только нужное; Clavis — запрос авторам; Gun Tweaks / NEC / Olaf's — SKIP (запрет раздачи).

## Найдено, требует отдельной работы
- EMI ↔ AE2: при загрузке EMI-плагина AE2 вне рендер-потока падает выгрузка глифов шрифта
  («Close the existing render pass…»).
- MI: жидкость в собранном большом баке не видна на снимке (данные на клиенте верные).
- Better P2P: подсветка туннелей больше не видна сквозь стены (нужен свой RenderPipeline).

## Дальше по плану
1. AE2 Things (AE2Things-Forge, 1.21.1 → 26.1.2).
2. Клиентский QA (Create, CSB, MineColonies+аддоны, MEGA/Better P2P) — пользователь в игре или визуальный QA.
3. Порты аддонов Create (после QA Create), MI-аддоны, Mekanism-аудит → Applied Mekanistics.
4. Ponder/Create — на upstream вместе, когда выйдет Create 26.1.
