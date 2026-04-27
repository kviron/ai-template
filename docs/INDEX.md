# Документация LLM Wiki Template

Полная документация по использованию шаблона.

## Навигация

### 🚀 Начало работы

- **[README.md](README.md)** — полное руководство по использованию
- **[EXAMPLES.md](EXAMPLES.md)** — примеры команд и сценариев работы
- **[STRUCTURE.md](STRUCTURE.md)** — детальное описание структуры проекта

### 🔧 Интеграции

- **[OBSIDIAN.md](OBSIDIAN.md)** — настройка Obsidian для визуализации
- **[MULTI-AGENT.md](MULTI-AGENT.md)** — работа с разными LLM агентами
- **[LIGHTRAG.md](LIGHTRAG.md)** — векторный поиск с графом знаний (500+ страниц)
- **[MEMORY-COMPILER.md](MEMORY-COMPILER.md)** — автосохранение разговоров с Claude

### 📊 Сравнения

- **[COMPARISON-MEMPALACE.md](COMPARISON-MEMPALACE.md)** — сравнение с MemPalace

## Быстрые ссылки

### Для пользователей

| Задача | Документ |
|--------|----------|
| Начать работу | [README.md](README.md) |
| Примеры команд | [EXAMPLES.md](EXAMPLES.md) |
| Настроить Obsidian | [OBSIDIAN.md](OBSIDIAN.md) |
| Использовать другой LLM | [MULTI-AGENT.md](MULTI-AGENT.md) |
| Масштабировать вики | [LIGHTRAG.md](LIGHTRAG.md) |
| Автосохранение | [MEMORY-COMPILER.md](MEMORY-COMPILER.md) |

### Для разработчиков

| Задача | Документ |
|--------|----------|
| Понять архитектуру | [STRUCTURE.md](STRUCTURE.md) |
| Сравнить решения | [COMPARISON-MEMPALACE.md](COMPARISON-MEMPALACE.md) |
| Схема для LLM | [../AGENTS.md](../AGENTS.md) |

## Структура документации

```
docs/
├── INDEX.md                      # Этот файл
├── README.md                     # Полное руководство
├── EXAMPLES.md                   # Примеры использования
├── STRUCTURE.md                  # Структура проекта
│
├── OBSIDIAN.md                   # Интеграция с Obsidian
├── MULTI-AGENT.md                # Мультиагентность
├── LIGHTRAG.md                   # Векторный поиск
├── MEMORY-COMPILER.md            # Автосохранение
│
└── COMPARISON-MEMPALACE.md       # Сравнение с MemPalace
```

## Для LLM агентов

LLM агенты читают **не эту документацию**, а файлы в корне проекта:

- **[../AGENTS.md](../AGENTS.md)** — основная схема работы (универсальная)
- **[../CLAUDE.md](../CLAUDE.md)** — симлинк для Claude Code
- **.cursorrules** — для Cursor
- **.windsurfrules** — для Windsurf
- **.aider.conf.yml** — для Aider

Эти файлы содержат инструкции по работе с вики: форматы страниц, команды, workflow.

## Обновление документации

Документация в `docs/` предназначена для людей и объясняет:
- Как использовать шаблон
- Как настроить интеграции
- Примеры и сценарии
- Сравнения с другими решениями

Если вы хотите изменить **поведение LLM**, редактируйте **AGENTS.md** в корне проекта.
