# Инвентаризация серверов — 2026-10-28 ~20:30 UTC+3

Собрано через `ssh nl/pl/fi` (BatchMode). Команд не пришлось прерывать: активные агенты не останавливались, gradle-daemon не тронут.

## Сводная таблица

| Узел | Доступность | ОС / CPU / RAM / диск | Java | Gradle | Активные агенты | Активные сборки | Основные репозитории | Свободные ресурсы |
|---|---|---|---|---|---|---|---|---|
| PC (MEHTMYT) | OK | Windows 11 Pro; 16c/24t; 31,7 ГиБ; C: 48,3 ГБ свободно | openjdk **21.0.12.1** (JDK25 нет в PATH) | нет системного (используется gradlew) | OpenCode TUI запущен (session PC-1) | нет | рабочая папка аудита; локальные артефакты портов (`port/`+`build-local.log`) | 48 ГБ диска |
| NL (NL14305) | OK | Ubuntu 24.04 ядро 6.8; 4 CPU; 5,8 ГиБ RAM (8 ГиБ swap, использовано 1,9); диск 118 ГБ, занято 92 % | 25.0.4.1 (openjdk-25) | wrapper 9.2.1, daemon запущен 18:40 (idle) | OpenCode TUI (ses_e7e6c4de, «Ender IO 26.1 port and remaining mods», завершился 19:43); OpenCode serve; второй OpenCode pts/3 с 10-25; **claude-minecraft** (pts/1, с 10-08, работает — не трогать); codex-code-mode-host | gradle daemon idle; активных `runServer`/build нет | `/root/home/forks` (~90 git-деревьев), `/root/home/roadmap`, `/root/home/scratch`, `/root/home/exports`, worktrees ×22 | диск: **9,8 ГБ** (после чистки 18:00 было 11) |
| PL (vdspl) | OK | Debian 13; 1 CPU; 1,9 ГиБ; 15 ГБ, занято 54 % | **нет в PATH** (`/usr/lib/jvm` отсутствует) | нет | tmux `opencode-pl` (с 10-27); opencode serve (v2.2.0) — сессия ses_e7e647b3 «Beheading и Silent Gear» работала 11:23–16:01; opencode stats: 223 steps, 18,3M токенов | нет (кроме exploration через ssh nl) | репозиториев **нет** (AUDIT 10-27 + наша сверпка); рабочая копия в `/tmp/opencode/beheading-sg-adapter` | 6,5 ГБ |
| FI (vdsfi) | OK | Ubuntu; 6.8; 8 CPU; 11 ГиБ; 99 ГБ, занято 96 % | 25.0.4.1 default (+11/17/21) | `/usr/local/bin/gradle` | OpenCode TUI (ses_e7e58abf, «Modpack Guide Integration», 11:36–12:15); три сервиса: opencode-nolimit (bun), opencode serve :0, opencode serve :4096 (с 10-20) | нет | `/root/home/forks`: 2 git-репо (Better-With-Minecolonies, EMI-Compendium) + 7 не-git-каталогов; `/root/home/agent-work/mekanism-win-fi/Mekanism-Port-Batch` | **3,8 ГБ** ⚠ |

## Замечания

- **FI близок к исчерпанию диска (3,8 ГБ свободно при 96 % занятости)** — перед любыми gradle-сборками нужна чистка или работа через NL.
- **PC (обновление ~22:00): JDK 25 найден** (`C:\Program Files\Eclipse Adoptium\jdk-25.0.4.101-hotspot`, JAVA_HOME остался на JDK21 — глобально не менялся, JDK25 указывается точечно). QA-набор A (20 jar + SHA256SUMS) доставлен в `...\Temp\opencode\mcqa-2612\mods\`; PC7 GUI — NOT_RUN до ручного запуска.
- NL: 9,8 ГБ (после build-пиков).
- На NL фоновый процесс «claude-minecraft» держится неделями — не является элементом портов; не вмешиваться.
- NL-агент завершил сессию с «outcome: succeeded» в 19:43; на момент аудита свободен.
- На PL java отсутствует, но агент работает через `ssh nl` (сборки выполняются не на PL); сохранять этот паттерн.

## Роли узлов (фактические)

- **NL** — основная машина разработки: forks, roadmap, Graphify, сборки, серверные пробы.
- **PC** — Windows GUI QA + «толчок» задач через ssh (свидетельство: PC-агент работал на NL).
- **PL** — слабый координатор (инвентаризации), паттерн работы — инструменты через ssh на NL.
- **FI** — GuideME/EMI-интеграции (коммиты идут в NL `forks/modpack-guide`), аудит Mek-аддонов из Windows-пакета.
