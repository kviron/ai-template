#!/usr/bin/env python3
"""
LightRAG Query Script
Поиск по вики через LightRAG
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

def query_lightrag(rag, query, mode="hybrid", top_k=5):
    """Выполнение запроса"""
    try:
        result = rag.query(query, param={"mode": mode, "top_k": top_k})
        return result

    except Exception as e:
        print(f"✗ Ошибка запроса: {e}")
        return None

def format_result(result, verbose=False):
    """Форматирование результата"""
    if not result:
        return "Ничего не найдено."

    # LightRAG возвращает текстовый ответ
    output = []
    output.append("=" * 60)
    output.append("РЕЗУЛЬТАТ ПОИСКА")
    output.append("=" * 60)
    output.append("")
    output.append(result)
    output.append("")
    output.append("=" * 60)

    return "\n".join(output)

def main():
    parser = argparse.ArgumentParser(
        description="Поиск по вики через LightRAG"
    )

    parser.add_argument(
        'query',
        type=str,
        help='Поисковый запрос'
    )

    parser.add_argument(
        '--mode',
        type=str,
        choices=['low', 'high', 'hybrid'],
        default='hybrid',
        help='Режим поиска: low (entity-level), high (topic-level), hybrid (оба)'
    )

    parser.add_argument(
        '--top-k',
        type=int,
        default=5,
        help='Количество результатов (по умолчанию: 5)'
    )

    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Подробный вывод'
    )

    args = parser.parse_args()

    if args.verbose:
        print("=" * 60)
        print("LightRAG Query для LLM Wiki")
        print("=" * 60)
        print()
        print(f"Запрос: {args.query}")
        print(f"Режим: {args.mode}")
        print(f"Top-K: {args.top_k}")
        print()

    # Загрузка конфигурации
    config = load_config()

    # Инициализация LightRAG
    if args.verbose:
        print("Инициализация LightRAG...")

    rag = get_lightrag(config)

    if args.verbose:
        print("✓ LightRAG готов")
        print()
        print("Выполнение запроса...")

    # Выполнение запроса
    start_time = datetime.now()

    result = query_lightrag(
        rag,
        args.query,
        mode=args.mode,
        top_k=args.top_k
    )

    elapsed = (datetime.now() - start_time).total_seconds()

    # Вывод результата
    if args.verbose:
        print(f"✓ Запрос выполнен за {elapsed:.2f} секунд")
        print()

    print(format_result(result, verbose=args.verbose))

    if args.verbose:
        print()
        print(f"Время выполнения: {elapsed:.2f} секунд")

if __name__ == "__main__":
    main()
