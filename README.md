# LLM Wiki Template

Универсальный шаблон для создания персональных баз знаний, поддерживаемых LLM.

> [!CAUTION]
> Используйте только официальный репозиторий и локальные файлы вашего проекта.
> Не запускайте сторонние «форки сборок» или скрипты из непроверенных источников.
> Больше деталей: [SECURITY.md](SECURITY.md).

## Установка

### Быстрый старт

```bash
# 1. Клонируйте репозиторий
git clone https://github.com/your-username/llm-wiki-template.git
cd llm-wiki-template

# 2. Запустите скрипт инициализации
# Linux/Mac:
chmod +x init.sh
./init.sh

# Windows:
init.bat

# 3. Откройте в Obsidian
# Obsidian → Open folder as vault → выберите директорию

# 4. Откройте в вашем LLM агенте
claude code .
# или: cursor . / opencode . и т.д.

# 5. Добавьте первый источник
# Сохраните статью в ai-assistant/raw/articles/

# 6. Обработайте источник
ingest ai-assistant/raw/articles/your-file.md
```

### Ручная установка

Если скрипт не работает, выполните вручную:

```bash
# 1. Установите зависимости
pip install -r requirements.txt
# или: uv sync

# 2. Создайте .env файл (опционально для LightRAG)
cp ai-assistant/.env.example ai-assistant/.env
# Отредактируйте и добавьте API ключи

# 3. Создайте конфигурацию LightRAG (опционально)
cp ai-assistant/lightrag_config.example.yaml ai-assistant/lightrag_config.yaml

# 4. Готово! Начните работать
```

## Быстрый старт

```bash
# 1. Скопируйте шаблон
cp -r template my-wiki
cd my-wiki

# 2. Откройте в Obsidian
# Obsidian → Open folder as vault → выберите директорию

# 3. Откройте в вашем LLM агенте
claude code .
# или: cursor . / opencode . и т.д.

# 4. Добавьте первый источник
# Сохраните статью в ai-assistant/raw/articles/

# 5. Обработайте источник
ingest ai-assistant/raw/articles/your-file.md
```

## Что это

Шаблон для построения **накапливающейся базы знаний**, где LLM делает всю рутинную работу по поддержке вики, а вы фокусируетесь на курировании источников и исследовании.

**Ключевое отличие от RAG**: знания компилируются один раз и поддерживаются в актуальном состоянии, а не извлекаются заново при каждом запросе.

## Возможности

✅ **Структурированная вики** — entities, concepts, patterns, sources  
✅ **Автосохранение разговоров** — Claude Memory Compiler  
✅ **Векторный поиск** — LightRAG с графом знаний (опционально)  
✅ **Obsidian интеграция** — Graph View, плагины  
✅ **Мультиагентность** — Claude Code, Cursor, OpenCode, Windsurf, Aider  
✅ **Полностью локально** — ничего не уходит в облако без вашего согласия  

## Основные команды

```bash
# Обработать источник
ingest [путь]

# Задать вопрос
query [вопрос]

# Проверить здоровье вики
lint

# Углубиться в тему
expand [тема]

# Сравнить технологии
compare [A] vs [B]
```

## Синхронизация агентов

Чтобы Cursor, Claude и другие агенты работали по одной схеме, используйте общий sync-скрипт:

```bash
python ai-assistant/scripts/sync-agent-configs.py
# или проверка без записи:
python ai-assistant/scripts/sync-agent-configs.py --dry-run
```

## Структура

```
template/
├── ai-assistant/           # Все файлы AI-ассистента
│   ├── raw/               # Исходные материалы
│   │   ├── articles/      # Статьи, туториалы
│   │   ├── images/        # Скриншоты, референсы
│   │   └── code-examples/ # Примеры кода
│   │
│   ├── wiki/              # База знаний (управляется LLM)
│   │   ├── entities/      # Технологии, библиотеки
│   │   ├── concepts/      # Паттерны, принципы
│   │   └── sources/       # Саммари источников
│   │
│   ├── daily/             # Логи разговоров (Memory Compiler)
│   ├── knowledge/         # Скомпилированные знания
│   └── hooks/             # Хуки для Memory Compiler
│
├── AGENTS.md              # Схема работы для LLM (основной файл)
├── CLAUDE.md              # Симлинк для Claude Code
│
└── docs/                  # Документация для людей
    ├── README.md          # Полное руководство
    ├── INDEX.md           # Навигация по документации
    ├── OBSIDIAN.md        # Интеграция с Obsidian
    ├── LIGHTRAG.md        # Векторный поиск
    ├── MEMORY-COMPILER.md # Контур памяти через hooks
    └── MULTI-AGENT.md     # Работа с разными LLM агентами
```

## Документация

### Для начала работы
- **[docs/README.md](docs/README.md)** — полное руководство
- **[docs/INDEX.md](docs/INDEX.md)** — навигация по актуальным гайдам
- **[docs/OBSIDIAN.md](docs/OBSIDIAN.md)** — настройка Obsidian

### Продвинутые возможности
- **[docs/LIGHTRAG.md](docs/LIGHTRAG.md)** — векторный поиск (500+ страниц)
- **[docs/MEMORY-COMPILER.md](docs/MEMORY-COMPILER.md)** — автосохранение разговоров
- **[docs/MULTI-AGENT.md](docs/MULTI-AGENT.md)** — работа с разными LLM

### Для LLM агентов
- **[AGENTS.md](AGENTS.md)** — основная схема работы (читают все агенты)
- **[CLAUDE.md](CLAUDE.md)** — симлинк для Claude Code

## Поддерживаемые LLM агенты

- **Claude Code** — читает CLAUDE.md
- **OpenCode / Pi** — читает AGENTS.md
- **Cursor** — читает .cursorrules
- **Windsurf** — читает .windsurfrules
- **Aider** — читает .aider.conf.yml

Все агенты следуют одной схеме работы из AGENTS.md.

## Философия

**Человек курирует, LLM поддерживает.**

Вы решаете что важно, какие источники добавить, какие вопросы задать. LLM делает всю рутину: саммари, перекрёстные ссылки, обновление страниц, поддержание консистентности.

Вики растёт и улучшается с каждым источником, потому что стоимость поддержки близка к нулю.

## Лицензия

MIT

## Процессы проекта

- [CHANGELOG.md](CHANGELOG.md) — история изменений шаблона.
- [SECURITY.md](SECURITY.md) — правила безопасности и доверенных источников.

## Ссылки

- [Karpathy's LLM Knowledge Base](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — оригинальная идея
- [Claude Memory Compiler](https://github.com/coleam00/claude-memory-compiler) — автосохранение разговоров
- [LightRAG](https://github.com/HKUDS/LightRAG) — векторный поиск с графом знаний
