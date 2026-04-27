#!/usr/bin/env python3
"""
LightRAG Indexing Script
Индексирует страницы вики в LightRAG
"""

import os
import sys
import argparse
from pathlib import Path
import yaml
from datetime import datetime

def load_config():
    """Загрузка конфигурации"""
    config_path = Path("lightrag_config.yaml")

    if not config_path.exists():
        print("✗ lightrag_config.yaml не найден")
        print("  Запустите: python scripts/lightrag_init.py")
        sys.exit(1)

    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def get_lightrag(config):
    """Получение экземпляра LightRAG"""
    try:
        from lightrag import LightRAG
        from lightrag.llm import openai_complete_if_cache, openai_embedding
        from dotenv import load_dotenv

        load_dotenv()

        rag = LightRAG(
            working_dir=config['working_dir'],
            llm_model_func=openai_complete_if_cache,
            embedding_func=openai_embedding
        )

        return rag

    except Exception as e:
        print(f"✗ Ошибка инициализации LightRAG: {e}")
        sys.exit(1)

def read_markdown_file(file_path):
    """Чтение markdown файла"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return content
    except Exception as e:
        print(f"✗ Ошибка чтения {file_path}: {e}")
        return None

def index_file(rag, file_path, verbose=False):
    """Индексация одного файла"""
    if verbose:
        print(f"  Индексирую: {file_path}")

    content = read_markdown_file(file_path)
    if not content:
        return False

    try:
        # Добавляем метаданные в начало документа
        metadata = f"[Файл: {file_path}]\n\n"
        full_content = metadata + content

        rag.insert(full_content)

        if verbose:
            print(f"  ✓ Проиндексирован: {file_path}")

        return True

    except Exception as e:
        print(f"  ✗ Ошибка индексации {file_path}: {e}")
        return False

def index_directory(rag, directory, recursive=True, verbose=False):
    """Индексация директории"""
    directory = Path(directory)

    if not directory.exists():
        print(f"✗ Директория не найдена: {directory}")
        return 0

    pattern = "**/*.md" if recursive else "*.md"
    files = list(directory.glob(pattern))

    if not files:
        print(f"⚠ Нет .md файлов в {directory}")
        return 0

    print(f"Найдено {len(files)} файлов в {directory}")

    indexed = 0
    for file_path in files:
        # Пропускаем служебные файлы
        if file_path.name in ['index.md', 'log.md', 'overview.md']:
            if verbose:
                print(f"  Пропуск служебного файла: {file_path}")
            continue

        if index_file(rag, file_path, verbose):
            indexed += 1

    return indexed

def index_all(rag, verbose=False):
    """Индексация всей вики"""
    wiki_dir = Path("wiki")

    if not wiki_dir.exists():
        print("✗ Директория wiki/ не найдена")
        return 0

    categories = [
        "entities",
        "concepts",
        "sources",
        "patterns",
        "comparisons",
        "tools"
    ]

    total_indexed = 0

    for category in categories:
        category_dir = wiki_dir / category
        if category_dir.exists():
            print(f"\n📁 Категория: {category}")
            indexed = index_directory(rag, category_dir, recursive=False, verbose=verbose)
            total_indexed += indexed
            print(f"  ✓ Проиндексировано: {indexed} файлов")

    return total_indexed

def main():
    parser = argparse.ArgumentParser(
        description="Индексация вики в LightRAG"
    )

    parser.add_argument(
        '--all',
        action='store_true',
        help='Индексировать всю вики'
    )

    parser.add_argument(
        '--category',
        type=str,
        help='Индексировать конкретную категорию (entities, concepts, etc.)'
    )

    parser.add_argument(
        '--file',
        type=str,
        help='Индексировать конкретный файл'
    )

    parser.add_argument(
        '--force',
        action='store_true',
        help='Переиндексировать даже если уже проиндексировано'
    )

    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Подробный вывод'
    )

    args = parser.parse_args()

    # Проверка аргументов
    if not (args.all or args.category or args.file):
        parser.print_help()
        print("\nПримеры использования:")
        print("  python scripts/lightrag_index.py --all")
        print("  python scripts/lightrag_index.py --category entities")
        print("  python scripts/lightrag_index.py --file wiki/entities/react.md")
        sys.exit(1)

    print("=" * 60)
    print("LightRAG Indexing для LLM Wiki")
    print("=" * 60)
    print()

    # Загрузка конфигурации
    config = load_config()

    # Инициализация LightRAG
    print("Инициализация LightRAG...")
    rag = get_lightrag(config)
    print("✓ LightRAG готов")
    print()

    # Индексация
    start_time = datetime.now()
    total_indexed = 0

    if args.all:
        print("Индексация всей вики...")
        total_indexed = index_all(rag, verbose=args.verbose)

    elif args.category:
        category_dir = Path("wiki") / args.category
        print(f"Индексация категории: {args.category}")
        total_indexed = index_directory(rag, category_dir, recursive=False, verbose=args.verbose)

    elif args.file:
        file_path = Path(args.file)
        print(f"Индексация файла: {file_path}")
        if index_file(rag, file_path, verbose=True):
            total_indexed = 1

    # Итоги
    elapsed = (datetime.now() - start_time).total_seconds()

    print()
    print("=" * 60)
    print(f"Индексация завершена!")
    print(f"  Проиндексировано: {total_indexed} файлов")
    print(f"  Время: {elapsed:.1f} секунд")
    print("=" * 60)
    print()
    print("Теперь можете использовать поиск:")
    print("  python scripts/lightrag_query.py 'ваш вопрос'")
    print()

if __name__ == "__main__":
    main()
