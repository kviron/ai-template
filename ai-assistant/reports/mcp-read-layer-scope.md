# MCP-ready read layer: минимальный scope

## Цель

Определить компактный набор read-only операций, достаточный для повседневной работы агента с wiki без перегрузки контекста.

## MVP операции (5 штук)

1. `wiki_list_pages`
   - Вход: `category?` (`entities|concepts|sources|patterns|comparisons|tools`)
   - Выход: список страниц (path, title).

2. `wiki_get_page`
   - Вход: `path`
   - Выход: полный markdown страницы.

3. `wiki_get_backlinks`
   - Вход: `path`
   - Выход: список страниц, где есть ссылка на target.

4. `wiki_search`
   - Вход: `query`, `k?`, `scope?`
   - Выход: топ-k результатов (path, title, score, snippet).
   - Основа: `ai-assistant/scripts/search_adapter.py`.

5. `wiki_get_summary`
   - Вход: `path`
   - Выход: краткий структурированный summary (title, sections, key bullets).

## Не включаем в MVP

- write-операции (edit/create/delete);
- массовую переиндексацию;
- сложные graph traversal API.

## Контракты надежности

- Все операции read-only.
- Ошибки возвращаются в структурированном формате (`code`, `message`, `details`).
- Пути ограничены `ai-assistant/wiki/*`.

## Этап 2 (после MVP)

- `wiki_diff_versions` (если будет version manifest);
- `wiki_find_orphans`;
- `wiki_find_broken_links`.
