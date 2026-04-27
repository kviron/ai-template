# Настройка Obsidian для LLM Wiki

## Первоначальная настройка

### 1. Открыть vault
- Запустите Obsidian
- "Open folder as vault"
- Выберите директорию с вашей вики

### 2. Базовые настройки (Settings → Files and links)
- **Default location for new attachments**: `raw/assets`
- **Use [[Wikilinks]]**: включено
- **Automatically update internal links**: включено

### 3. Рекомендуемые плагины

#### Обязательные
- **Obsidian Web Clipper** (браузерное расширение)
  - Установите из Chrome Web Store / Firefox Add-ons
  - Настройте сохранение в `raw/articles/`
  - Включите автозагрузку изображений

#### Полезные
- **Dataview** — запросы по frontmatter
- **Graph Analysis** — визуализация связей (встроен)
- **Excalidraw** — диаграммы и скетчи
- **Kanban** — для трекинга задач (опционально)
- **Templater** — шаблоны для быстрого создания страниц

### 4. Горячие клавиши (Settings → Hotkeys)

Рекомендуемые:
- **Download attachments for current file**: `Ctrl+Shift+D`
- **Open graph view**: `Ctrl+G`
- **Quick switcher**: `Ctrl+O` (по умолчанию)
- **Search in all files**: `Ctrl+Shift+F` (по умолчанию)

## Рабочий процесс

### Добавление статьи из браузера

1. Читаете статью в браузере
2. Нажимаете кнопку Web Clipper
3. Статья сохраняется в `raw/articles/`
4. Нажимаете `Ctrl+Shift+D` для загрузки изображений
5. В Claude Code: `ingest raw/articles/название-статьи.md`

### Просмотр вики

1. **Graph View** (`Ctrl+G`) — визуализация всех связей
2. **Backlinks panel** — кто ссылается на текущую страницу
3. **Outline** — структура текущего документа
4. **Quick switcher** (`Ctrl+O`) — быстрый переход между страницами

### Навигация

- Кликайте по `[[ссылкам]]` для перехода
- `Alt+←` / `Alt+→` — назад/вперёд
- Hover над ссылкой — превью страницы
- `Ctrl+Click` — открыть в новой панели

## Полезные фичи Obsidian

### Graph View
- Показывает все связи между страницами
- Цветовая кодировка по папкам
- Фильтры по тегам и путям
- Помогает найти orphan pages и кластеры знаний

### Dataview (если установлен)

Создайте страницу `wiki/queries.md` с запросами:

```dataview
TABLE source_count, tags
FROM "wiki/entities"
SORT source_count DESC
```

```dataview
LIST
FROM "wiki/sources"
WHERE date >= date(today) - dur(7 days)
SORT date DESC
```

### Шаблоны

Создайте `templates/` директорию с шаблонами для быстрого создания страниц:
- `entity-template.md`
- `concept-template.md`
- `source-template.md`

## Два режима работы

### Режим 1: Obsidian для чтения, Claude для записи
- Obsidian открыт на втором мониторе
- Claude Code обрабатывает источники и обновляет вики
- Вы видите изменения в реальном времени в Obsidian
- Используете Graph View для навигации

### Режим 2: Obsidian для заметок, Claude для структурирования
- Быстро набрасываете заметки в Obsidian
- Сохраняете в `raw/articles/`
- Claude структурирует и интегрирует в вики

## Советы

1. **Держите Obsidian открытым** во время работы с Claude — видите изменения сразу
2. **Используйте Graph View** для понимания структуры знаний
3. **Создавайте MOC (Map of Content)** страницы для больших тем
4. **Используйте теги** для группировки (#react, #design, #architecture)
5. **Настройте темы** (Settings → Appearance) под свой вкус
6. **Включите Vim mode** если привыкли (Settings → Editor)

## Интеграция с Claude Code

### Типичный workflow:

```
[Obsidian] Сохраняете статью через Web Clipper
           ↓
[Claude]   ingest raw/articles/статья.md
           ↓
[Claude]   Создаёт/обновляет страницы в wiki/
           ↓
[Obsidian] Видите новые страницы и связи в Graph View
           ↓
[Obsidian] Читаете, переходите по ссылкам
           ↓
[Claude]   query Ваш вопрос по материалу
           ↓
[Claude]   Сохраняет ответ как новую страницу
           ↓
[Obsidian] Видите обновлённую вики
```

## Мобильное приложение

Obsidian есть на iOS и Android:
- Синхронизация через Obsidian Sync (платно) или Git
- Можете читать вики на телефоне
- Добавлять быстрые заметки в `raw/`

## Альтернативы Obsidian

Если Obsidian не подходит:
- **VS Code** с расширениями Markdown Preview Enhanced, Foam
- **Logseq** — похож на Obsidian, но с outliner-подходом
- **Любой markdown-редактор** — вики работает везде

---

**Obsidian настроен!** Откройте vault и начните работать.
