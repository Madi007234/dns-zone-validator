# DNS Zone Validator

[Instructions in English](../README.md)

Проверяет локальный список DNS-записей. Находит неверные IP-адреса, дубликаты, конфликты CNAME, внутренние MX без A/AAAA и разные TTL у записей с одним именем и типом.

## Запуск

Нужен Python 3.10 или новее. Устанавливать библиотеки не нужно. Скачай ZIP через **Code → Download ZIP**, распакуй его и открой терминал в папке с `app.py`.

### Windows (PowerShell)

```powershell
py -3 --version
py -3 app.py examples/sample.json
py -3 app.py examples/sample.json --format html --output report.html
```

Если команды `py` нет, проверь версию через `python --version` и используй `python`.

### Linux и macOS

```bash
python3 --version
python3 app.py examples/sample.json
python3 app.py examples/sample.json --format html --output report.html
```

Открой `report.html` в браузере. Запускать сервер не нужно.

## Что показывает отчёт

Запусти [пример с разными TTL](../examples/mixed-ttl.json), чтобы увидеть предупреждение `INCONSISTENT_RRSET_TTL`. В примере у двух A-записей одного имени заданы значения 300 и 900.

По умолчанию результат выводится в терминал в виде JSON. Параметр `--format` поддерживает JSON, CSV, Markdown и HTML, параметр `--output PATH` сохраняет отчёт в файл. Ошибка ввода даёт код 1. Если указан `--strict` и есть замечания, программа вернёт код 2.

## Тесты

Windows: `py -3 -m unittest discover -s tests -v`

Linux и macOS: `python3 -m unittest discover -s tests -v`

На входе нужен JSON, а не файл зоны BIND. Утилита не отправляет DNS-запросы, не проверяет DNSSEC и не меняет записи.
