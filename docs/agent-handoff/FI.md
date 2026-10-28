# Задание агенту FI

FI (ssh fi, 8 CPU / 11 Ги) — главный сервер работы на GuideME/EMI интеграции.

## Состояние

- FI делал: EMI Compendium e1fcc2b → перенесён на NL. Дальше только сверка.
- FI Better-With-Minecolonies 5b78a77 — предок NL 15c3ceb; новых исправлений FI нет.

## Задания FI-1..3

1. **FI-1 (GuideME 26.1.15-beta update)**: GuideME официальный 26.1.15-beta уже вышел.
   Проверить: локальный 26.1.14-beta (установленный в порт) vs 26.1.15-beta — получить Arтефакт
   от официального источника (Maven?), сравнить `Guide.builder`, `GuidesCommon.openGuide`,
   `GuideUiHost.navigateTo`. Если не изменился публичный контракт, документировать и
   зафиксировать в modpack-guide.
2. **FI-2 (Ponder ↔ GuideME bridge)**: на NL уже открыто:
   `SceneRegistryAccess.doScenesExistForId`, `compile(Identifier)` работает по component ID —
   **НЕ** произвольный scene ID. Не регистрировать отдельныйое scene ID: перевод предмета ->
   component ID через перечень `getRegisteredEntries`. Продолжить инкремент по
   `docs/modpack-guide-integration.md`.
3. **FI-3 (EMI ↔ GuideME)**: дальше чтение рецептов — как уже открыт мост рецептов
   (EFective Transfer), только без правок ядра EMI. Миксин не писать без инспект.
   Путь от useRouter + расширения guideme API.

## Фиксация

При изменении — коммит в `forks/modpack-guide` (ветка main) либо фиксация через
docs/agent-handoff/STATE.md (roadmap GitHub).

## Обязательные зависимости

- Не трогать forks/EMI tree (заморожен).
- Помнить: forks/SEMI — iv upstream-база EMI; сохранять форк.
