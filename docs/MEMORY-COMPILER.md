# Claude Memory Compiler Integration

Автоматическое сохранение и компиляция ваших разговоров с Claude в структурированную базу знаний.

## Что это

Интеграция с [claude-memory-compiler](https://github.com/coleam00/claude-memory-compiler) — система, которая:
- **Автоматически сохраняет** ваши разговоры с Claude Code
- **Извлекает знания** (решения, уроки, паттерны, gotchas)
- **Компилирует** в структурированные статьи
- **Инжектирует** обратно в будущие сессии

Адаптировано из архитектуры [Karpathy's LLM Knowledge Base](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).

## Архитектура

```
Разговор → SessionEnd/PreCompact хуки → flush.py извлекает знания
    ↓
daily/YYYY-MM-DD.md → compile.py → knowledge/concepts/, connections/, qa/
    ↓
SessionStart хук инжектирует index → следующая сессия → цикл повторяется
```

### Три слоя

**1. daily/** — логи разговоров (неизменяемые)
```
daily/
├── 2026-04-27.md
├── 2026-04-28.md
└── ...
```

**2. knowledge/** — скомпилированная база знаний (управляется LLM)
```
knowledge/
├── index.md              # Каталог всех статей
├── log.md                # Хронология компиляций
├── concepts/             # Атомарные концепции
├── connections/          # Связи между концепциями
└── qa/                   # Сохранённые ответы на вопросы
```

**3. Хуки** — автоматизация
```
hooks/
├── session-start.py      # Инжектирует index в начале сессии
├── session-end.py        # Сохраняет разговор в конце
└── pre-compact.py        # Сохраняет перед сжатием контекста
```

## Как это работает

### 1. Во время разговора
- Вы работаете с Claude Code как обычно
- Хуки работают в фоне (вы их не видите)

### 2. В конце сессии
- **SessionEnd хук** запускает `flush.py`
- Claude Agent SDK анализирует разговор
- Извлекает: решения, уроки, паттерны, gotchas
- Добавляет в `daily/YYYY-MM-DD.md`

### 3. После 6 PM
- Автоматически запускается `compile.py`
- Компилирует дневные логи в статьи
- Обновляет `knowledge/index.md`
- Создаёт перекрёстные ссылки

### 4. В следующей сессии
- **SessionStart хук** инжектирует `knowledge/index.md`
- Claude видит всю вашу базу знаний
- Может ссылаться на прошлые решения

## Установка

Уже установлено! Хуки активируются автоматически при следующем запуске Claude Code.

### Проверка установки

```bash
# Проверить зависимости
uv sync

# Проверить хуки
cat .claude/settings.json
```

## Использование

### Автоматический режим (рекомендуется)

Просто работайте с Claude Code. Всё происходит автоматически:
- Разговоры сохраняются в `daily/`
- После 6 PM компилируются в `knowledge/`
- В следующей сессии Claude видит всю базу

### Ручные команды

```bash
# Скомпилировать новые логи
uv run python scripts/compile.py

# Задать вопрос базе знаний
uv run python scripts/query.py "ваш вопрос"

# Задать вопрос и сохранить ответ обратно
uv run python scripts/query.py "вопрос" --file-back

# Проверить здоровье базы
uv run python scripts/lint.py

# Только структурные проверки (бесплатно)
uv run python scripts/lint.py --structural-only
```

## Форматы файлов

### Daily Log (daily/YYYY-MM-DD.md)

```markdown
# Daily Log: 2026-04-27

## Sessions

### Session (14:30) - Настройка LLM Wiki

**Context:** Пользователь настраивал шаблон LLM Wiki с интеграцией LightRAG.

**Key Exchanges:**
- Обсудили разницу между LLM Wiki и MemPalace
- Решили добавить claude-memory-compiler для автосохранения

**Decisions Made:**
- Использовать хуки Claude Code для автоматического сохранения
- Интегрировать с существующей структурой wiki/

**Lessons Learned:**
- LLM Wiki лучше для структурированных знаний
- MemPalace лучше для памяти AI-агента
- Можно использовать оба вместе

**Action Items:**
- [ ] Протестировать хуки в следующей сессии
- [ ] Настроить автокомпиляцию после 6 PM
```

### Concept Article (knowledge/concepts/название.md)

```markdown
---
title: LightRAG Integration
tags: [vector-search, knowledge-graph, rag]
created: 2026-04-27
updated: 2026-04-27
sources: [daily/2026-04-27.md]
---

# LightRAG Integration

## Что это

LightRAG — векторный поиск с графом знаний для масштабирования вики.

## Когда использовать

- Вики > 500 страниц
- Нужен качественный поиск
- Важны связи между концепциями

## Как работает

1. Индексация: `python scripts/lightrag_index.py --all`
2. Поиск: векторы + граф traversal
3. Результат: топ-5 релевантных страниц

## Связанные концепции

- [[vector-search-comparison]] — сравнение решений
- [[wiki-architecture]] — общая архитектура

## Источники

- daily/2026-04-27.md (Session 14:30)
```

### Connection Article (knowledge/connections/название.md)

```markdown
---
title: LLM Wiki + Memory Compiler
tags: [integration, automation]
concepts: [llm-wiki, memory-compiler]
created: 2026-04-27
sources: [daily/2026-04-27.md]
---

# LLM Wiki + Memory Compiler

## Связь

LLM Wiki структурирует внешние источники, Memory Compiler сохраняет разговоры.

## Как они дополняют друг друга

**LLM Wiki:**
- Статьи, книги, документы → структурированная вики
- Человекочитаемый Markdown + Obsidian

**Memory Compiler:**
- Разговоры с Claude → дневные логи → концепции
- Автоматическое извлечение знаний

**Вместе:**
- Wiki для внешних знаний
- Memory для внутренних решений
- Obsidian для визуализации всего

## Источники

- daily/2026-04-27.md
```

## Интеграция с LLM Wiki

Memory Compiler отлично дополняет LLM Wiki:

### Разделение ответственности

```
LLM Wiki (wiki/)
├── Внешние источники (статьи, книги)
├── Структурированные знания
└── Ручное курирование

Memory Compiler (daily/ + knowledge/)
├── Разговоры с Claude
├── Автоматическое извлечение
└── Решения и уроки
```

### Общая визуализация в Obsidian

Откройте весь проект в Obsidian:
- `wiki/` — ваша структурированная база
- `knowledge/` — скомпилированные разговоры
- `daily/` — сырые логи
- Graph View показывает связи между всем

### Workflow

```
1. Читаете статью → добавляете в raw/
2. ingest → создаётся wiki/entities/react.md

3. Работаете с Claude → обсуждаете React
4. SessionEnd → сохраняется в daily/2026-04-27.md

5. После 6 PM → compile.py
6. Создаётся knowledge/concepts/react-patterns.md

7. В Obsidian видите:
   - wiki/entities/react.md (из статьи)
   - knowledge/concepts/react-patterns.md (из разговора)
   - Связи между ними
```

## Почему нет RAG?

Insight от Karpathy: на персональном масштабе (50-500 статей) LLM, читающий структурированный `index.md`, работает лучше векторного поиска.

**Причины:**
- LLM понимает что вы реально спрашиваете
- Cosine similarity просто находит похожие слова
- RAG нужен при ~2000+ статей (когда index не влезает в контекст)

## Стоимость

**Бесплатно!** Использует Claude Agent SDK, который покрывается вашей подпиской Claude (Max, Team, Enterprise). Не требует отдельных API кредитов.

## Конфигурация хуков

Хуки настроены в `.claude/settings.json`:

```json
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "uv run python hooks/session-start.py",
            "timeout": 15
          }
        ]
      }
    ],
    "SessionEnd": [...],
    "PreCompact": [...]
  }
}
```

## Troubleshooting

### Хуки не работают

```bash
# Проверьте settings.json
cat .claude/settings.json

# Проверьте зависимости
uv sync

# Проверьте права на выполнение
ls -la hooks/
```

### Компиляция не запускается

```bash
# Запустите вручную
uv run python scripts/compile.py

# Проверьте логи
cat knowledge/log.md
```

### Ошибки в хуках

Хуки пишут в stderr, который виден в Claude Code. Проверьте вывод при запуске сессии.

## Отключение

Если хотите временно отключить:

```bash
# Переименуйте settings.json
mv .claude/settings.json .claude/settings.json.disabled
```

Чтобы включить обратно:

```bash
mv .claude/settings.json.disabled .claude/settings.json
```

## Следующие шаги

1. **Работайте с Claude** — хуки активируются автоматически
2. **Проверьте daily/** — после первой сессии появится лог
3. **Дождитесь 6 PM** — автокомпиляция создаст knowledge/
4. **Откройте в Obsidian** — визуализируйте всё вместе

Хуки установлены и готовы к работе!
