# LightRAG Integration для LLM Wiki

Опциональная интеграция векторного поиска с графом знаний для масштабирования вики.

## Что такое LightRAG

LightRAG — это RAG-система с графом знаний, которая:
- Автоматически строит связи между концепциями
- Использует двухуровневый поиск (entity + topic)
- Работает полностью локально
- Поддерживает incremental indexing

## Когда использовать

- **< 100 страниц**: не нужно, используйте `wiki/index.md`
- **100-500 страниц**: опционально, для улучшения поиска
- **500+ страниц**: рекомендуется, значительно улучшает качество поиска

## Установка

### 1. Установите зависимости

```bash
pip install lightrag-hku
pip install openai  # или anthropic для Claude
```

### 2. Настройте API ключи

Создайте `.env` файл в корне проекта:

```bash
# Для OpenAI
OPENAI_API_KEY=your_key_here

# Или для Claude (Anthropic)
ANTHROPIC_API_KEY=your_key_here

# Или для локальной модели (Ollama)
OLLAMA_BASE_URL=http://localhost:11434
```

### 3. Инициализируйте LightRAG

```bash
python scripts/lightrag_init.py
```

## Архитектура

```
template/
├── wiki/                      # Markdown вики (человекочитаемая)
│   ├── entities/
│   ├── concepts/
│   └── sources/
│
├── lightrag_cache/            # Граф знаний (машиночитаемый)
│   ├── graph_chunk_entity_relation.graphml
│   ├── entities.json
│   ├── relationships.json
│   └── embeddings/
│
└── scripts/
    ├── lightrag_init.py       # Инициализация
    ├── lightrag_index.py      # Индексация вики
    └── lightrag_query.py      # Поиск
```

## Использование

### Индексация всей вики

```bash
# Индексировать все страницы
python scripts/lightrag_index.py --all

# Индексировать конкретную категорию
python scripts/lightrag_index.py --category entities

# Индексировать конкретный файл
python scripts/lightrag_index.py --file wiki/entities/react.md
```

### Поиск

```bash
# Гибридный поиск (рекомендуется)
python scripts/lightrag_query.py "Когда использовать React hooks?" --mode hybrid

# Entity-level поиск (для конкретных технологий)
python scripts/lightrag_query.py "React" --mode low

# Topic-level поиск (для концепций)
python scripts/lightrag_query.py "component composition patterns" --mode high
```

### Интеграция с LLM агентами

LLM агенты автоматически используют LightRAG если он настроен:

```
Пользователь: query Когда использовать React hooks?

LLM: [проверяет наличие lightrag_cache/]
     [если есть — использует LightRAG для поиска]
     [если нет — использует wiki/index.md]
     [синтезирует ответ с цитатами]
```

## Workflow с LightRAG

### 1. Ingest с автоиндексацией

```
Пользователь: ingest raw/articles/react-hooks.md

LLM: 
1. Читает статью
2. Создаёт wiki/sources/2026-04-27-react-hooks.md
3. Обновляет wiki/entities/react.md
4. Обновляет wiki/index.md и log.md
5. [НОВОЕ] Индексирует новые/изменённые страницы в LightRAG
```

### 2. Query с векторным поиском

```
Пользователь: query Какие есть паттерны для state management?

LLM:
1. [НОВОЕ] Использует LightRAG для поиска релевантных страниц
2. Читает найденные страницы
3. Синтезирует ответ с цитатами
4. Предлагает сохранить как новую страницу
```

### 3. Lint с проверкой графа

```
Пользователь: lint

LLM:
1. Проверяет противоречия в wiki/
2. [НОВОЕ] Анализирует граф знаний в LightRAG
3. Находит слабо связанные концепции
4. Предлагает новые связи
```

## Конфигурация

### lightrag_config.yaml

```yaml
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
```

## Производительность

### Индексация

- **Первая индексация** (100 страниц): ~5-10 минут
- **Incremental update** (1 страница): ~5-10 секунд
- **Размер кеша**: ~50-100 MB на 100 страниц

### Поиск

- **Векторный поиск**: ~100-200ms
- **Граф traversal**: ~50-100ms
- **LLM re-ranking**: ~500-1000ms
- **Итого**: ~1-2 секунды на запрос

## Локальные модели (без API)

Можно использовать полностью локально через Ollama:

```bash
# Установите Ollama
# https://ollama.ai

# Скачайте модели
ollama pull llama3.1
ollama pull nomic-embed-text

# Обновите .env
OLLAMA_BASE_URL=http://localhost:11434
```

Обновите `lightrag_config.yaml`:

```yaml
embedding_model: "nomic-embed-text"
llm_model: "llama3.1"
```

## Troubleshooting

### LightRAG не находит документы

```bash
# Переиндексируйте вики
python scripts/lightrag_index.py --all --force
```

### Медленный поиск

```bash
# Используйте более быстрые модели
# В lightrag_config.yaml:
llm_model: "gpt-4o-mini"  # вместо gpt-4
```

### Ошибки API

```bash
# Проверьте .env файл
cat .env

# Проверьте баланс API
# OpenAI: https://platform.openai.com/usage
# Anthropic: https://console.anthropic.com/settings/usage
```

### Большой размер кеша

```bash
# Очистите старые embeddings
python scripts/lightrag_cleanup.py --older-than 30d
```

## Миграция с простого поиска

Если вы уже используете вики без LightRAG:

```bash
# 1. Установите LightRAG
pip install lightrag-hku

# 2. Настройте конфигурацию
cp lightrag_config.example.yaml lightrag_config.yaml
# Отредактируйте lightrag_config.yaml

# 3. Индексируйте существующую вики
python scripts/lightrag_index.py --all

# 4. Готово! LLM агенты автоматически начнут использовать LightRAG
```

## Отключение LightRAG

Если хотите временно отключить:

```bash
# Переименуйте директорию кеша
mv lightrag_cache lightrag_cache.disabled

# LLM агенты вернутся к простому поиску через wiki/index.md
```

Чтобы включить обратно:

```bash
mv lightrag_cache.disabled lightrag_cache
```

## Сравнение: с LightRAG vs без

### Без LightRAG (wiki/index.md)

```
Query: "Когда использовать React hooks?"

1. Читает wiki/index.md
2. Находит страницы по ключевым словам "react", "hooks"
3. Читает 3-5 страниц
4. Синтезирует ответ

Время: ~5-10 секунд
Качество: хорошее для простых запросов
```

### С LightRAG

```
Query: "Когда использовать React hooks?"

1. Векторный поиск по embeddings
2. Граф traversal по связям
3. Находит релевантные страницы (включая неочевидные связи)
4. Читает топ-5 самых релевантных
5. Синтезирует ответ

Время: ~2-3 секунды
Качество: отличное, находит неочевидные связи
```

### Пример улучшения

**Запрос**: "Как оптимизировать производительность в React?"

**Без LightRAG**: находит страницы с ключевыми словами "react", "performance", "optimization"

**С LightRAG**: дополнительно находит:
- Связанные концепции: memoization, virtualization, code splitting
- Связанные инструменты: React DevTools, Lighthouse
- Связанные паттерны: lazy loading, suspense
- Противоречия: разные подходы к оптимизации

## Стоимость

### OpenAI API

- **Embeddings** (text-embedding-3-small): ~$0.02 за 1M токенов
- **LLM** (gpt-4o-mini): ~$0.15 за 1M токенов

**Примерная стоимость**:
- Индексация 100 страниц: ~$0.10-0.20
- 1000 запросов: ~$0.50-1.00

### Anthropic API

- **Embeddings**: используйте OpenAI или локальные
- **LLM** (Claude 3.5 Haiku): ~$0.80 за 1M токенов

### Локально (Ollama)

- **Бесплатно**, но требует:
  - GPU с 8GB+ VRAM (рекомендуется)
  - Или CPU с 16GB+ RAM (медленнее)

## Следующие шаги

1. Установите зависимости: `pip install lightrag-hku`
2. Настройте API ключи в `.env`
3. Инициализируйте: `python scripts/lightrag_init.py`
4. Индексируйте вики: `python scripts/lightrag_index.py --all`
5. Начните использовать: `query [ваш вопрос]`

LLM агенты автоматически начнут использовать LightRAG для улучшения качества поиска!
