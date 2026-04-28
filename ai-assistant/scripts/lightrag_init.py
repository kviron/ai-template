#!/usr/bin/env python3
"""
LightRAG Initialization Script
Инициализирует LightRAG для LLM Wiki
"""

import os
import sys
from pathlib import Path
import yaml

def check_dependencies():
    """Проверка установленных зависимостей"""
    try:
        import lightrag
        print("✓ lightrag-hku установлен")
    except ImportError:
        print("✗ lightrag-hku не установлен")
        print("  Установите: pip install lightrag-hku")
        return False

    return True

def load_config():
    """Загрузка конфигурации"""
    config_path = Path("lightrag_config.yaml")

    if not config_path.exists():
        print("✗ lightrag_config.yaml не найден")
        print("  Создаю конфигурацию по умолчанию...")
        create_default_config()
        return load_default_config()

    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)

    print("✓ Конфигурация загружена")
    return config

def load_default_config():
    """Конфигурация по умолчанию"""
    return {
        'embedding_model': 'text-embedding-3-small',
        'llm_model': 'gpt-4o-mini',
        'default_search_mode': 'hybrid',
        'top_k': 5,
        'working_dir': './lightrag_cache',
        'auto_index': True,
        'language': 'russian'
    }

def create_default_config():
    """Создание конфигурации по умолчанию"""
    config = """# LightRAG Configuration для LLM Wiki

# Модель для embeddings
embedding_model: "text-embedding-3-small"  # OpenAI
# embedding_model: "claude-3-haiku"        # Anthropic
# embedding_model: "nomic-embed-text"      # Ollama (локально)

# Модель для построения графа
llm_model: "gpt-4o-mini"                   # OpenAI
# llm_model: "claude-3-5-sonnet-20241022"  # Anthropic
# llm_model: "llama3.1"                    # Ollama (локально)

# Режим поиска по умолчанию
default_search_mode: "hybrid"  # low, high, hybrid

# Количество результатов
top_k: 5

# Директория кеша
working_dir: "./lightrag_cache"

# Автоиндексация при ingest
auto_index: true

# Язык
language: "russian"
"""

    with open("lightrag_config.yaml", 'w', encoding='utf-8') as f:
        f.write(config)

    print("✓ Создан lightrag_config.yaml")

def check_env():
    """Проверка переменных окружения"""
    env_path = Path(".env")

    if not env_path.exists():
        print("✗ .env файл не найден")
        print("  Создаю .env шаблон...")
        create_env_template()
        return False

    # Проверка наличия хотя бы одного API ключа
    from dotenv import load_dotenv
    load_dotenv()

    has_openai = os.getenv('OPENAI_API_KEY')
    has_anthropic = os.getenv('ANTHROPIC_API_KEY')
    has_ollama = os.getenv('OLLAMA_BASE_URL')

    if not (has_openai or has_anthropic or has_ollama):
        print("⚠ API ключи не настроены в .env")
        print("  Отредактируйте .env и добавьте хотя бы один ключ")
        return False

    if has_openai:
        print("✓ OpenAI API ключ найден")
    if has_anthropic:
        print("✓ Anthropic API ключ найден")
    if has_ollama:
        print("✓ Ollama URL найден")

    return True

def create_env_template():
    """Создание .env шаблона"""
    template = """# LightRAG API Keys

# OpenAI (рекомендуется для начала)
OPENAI_API_KEY=your_openai_key_here

# Anthropic (альтернатива)
# ANTHROPIC_API_KEY=your_anthropic_key_here

# Ollama (локально, бесплатно)
# OLLAMA_BASE_URL=http://localhost:11434
"""

    with open(".env", 'w', encoding='utf-8') as f:
        f.write(template)

    print("✓ Создан .env шаблон")

def create_working_dir(config):
    """Создание рабочей директории"""
    working_dir = Path(config['working_dir'])

    if working_dir.exists():
        print(f"✓ Директория {working_dir} уже существует")
        return True

    working_dir.mkdir(parents=True, exist_ok=True)
    print(f"✓ Создана директория {working_dir}")
    return True

def initialize_lightrag(config):
    """Инициализация LightRAG"""
    try:
        from lightrag import LightRAG
        from lightrag.llm import openai_complete_if_cache, openai_embedding

        print("\nИнициализация LightRAG...")

        rag = LightRAG(
            working_dir=config['working_dir'],
            llm_model_func=openai_complete_if_cache,
            embedding_func=openai_embedding
        )

        print("✓ LightRAG инициализирован")
        return True

    except Exception as e:
        print(f"✗ Ошибка инициализации: {e}")
        return False

def main():
    print("=" * 60)
    print("LightRAG Initialization для LLM Wiki")
    print("=" * 60)
    print()

    # Проверка зависимостей
    print("1. Проверка зависимостей...")
    if not check_dependencies():
        sys.exit(1)
    print()

    # Загрузка конфигурации
    print("2. Загрузка конфигурации...")
    config = load_config()
    print()

    # Проверка .env
    print("3. Проверка API ключей...")
    env_ok = check_env()
    print()

    # Создание рабочей директории
    print("4. Создание рабочей директории...")
    create_working_dir(config)
    print()

    # Инициализация LightRAG
    if env_ok:
        print("5. Инициализация LightRAG...")
        initialize_lightrag(config)
        print()
    else:
        print("5. Пропуск инициализации (нет API ключей)")
        print("   Отредактируйте .env и запустите снова")
        print()

    print("=" * 60)
    print("Инициализация завершена!")
    print()

    if env_ok:
        print("Следующие шаги:")
        print("1. Индексируйте вики: python scripts/lightrag_index.py --all")
        print("2. Попробуйте поиск: python scripts/lightrag_query.py 'ваш вопрос'")
    else:
        print("Следующие шаги:")
        print("1. Отредактируйте .env и добавьте API ключ")
        print("2. Запустите снова: python scripts/lightrag_init.py")

    print("=" * 60)

if __name__ == "__main__":
    main()
