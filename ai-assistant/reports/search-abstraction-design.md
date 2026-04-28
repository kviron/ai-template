# Дизайн: абстракция поиска и fallback

## Цель

Ввести стабильный контракт поиска, чтобы подключать разные механизмы (index-only, LightRAG, future MCP backend) без изменений бизнес-логики.

## Контракт

```python
search(query: str, k: int = 5, scope: str | None = None) -> list[SearchResult]
```

Где `SearchResult`:
- `path`: путь к странице;
- `title`: заголовок;
- `score`: относительная оценка релевантности;
- `snippet`: короткий фрагмент.

## Backend-стратегия

1. `markdown_index` (по умолчанию, всегда доступен).
2. `lightrag` (если обнаружена рабочая конфигурация и runtime).
3. `custom` (будущие адаптеры).

## Fallback-правила

1. Если выбранный backend недоступен/падает -> fallback на `markdown_index`.
2. Если `scope` задан, фильтрация результатов по префиксу пути.
3. Если после фильтра пусто -> повторный поиск без `scope`, но с пометкой в логе.

## Логирование

- `search.backend.used`
- `search.backend.fallback`
- `search.query`
- `search.result_count`

Формат логов: строка в `ai-assistant/wiki/log.md` или отдельный runtime лог (следующий этап).

## Нефункциональные требования

- Кроссплатформенность (Windows/macOS/Linux).
- Без обязательных внешних API для базового режима.
- Детерминированное поведение в `markdown_index` режиме.
