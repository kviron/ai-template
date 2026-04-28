# Gap-анализ: LLM Wiki Template vs MemPalace

Дата: 2026-04-28  
Источник сравнения: `MemPalace/mempalace` (`develop`)

## Резюме

Текущий шаблон уже силен в области структуры знаний (`raw -> wiki -> schema`), но уступает MemPalace в операционной зрелости: воспроизводимых метриках, контракте поиска, protocol-level ingest и формальной поверхности интеграций.

## Сильные стороны текущего шаблона

- Четкая схема работы через `AGENTS.md`.
- Практичная структура `ai-assistant/*`.
- Простая интеграция с Obsidian.
- Поддержка нескольких агентов через единый источник правил.

## Что у MemPalace лучше (и применимо к нам)

1. Репродуцируемость качества (benchmarks + committed results).
2. Ясный security-контур и официальные источники.
3. Понятный контракт retrieval-слоя (pluggable backend mindset).
4. Более строгие операционные документы (`CHANGELOG`, `SECURITY`, release notes).
5. Idempotent/resume-safe обработка данных.

## Gap-матрица

| Область | Сейчас | Целевое состояние |
|---|---|---|
| Quality metrics | ad-hoc lint-отчеты | фиксированный набор метрик + формат отчетов |
| Search contract | implicit через документы | явный `search(query, k, scope)` + fallback |
| Ingest protocol | без source-id контракта | идемпотентный ingest с canonical source id |
| Security posture | базовая гигиена | security note + официальные источники |
| Release discipline | отсутствует changelog | версионирование изменений шаблона |
| MCP read surface | не формализована | минимальный список read-операций |

## Решения, принятые для проекта

- Не копировать verbatim-memory модель MemPalace.
- Усиливать инфраструктуру и reproducibility, сохраняя ядро LLM Wiki.
- Делать улучшения без ломки `ai-assistant/*` и без cloud lock-in.
