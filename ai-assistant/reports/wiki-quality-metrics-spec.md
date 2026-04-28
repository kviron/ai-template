# Спецификация: метрики качества wiki

## Цель

Сделать качество вики измеримым и воспроизводимым между запусками и платформами.

## Объект оценки

Каталог `ai-assistant/wiki/`:
- страницы контента (`entities`, `concepts`, `sources`, `patterns`, `comparisons`, `tools`);
- служебные файлы (`index.md`, `log.md`, `overview.md`).

## Минимальный набор метрик (MVP)

1. `total_pages` — число страниц в контентных каталогах.
2. `orphan_pages` — страницы без входящих wikilinks.
3. `broken_wikilinks` — ссылки `[[...]]`, не резолвящиеся в существующие страницы.
4. `missing_frontmatter` — страницы без обязательного frontmatter.
5. `missing_required_fields` — отсутствуют `type`, `date|first_seen`, `tags`.
6. `stale_claim_candidates` — страницы с пометками/сигналами устаревания (по эвристике тегов/секций).
7. `index_coverage` — доля страниц, присутствующих в `wiki/index.md`.

## Формат отчета

Путь: `ai-assistant/reports/lint-YYYY-MM-DD.md`

Структура:

```markdown
# Wiki Lint Report: YYYY-MM-DD

## Summary
- total_pages: N
- orphan_pages: N
- broken_wikilinks: N
- missing_frontmatter: N
- missing_required_fields: N
- stale_claim_candidates: N
- index_coverage: XX.X%

## Findings
- [severity] path -> issue

## Suggested fixes
- ...
```

## Severity policy

- `high`: broken links, missing frontmatter, critical coverage drops.
- `medium`: orphan pages, missing fields.
- `low`: stale candidates, style-level inconsistencies.

## Acceptance criteria (MVP)

- `broken_wikilinks == 0`
- `missing_frontmatter == 0`
- `index_coverage >= 95%`

## Запуск (план)

На текущем этапе допускается ручной запуск линта и формирование отчета.  
Дальше — автоматизация через отдельный скрипт в `ai-assistant/scripts/`.
