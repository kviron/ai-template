# Спецификация: идемпотентный ingest и журналирование

## Цель

Гарантировать, что повторная обработка одного и того же источника не создает дубли и не ломает связность wiki.

## Canonical Source ID

Формула:

`source_id = sha256(normalized_path + file_hash + source_type)`

Где:
- `normalized_path` — путь в POSIX-форме относительно репозитория;
- `file_hash` — SHA-256 содержимого исходника;
- `source_type` — article/paper/image/code/design.

## Правила ingest

1. До обработки вычислить `source_id`.
2. Проверить наличие `source_id` в реестре ingest.
3. Если есть и `file_hash` совпадает -> `skip` (идемпотентный повтор).
4. Если есть, но hash изменился -> `update` (ревизия существующего source-page).
5. Если нет -> `create` (новый ingest).

## Реестр ingest

Рекомендуемый путь:
- `ai-assistant/knowledge/ingest-registry.json`

Минимальная запись:

```json
{
  "source_id": "sha256...",
  "raw_path": "ai-assistant/raw/articles/example.md",
  "file_hash": "sha256...",
  "source_page": "ai-assistant/wiki/sources/2026-04-28-example.md",
  "last_action": "create|update|skip",
  "updated_at": "2026-04-28T16:00:00+03:00"
}
```

## Формат журналирования операций

Путь: `ai-assistant/wiki/log.md`

Машиночитаемый блок:

```markdown
## [YYYY-MM-DD] ingest | Title
- action: create|update|skip
- source_id: sha256...
- raw_path: ai-assistant/raw/...
- source_page: ai-assistant/wiki/sources/...
- affected_pages: N
```

## Инварианты

- На один `source_id` — одна активная source-page.
- `skip` не меняет контент wiki.
- `update` всегда фиксирует изменения в `log.md`.
- Любая операция ingest оставляет трассируемый след.
