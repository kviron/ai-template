# Подготовка шаблона для публикации

Инструкция по подготовке шаблона перед публикацией в репозиторий.

## Что нужно сделать перед публикацией

### 1. Очистить персональные данные

```bash
# Удалить .venv (будет создан при инициализации)
rm -rf ai-assistant/.venv/

# Удалить settings.local.json (персональные настройки)
rm .claude/settings.local.json

# Удалить memory (персональная память Claude)
rm -rf .claude/memory/

# Удалить .env если есть (API ключи)
rm ai-assistant/.env

# Удалить lightrag_config.yaml если есть (будет создан из example)
rm ai-assistant/lightrag_config.yaml

# Удалить uv.lock (будет создан при инициализации)
rm ai-assistant/uv.lock
```

### 2. Очистить сгенерированные данные

```bash
# Очистить daily/ (логи разговоров)
rm -rf ai-assistant/daily/*
mkdir -p ai-assistant/daily/.gitkeep
touch ai-assistant/daily/.gitkeep

# Очистить knowledge/ (скомпилированные знания)
rm -rf ai-assistant/knowledge/concepts/*
rm -rf ai-assistant/knowledge/connections/*
rm -rf ai-assistant/knowledge/qa/*
rm -f ai-assistant/knowledge/index.md
rm -f ai-assistant/knowledge/log.md
mkdir -p ai-assistant/knowledge/concepts/.gitkeep
mkdir -p ai-assistant/knowledge/connections/.gitkeep
mkdir -p ai-assistant/knowledge/qa/.gitkeep
touch ai-assistant/knowledge/concepts/.gitkeep
touch ai-assistant/knowledge/connections/.gitkeep
touch ai-assistant/knowledge/qa/.gitkeep

# Очистить lightrag_cache/ если есть
rm -rf ai-assistant/lightrag_cache/

# Очистить raw/ (оставить только структуру)
find ai-assistant/raw/ -type f ! -name ".gitkeep" -delete
find ai-assistant/raw/ -type d -empty -exec touch {}/.gitkeep \;
```

### 3. Проверить .gitignore

Убедитесь что .gitignore содержит:

```gitignore
# Персональные данные
ai-assistant/.env
.claude/settings.local.json
.claude/memory/

# Сгенерированные данные
ai-assistant/.venv/
ai-assistant/uv.lock
ai-assistant/daily/
ai-assistant/knowledge/
ai-assistant/lightrag_cache/

# Obsidian (опционально - можно коммитить настройки)
.obsidian/workspace.json
```

### 4. Проверить example файлы

Убедитесь что есть:
- `ai-assistant/.env.example` — шаблон для API ключей
- `ai-assistant/lightrag_config.example.yaml` — шаблон конфигурации LightRAG

### 5. Проверить документацию

Убедитесь что все ссылки работают:
- `README.md` — краткий обзор
- `docs/README.md` — полное руководство
- `docs/INDEX.md` — навигация
- Все остальные файлы в `docs/`

### 6. Проверить скрипты инициализации

- `init.sh` — для Linux/Mac
- `init.bat` — для Windows

Убедитесь что они исполняемые:
```bash
chmod +x init.sh
```

## Структура для публикации

```
template/
├── .claude/
│   └── settings.json          # Хуки (БЕЗ settings.local.json и memory/)
├── .obsidian/
│   └── app.json               # Базовые настройки Obsidian
├── ai-assistant/              # Все файлы AI-ассистента
│   ├── hooks/                 # Хуки Memory Compiler
│   ├── scripts/               # Скрипты (LightRAG, Memory Compiler)
│   ├── raw/                   # Пустые директории с .gitkeep
│   ├── wiki/                  # Базовые файлы (index.md, log.md, overview.md)
│   ├── daily/                 # Пустая директория с .gitkeep
│   ├── knowledge/             # Пустые директории с .gitkeep
│   ├── .env.example           # Шаблон для API ключей
│   ├── lightrag_config.example.yaml  # Шаблон конфигурации LightRAG
│   ├── pyproject.toml         # Python зависимости
│   └── requirements.txt       # Python зависимости (альтернатива)
│
├── docs/                      # Документация для людей
├── .aider.conf.yml            # Конфигурация для Aider
├── .cursorrules               # Конфигурация для Cursor
├── .gitignore                 # Правила игнорирования
├── .windsurfrules             # Конфигурация для Windsurf
├── AGENTS.md                  # Схема для LLM (основной файл)
├── CLAUDE.md                  # Симлинк для Claude Code
├── README.md                  # Краткий обзор
├── init.sh                    # Скрипт инициализации (Linux/Mac)
└── init.bat                   # Скрипт инициализации (Windows)
```

## Команда для очистки (всё в одном)

```bash
# Создайте скрипт clean-for-publish.sh
cat > clean-for-publish.sh << 'EOF'
#!/bin/bash
echo "Очистка шаблона для публикации..."

# Удалить персональные данные
rm -rf ai-assistant/.venv/
rm -f .claude/settings.local.json
rm -rf .claude/memory/
rm -f ai-assistant/.env
rm -f ai-assistant/lightrag_config.yaml
rm -f ai-assistant/uv.lock

# Очистить сгенерированные данные
rm -rf ai-assistant/daily/*
rm -rf ai-assistant/knowledge/concepts/*
rm -rf ai-assistant/knowledge/connections/*
rm -rf ai-assistant/knowledge/qa/*
rm -f ai-assistant/knowledge/index.md
rm -f ai-assistant/knowledge/log.md
rm -rf ai-assistant/lightrag_cache/

# Создать .gitkeep файлы
touch ai-assistant/daily/.gitkeep
touch ai-assistant/knowledge/concepts/.gitkeep
touch ai-assistant/knowledge/connections/.gitkeep
touch ai-assistant/knowledge/qa/.gitkeep

# Очистить raw/ (оставить структуру)
find ai-assistant/raw/ -type f ! -name ".gitkeep" -delete
find ai-assistant/raw/ -type d -empty -exec touch {}/.gitkeep \;

echo "✓ Шаблон готов к публикации"
EOF

chmod +x clean-for-publish.sh
./clean-for-publish.sh
```

## После публикации

### Инструкция для пользователей

Добавьте в README.md:

```markdown
## Установка

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/your-username/llm-wiki-template.git
   cd llm-wiki-template
   ```

2. Запустите скрипт инициализации:
   
   **Linux/Mac:**
   ```bash
   chmod +x init.sh
   ./init.sh
   ```
   
   **Windows:**
   ```cmd
   init.bat
   ```

3. Откройте в Obsidian и вашем LLM агенте

4. Начните добавлять источники!
```

## Проверка перед публикацией

- [ ] Удалены все персональные данные
- [ ] Удалены все сгенерированные файлы
- [ ] .gitignore настроен правильно
- [ ] Example файлы на месте
- [ ] Документация актуальна
- [ ] Скрипты инициализации работают
- [ ] README.md содержит инструкции по установке
- [ ] Все ссылки в документации работают
- [ ] .gitkeep файлы в пустых директориях

## Тестирование

Перед публикацией протестируйте:

```bash
# 1. Клонируйте в новую директорию
cd /tmp
git clone /path/to/your/template test-template
cd test-template

# 2. Запустите инициализацию
./init.sh  # или init.bat на Windows

# 3. Проверьте что всё работает
# - Откройте в Obsidian
# - Откройте в Claude Code
# - Добавьте тестовый источник
# - Запустите ingest

# 4. Если всё работает - готово к публикации!
```

## Публикация

```bash
# 1. Создайте репозиторий на GitHub

# 2. Добавьте remote
git remote add origin https://github.com/your-username/llm-wiki-template.git

# 3. Запушьте
git add .
git commit -m "Initial commit: LLM Wiki Template"
git push -u origin main

# 4. Добавьте описание и теги на GitHub
# Tags: knowledge-base, llm, wiki, obsidian, claude, rag
```

## Поддержка

После публикации:
- Добавьте LICENSE (MIT рекомендуется)
- Создайте CONTRIBUTING.md если хотите принимать PR
- Настройте GitHub Issues для багов и вопросов
- Добавьте GitHub Actions для CI (опционально)
