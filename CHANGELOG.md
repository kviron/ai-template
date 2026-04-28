# Changelog

Все значимые изменения шаблона фиксируются в этом файле.

Формат основан на Keep a Changelog.

## [Unreleased]

### Added
- Документы по сравнению с MemPalace и плану улучшений:
  - `ai-assistant/reports/mempalace-gap-analysis.md`
  - `ai-assistant/reports/wiki-quality-metrics-spec.md`
  - `ai-assistant/reports/search-abstraction-design.md`
  - `ai-assistant/reports/idempotent-ingest-spec.md`
  - `ai-assistant/reports/mcp-read-layer-scope.md`
- `ai-assistant/scripts/search_adapter.py` (MVP search contract + fallback).
- `ai-assistant/.env.example`.
- `ai-assistant/hooks/pre-compact.py`.
- `ai-assistant/hooks/session-end.py`.
- `requirements.txt` для совместимого bootstrap.

### Changed
- Обновлены `init.sh` и `init.bat` для более надежной установки через `python -m pip`.
- Упрощена и актуализирована документация в `docs/`.
- Обновлены ссылки и структура docs в корневом `README.md`.

### Removed
- Удалены нецелевые файлы из `docs/`:
  - `EXAMPLES.md`
  - `STRUCTURE.md`
  - `COMPARISON-MEMPALACE.md`
