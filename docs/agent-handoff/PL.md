# Задание агенту PL

PL (ssh pl, 1 CPU / 1.9 Ги) — слабый сервер: НЕ запускать тяжёлых gradle-сборок.
Проверено ранее: репозиториев в /root/home нет (AUDIT 2026-10-27). Файловая структура нетронута.

## Задача PL-1: инвентаризация head-drop-систем в модпаке (без запусков)

- Обойти jar-файлы в модпаке mods/ (через NL, если PL не имеет прямой копии): найти моды,
  добавляющие головные/черепные дропы (head drops, trophies, skull-таблицы).
- Простая проверка без запуска Minecraft: unzip jar → scan `data/*/loot_tables` на head-предметы
  (`minecraft:player_head`, `minecraft:zombie_head`, `beheading:*`) — составить таблицу.
- Критерий: отчёт со списком head-систем, каждая с указанием: мод, механизм (loot table /
  GLM / mixin), конфликтует ли с beheading (двойной дроп).

## Задача PL-2: сверка beheading-мода (после push)

Beheading разработан на NL (`/root/home/forks/beheading`, main, коммит d98b6c7). Если NL-домен
недоступен, PL не копирует репозиторий: достаточно проверить jar-инкремент, когда NL-агент
выложит артефакт (N2). Никаких правок не требуется; при наличии jar — сравнить jar manifest +
`neoforge.mods.toml` (зависимости silentgear optional) и наличия `data/beheading/heads/default.json`.

Реальных тяжёлых задач для PL нет до завершения SGQA probe на NL.
