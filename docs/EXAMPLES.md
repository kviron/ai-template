# Примеры использования LLM Wiki

Этот файл содержит примеры команд и сценариев работы с вики.

## Базовые операции

### Добавление первого источника

```
Пользователь: Я добавил статью о React Hooks в raw/articles/react-hooks-guide.md
Пользователь: ingest raw/articles/react-hooks-guide.md

LLM: [читает статью, обсуждает ключевые моменты]
LLM: [создаёт wiki/sources/2026-04-27-react-hooks-guide.md]
LLM: [создаёт wiki/entities/react.md]
LLM: [создаёт wiki/concepts/hooks-pattern.md]
LLM: [обновляет index.md и log.md]
```

### Запрос к базе знаний

```
Пользователь: query Когда использовать useEffect vs useLayoutEffect?

LLM: [читает index.md, находит релевантные страницы]
LLM: [читает wiki/entities/react.md, wiki/concepts/hooks-pattern.md]
LLM: [синтезирует ответ с цитатами]
LLM: Сохранить этот анализ как страницу в вики?

Пользователь: Да

LLM: [создаёт wiki/concepts/useeffect-vs-uselayouteffect.md]
```

### Сравнение технологий

```
Пользователь: compare React vs Vue vs Svelte

LLM: [ищет страницы по этим технологиям]
LLM: [создаёт wiki/comparisons/react-vue-svelte.md с таблицами]
LLM: [обновляет index.md]
```

### Проверка здоровья вики

```
Пользователь: lint

LLM: Проверяю вики...

Найдено:
- 2 противоречия между источниками о производительности React
- 5 orphan pages без входящих ссылок
- Концепция "Server Components" упоминается 8 раз, но нет отдельной страницы
- Устаревшее утверждение в wiki/entities/webpack.md (новый источник опровергает)

Рекомендации:
- Создать wiki/concepts/server-components.md
- Добавить ссылки на orphan pages
- Обновить webpack.md с учётом нового источника
- Разрешить противоречие о производительности

Хотите, чтобы я исправил эти проблемы?
```

## Продвинутые сценарии

### Углубление в тему

```
Пользователь: expand Server Components

LLM: [делает web search по "React Server Components"]
LLM: [находит 5 релевантных статей]
LLM: [предлагает добавить их в raw/]
LLM: [после подтверждения — скачивает и обрабатывает]
LLM: [создаёт wiki/concepts/server-components.md]
LLM: [обновляет связанные страницы]
```

### Обработка изображений

```
Пользователь: ingest raw/images/design-system-screenshot.png

LLM: [читает изображение]
LLM: Вижу скриншот дизайн-системы с компонентами: Button, Input, Card, Modal.
     Цветовая палитра: синий (#0066CC), серый (#F5F5F5), белый.
     Типографика: Inter для UI, возможно Roboto для контента.
     
     Что важно зафиксировать из этого скриншота?

Пользователь: Зафиксируй структуру компонентов и цветовую палитру

LLM: [создаёт wiki/sources/2026-04-27-design-system-screenshot.md]
LLM: [создаёт wiki/patterns/component-library-structure.md]
LLM: [создаёт wiki/entities/design-tokens.md с цветами]
```

### Обработка кода

```
Пользователь: ingest raw/code-examples/custom-hook-example.tsx

LLM: [читает код]
LLM: Это пример кастомного хука useLocalStorage.
     Паттерн: инкапсуляция логики работы с localStorage
     Использует: useState, useEffect
     Обрабатывает: сериализацию, ошибки, синхронизацию
     
LLM: [создаёт wiki/patterns/custom-hooks.md]
LLM: [обновляет wiki/entities/react.md]
LLM: [добавляет пример в wiki/concepts/hooks-pattern.md]
```

### Обновление существующей страницы

```
Пользователь: Я добавил новую статью о React 19, которая меняет понимание Suspense
Пользователь: ingest raw/articles/react-19-suspense.md

LLM: [читает статью]
LLM: Эта статья обновляет информацию о Suspense. Изменения:
     - Теперь работает на сервере (Server Components)
     - Новый API для streaming SSR
     - Изменилось поведение fallback
     
     Нужно обновить:
     - wiki/entities/react.md
     - wiki/concepts/suspense.md
     - wiki/patterns/data-fetching.md
     
     Обновить эти страницы?

Пользователь: Да

LLM: [обновляет страницы, добавляет заметки о том, что изменилось]
```

## Интеграция с рабочим процессом

### Ежедневное использование

```
# Утро: добавляю статьи, которые прочитал вчера
ingest raw/articles/article-1.md
ingest raw/articles/article-2.md

# День: работаю над проектом, задаю вопросы
query Как правильно структурировать React компоненты?
query Какие есть паттерны для state management?

# Вечер: проверяю здоровье вики
lint

# Раз в неделю: обновляю общий синтез
overview
```

### Подготовка к проекту

```
# Исследую технологии для нового проекта
expand Next.js App Router
expand Tailwind CSS
expand Prisma ORM

compare Next.js vs Remix vs Astro

# Создаю страницу с выводами
query Какой стек выбрать для e-commerce проекта?
[сохраняю ответ как wiki/comparisons/ecommerce-stack-choice.md]
```

### Обучение новой технологии

```
# Добавляю официальную документацию
ingest raw/articles/typescript-handbook.md

# Добавляю туториалы
ingest raw/articles/typescript-tutorial-1.md
ingest raw/articles/typescript-tutorial-2.md

# Задаю вопросы по мере изучения
query Что такое generics в TypeScript?
query Когда использовать type vs interface?
query Как типизировать React компоненты?

# Проверяю что усвоил
overview
```

## Советы

1. **Обрабатывайте источники по одному** — так проще контролировать качество
2. **Сохраняйте ценные ответы** — не теряйте синтез в истории чата
3. **Регулярно запускайте lint** — поддерживайте вики в здоровом состоянии
4. **Используйте теги** — они помогают находить связанные материалы
5. **Обновляйте overview** — это ваша карта знаний
6. **Не бойтесь удалять** — устаревшие страницы лучше удалить, чем хранить
7. **Связывайте всё** — чем больше перекрёстных ссылок, тем полезнее вики

## Частые вопросы

**Q: Нужно ли мне самому писать в вики?**  
A: Нет, LLM делает всю работу. Вы только добавляете источники и задаёте вопросы.

**Q: Что если источники противоречат друг другу?**  
A: LLM отметит противоречие на соответствующих страницах. Вы решаете, чему верить.

**Q: Можно ли использовать для командной работы?**  
A: Да, вики — это git-репозиторий. Можно коммитить, пушить, делать PR.

**Q: Как искать по большой вики?**  
A: На старте index.md достаточно. При росте добавьте qmd или используйте grep.

**Q: Нужен ли Obsidian?**  
A: Нет, это опция. Вики работает с любым markdown-редактором.
