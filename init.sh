#!/bin/bash
# Скрипт инициализации LLM Wiki Template
# Запустите после клонирования репозитория

set -e

echo "╔══════════════════════════════════════════════════════════════╗"
echo "║         LLM WIKI TEMPLATE — ИНИЦИАЛИЗАЦИЯ                    ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# 1. Проверка зависимостей
echo "1. Проверка зависимостей..."

if ! command -v python3 &> /dev/null; then
    echo "✗ Python 3 не установлен"
    echo "  Установите Python 3.9+ с https://www.python.org/"
    exit 1
fi
echo "✓ Python 3 установлен"

if ! command -v uv &> /dev/null; then
    echo "⚠ uv не установлен (опционально для Memory Compiler)"
    echo "  Установите: python3 -m pip install uv"
else
    echo "✓ uv установлен"
fi

echo ""

# 2. Установка Python зависимостей
echo "2. Установка зависимостей..."

if command -v uv &> /dev/null; then
    echo "Используем uv для установки..."
    uv sync
else
    echo "Используем pip для установки..."
    python3 -m pip install -r requirements.txt
fi

echo "✓ Зависимости установлены"
echo ""

# 3. Создание .env файла
echo "3. Настройка .env файла..."

if [ ! -f ai-assistant/.env ]; then
    cp ai-assistant/.env.example ai-assistant/.env
    echo "✓ Создан .env файл"
    echo "⚠ Отредактируйте ai-assistant/.env и добавьте API ключи (опционально для LightRAG)"
else
    echo "✓ .env файл уже существует"
fi

echo ""

# 4. Создание lightrag_config.yaml
echo "4. Настройка LightRAG..."

if [ ! -f ai-assistant/lightrag_config.yaml ]; then
    cp ai-assistant/lightrag_config.example.yaml ai-assistant/lightrag_config.yaml
    echo "✓ Создан lightrag_config.yaml"
else
    echo "✓ lightrag_config.yaml уже существует"
fi

echo ""

# 5. Проверка структуры директорий
echo "5. Проверка структуры директорий..."

dirs=("ai-assistant/raw/articles" "ai-assistant/raw/papers" "ai-assistant/raw/images" "ai-assistant/raw/assets" "ai-assistant/raw/code-examples" "ai-assistant/raw/design-files"
      "ai-assistant/wiki/entities" "ai-assistant/wiki/concepts" "ai-assistant/wiki/sources" "ai-assistant/wiki/patterns" "ai-assistant/wiki/comparisons" "ai-assistant/wiki/tools"
      "ai-assistant/daily" "ai-assistant/knowledge/concepts" "ai-assistant/knowledge/connections" "ai-assistant/knowledge/qa")

for dir in "${dirs[@]}"; do
    mkdir -p "$dir"
done

echo "✓ Все директории созданы"
echo ""

# 6. Инициализация git (если нужно)
echo "6. Проверка git..."

if [ ! -d .git ]; then
    echo "⚠ Git репозиторий не инициализирован"
    read -p "Инициализировать git? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        git init
        git add .
        git commit -m "Initial commit: LLM Wiki Template"
        echo "✓ Git репозиторий инициализирован"
    fi
else
    echo "✓ Git репозиторий уже существует"
fi

echo ""

# 7. Итоги
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║         ИНИЦИАЛИЗАЦИЯ ЗАВЕРШЕНА                              ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""
echo "Следующие шаги:"
echo ""
echo "1. Откройте в Obsidian:"
echo "   Obsidian → Open folder as vault → выберите эту директорию"
echo ""
echo "2. Откройте в вашем LLM агенте:"
echo "   claude code ."
echo "   # или: cursor . / opencode . и т.д."
echo ""
echo "3. Добавьте первый источник:"
echo "   Сохраните статью в ai-assistant/raw/articles/"
echo ""
echo "4. Обработайте источник:"
echo "   ingest ai-assistant/raw/articles/your-file.md"
echo ""
echo "5. Начните работать:"
echo "   query [ваш вопрос]"
echo "   lint"
echo "   expand [тема]"
echo ""
echo "Документация: docs/README.md"
echo ""
