# TP — быстрые переходы между директориями

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux-green)]()
[![License](https://img.shields.io/badge/license-MIT-lightgrey)]()

**TP (Teleport)** — кроссплатформенная CLI-утилита для сохранения именованных директорий и быстрого перехода к ним из терминала. Поддерживаются Bash, Zsh и PowerShell. Внешних Python-зависимостей нет.

## Возможности

- Переход по номеру или названию из любой текущей директории.
- Список названий с абсолютными путями или только названия.
- Добавление текущей директории.
- Удаление с подтверждением или с `-y`.
- Уникальные имена без учёта регистра.
- Поддержка Unicode и пробелов в путях.

## Требования

Python 3.10+. Linux: Bash или Zsh. Windows: PowerShell 5.1+ или PowerShell 7+.

## Установка на Linux

```bash
git clone https://github.com/USERNAME/tp.git
cd tp
chmod +x scripts/install_linux.sh
./scripts/install_linux.sh
```

Установщик установит Python-пакет, положит shell-функции в `~/.config/tp` и подключит их в `~/.bashrc` и `~/.zshrc`. Перезапустите терминал или выполните `source ~/.bashrc` либо `source ~/.zshrc`.

## Установка на Windows

Откройте PowerShell в папке проекта:

```powershell
git clone https://github.com/USERNAME/tp.git
cd tp
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
.\scripts\install_windows.ps1
```

Перезапустите PowerShell или выполните `. $PROFILE`. Убедитесь, что Python 3.10+ доступен как `python` в PATH.

## Использование в Windows CMD

Помимо PowerShell, утилиту TP можно использовать в стандартной командной строке Windows (CMD).

Для этого используется пакетный файл `shell/tp.cmd`. Он позволяет выполнять команды TP непосредственно в CMD, включая переходы между директориями в текущем окне терминала.

### Требования

- Windows 10 или Windows 11.
- Установленный Python 3.10 или новее.
- Установленный Python-пакет TP.
- Команда `python` должна быть доступна из CMD.

### Установка

**1. Создайте папку для пользовательских команд**

Откройте CMD и выполните:

```cmd
if not exist "%USERPROFILE%\bin" mkdir "%USERPROFILE%\bin"
```

**2. Скопируйте файл интеграции**

Находясь в CMD, выполните команду, заменив путь на фактическое расположение проекта:

```cmd
copy /Y "C:\Projects\TP_Utility\shell\tp.cmd" "%USERPROFILE%\bin\tp.cmd"
```

Например, если проект находится в `C:\ChechFiles\Projects\TP_Utility`:

```cmd
copy /Y "C:\ChechFiles\Projects\TP_Utility\shell\tp.cmd" "%USERPROFILE%\bin\tp.cmd"
```

После копирования файл должен находиться непосредственно по адресу:

```text
%USERPROFILE%\bin\tp.cmd
```

**Важно:** `tp.cmd` должен быть файлом, а не папкой с таким названием.

**3. Добавьте папку в переменную PATH**

Чтобы запускать TP из любой директории, добавьте `%USERPROFILE%\bin` в пользовательскую переменную `Path`.

Для этого:

1. Нажмите `Win + R`.
2. Введите `sysdm.cpl` и нажмите Enter.
3. Откройте вкладку «Дополнительно».
4. Нажмите «Переменные среды».
5. В разделе «Переменные среды пользователя» найдите `Path`.
6. Нажмите «Изменить», затем «Создать».
7. Добавьте следующую запись:

```text
%USERPROFILE%\bin
```

8. Подтвердите изменения кнопкой «ОК» во всех открытых окнах.

**4. Перезапустите CMD**

Закройте все открытые окна командной строки и откройте новое.

Проверьте, что Windows находит файл:

```cmd
where tp
```

Ожидаемый результат:

```text
C:\Users\Username\bin\tp.cmd
```

Затем проверьте работу утилиты:

```cmd
tp --help
```

Если появилась справка TP, установка завершена.

### Использование

После настройки CMD поддерживает те же основные команды TP, что и PowerShell:

| Команда | Описание |
|---|---|
| `tp --help` | Показать справку |
| `tp --list` или `tp -l` | Показать список директорий |
| `tp --names` или `tp -n` | Показать номера и названия |
| `tp --add projects` | Сохранить текущую директорию |
| `tp projects` | Перейти в директорию по названию |
| `tp 1` | Перейти в директорию по номеру |
| `tp --delete projects` | Удалить запись с подтверждением |
| `tp --delete -y projects` | Удалить запись без подтверждения |

### Пример работы

```cmd
C:\Users\Username>tp --add backend
Директория успешно сохранена.

C:\Users\Username>tp --list

1. backend — C:\Users\Username\Projects\Backend

C:\Users\Username>cd C:\

C:\>tp backend

C:\Users\Username\Projects\Backend>
```

Переход выполняется непосредственно в текущем окне CMD, поэтому не требуется открывать новое окно терминала.

### Устранение неполадок

**Команда `tp` не распознаётся**

Проверьте наличие файла:

```cmd
dir "%USERPROFILE%\bin\tp.cmd"
```

Проверьте переменную PATH:

```cmd
echo %PATH%
```

Убедитесь, что в ней присутствует `%USERPROFILE%\bin`. После изменения PATH необходимо открыть новое окно CMD.

**Команда `where tp` ничего не находит**

Проверьте, что файл `tp.cmd` находится непосредственно в `%USERPROFILE%\bin`, а не во вложенной папке `%USERPROFILE%\bin\tp.cmd`.

**Команда `python` не распознаётся**

Убедитесь, что Python установлен и доступен из CMD:

```cmd
python --version
```

Если Python не найден, добавьте каталог установки Python в PATH.

**Прямой запуск для диагностики**

Даже если PATH ещё не настроен, файл можно запустить напрямую:

```cmd
"%USERPROFILE%\bin\tp.cmd" --help
```

### Архитектурная особенность CMD

Обычная дочерняя программа Windows не может изменить текущую директорию родительского процесса CMD.

Поэтому интеграция использует пакетный файл `.cmd`, который выполняется непосредственно в командной оболочке. Это позволяет изменять текущую директорию без запуска отдельного окна терминала.

Данные TP при использовании CMD и PowerShell общие: обе оболочки работают с одним файлом конфигурации.

## Использование

Добавьте текущую директорию под именем:

```bash
cd ~/projects/backend
tp --add backend
```

Перейдите по имени или номеру:

```bash
tp backend
tp 1
```

Посмотрите все записи:

```bash
tp --list
tp -l
```

Посмотрите только названия:

```bash
tp --names
tp -n
```

Удалите с подтверждением:

```bash
tp --delete backend
tp --delete 2
```

Удалите без подтверждения:

```bash
tp --delete -y backend
tp --delete -y 2
```

Справка:

```bash
tp --help
```

## Команды

| Команда | Действие |
|---|---|
| `tp --help` | Справка |
| `tp --list`, `tp -l` | Номер, имя и абсолютный путь |
| `tp --names`, `tp -n` | Номер и имя |
| `tp --add NAME` | Сохранить текущую директорию |
| `tp NAME` | Перейти по названию |
| `tp NUMBER` | Перейти по номеру |
| `tp --delete NAME` | Удалить с подтверждением |
| `tp --delete NUMBER` | Удалить по номеру |
| `tp --delete -y NAME` | Удалить сразу |
| `tp --version` | Версия |

## Где хранятся записи

Файл создаётся автоматически при первом добавлении:

- Linux: `$XDG_CONFIG_HOME/tp/config.json`, иначе `~/.config/tp/config.json`.
- Windows: `%APPDATA%\\tp\\config.json`.

Формат:

```json
[
  {"name": "backend", "path": "/home/user/projects/backend"},
  {"name": "docs", "path": "/home/user/documents"}
]
```

## Как устроен переход

Процесс Python не может изменить рабочую директорию родительского терминала. Поэтому shell-функция вызывает Python для проверки и получения пути, а затем сама выполняет `cd` (Bash/Zsh) или `Set-Location` (PowerShell). Это позволяет оставаться в той же сессии терминала.

## Разработка и тесты

```bash
python -m venv .venv
# Linux: source .venv/bin/activate
# Windows: .venv\\Scripts\\Activate.ps1
python -m pip install -e .
python -m pip install pytest
pytest -q
```

Для перехода используйте shell-функцию `tp`, подключённую профилем. Запуск `python -m tp.cli` напрямую подходит для команд управления, но не может изменить директорию родительского терминала.

## Ограничения

- Номера отражают текущий порядок в списке и меняются после удаления.
- Названия уникальны без учёта регистра.
- Если целевая директория исчезла, TP сообщает об ошибке и не меняет текущую директорию.
- Атомарная запись защищает JSON от частичного сохранения, но одновременные операции записи из нескольких терминалов не блокируются.
- Команда `tp` должна быть shell-функцией; одного Python CLI для `cd` недостаточно.

## Удаление

Linux: `./scripts/uninstall.sh`, затем `python3 -m pip uninstall tp-shortcuts`. Удалите строки подключения TP из `~/.bashrc` и `~/.zshrc`.

Windows: удалите строку подключения из `$PROFILE`, удалите `$HOME\\.config\\tp`, затем выполните `python -m pip uninstall tp-shortcuts`.

## Лицензия

MIT. См. [LICENSE](LICENSE).
