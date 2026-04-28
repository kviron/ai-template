# README (docs)

Практическая документация по работе с проектом `LLM Wiki Template`.

## Быстрый старт

1. Запустите инициализацию:
   - Linux/macOS: `./init.sh`
   - Windows: `init.bat`
2. Откройте репозиторий как vault в Obsidian.
3. Откройте репозиторий в вашем LLM-агенте.
4. Добавьте первый источник в `ai-assistant/raw/articles/`.
5. Запустите команду вида: `ingest ai-assistant/raw/articles/your-file.md`.

## Рабочая структура

- `ai-assistant/raw/` — исходные материалы (неизменяемые).
- `ai-assistant/wiki/` — база знаний (управляется LLM).
- `ai-assistant/daily/` — дневные логи сессий.
- `ai-assistant/knowledge/` — скомпилированные знания/выжимки.
- `AGENTS.md` — основная схема поведения агента.

## Базовые команды

- `ingest [путь]` — обработка нового источника.
- `query [вопрос]` — поиск и ответ по вики.
- `lint` — проверка консистентности вики.
- `expand [тема]` — углубление темы.
- `compare [A] vs [B]` — сравнительный анализ.

## Поддержка агентов

- Claude Code: `CLAUDE.md`
- Cursor: `.cursorrules`
- Windsurf: `.windsurfrules`
- Aider: `.aider.conf.yml`
- Базовая схема для всех: `AGENTS.md`

## Что важно поддерживать

- Всегда использовать пути через `ai-assistant/...`.
- Держать `ai-assistant/wiki/index.md` и `ai-assistant/wiki/log.md` в актуальном состоянии.
- Не хранить секреты в репозитории (`ai-assistant/.env` в `.gitignore`).

## Смежные гайды

- [INDEX.md](INDEX.md) — навигация по документации.
- [OBSIDIAN.md](OBSIDIAN.md) — работа с Obsidian.
- [MULTI-AGENT.md](MULTI-AGENT.md) — работа с разными агентами.
- [MEMORY-COMPILER.md](MEMORY-COMPILER.md) — текущий memory-контур.
- [LIGHTRAG.md](LIGHTRAG.md) — опциональная интеграция поиска.
