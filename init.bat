@echo off
chcp 65001 >nul
REM Скрипт инициализации LLM Wiki Template для Windows
REM Запустите после клонирования репозитория

echo.
echo ============================================================
echo          LLM WIKI TEMPLATE - INITIALIZATION
echo ============================================================
echo.

REM 1. Проверка зависимостей
echo 1. Checking dependencies...

where python >nul 2>nul
if %errorlevel% neq 0 (
    echo [X] Python 3 not installed
    echo     Install Python 3.9+ from https://www.python.org/
    exit /b 1
)
echo [OK] Python 3 installed

where uv >nul 2>nul
if %errorlevel% neq 0 (
    echo [!] uv not installed (optional for Memory Compiler^)
    echo     Install: python -m pip install uv
) else (
    echo [OK] uv installed
)

echo.

REM 2. Установка Python зависимостей
echo 2. Installing dependencies...

where uv >nul 2>nul
if %errorlevel% equ 0 (
    echo Using uv for installation...
    uv sync
) else (
    echo Using pip for installation...
    python -m pip install -r requirements.txt
)

echo [OK] Dependencies installed
echo.

REM 3. Создание .env файла
echo 3. Setting up .env file...

if not exist ai-assistant\.env (
    copy ai-assistant\.env.example ai-assistant\.env >nul
    echo [OK] Created .env file
    echo [!] Edit ai-assistant\.env and add API keys (optional for LightRAG^)
) else (
    echo [OK] .env file already exists
)

echo.

REM 4. Создание lightrag_config.yaml
echo 4. Setting up LightRAG...

if not exist ai-assistant\lightrag_config.yaml (
    copy ai-assistant\lightrag_config.example.yaml ai-assistant\lightrag_config.yaml >nul
    echo [OK] Created lightrag_config.yaml
) else (
    echo [OK] lightrag_config.yaml already exists
)

echo.

REM 5. Проверка структуры директорий
echo 5. Checking directory structure...

mkdir ai-assistant\raw\articles 2>nul
mkdir ai-assistant\raw\papers 2>nul
mkdir ai-assistant\raw\images 2>nul
mkdir ai-assistant\raw\assets 2>nul
mkdir ai-assistant\raw\code-examples 2>nul
mkdir ai-assistant\raw\design-files 2>nul
mkdir ai-assistant\wiki\entities 2>nul
mkdir ai-assistant\wiki\concepts 2>nul
mkdir ai-assistant\wiki\sources 2>nul
mkdir ai-assistant\wiki\patterns 2>nul
mkdir ai-assistant\wiki\comparisons 2>nul
mkdir ai-assistant\wiki\tools 2>nul
mkdir ai-assistant\daily 2>nul
mkdir ai-assistant\knowledge\concepts 2>nul
mkdir ai-assistant\knowledge\connections 2>nul
mkdir ai-assistant\knowledge\qa 2>nul

echo [OK] All directories created
echo.

REM 6. Проверка git
echo 6. Checking git...

if not exist .git (
    echo [!] Git repository not initialized
    set /p answer="Initialize git? (y/n): "
    if /i "%answer%"=="y" (
        git init
        git add .
        git commit -m "Initial commit: LLM Wiki Template"
        echo [OK] Git repository initialized
    )
) else (
    echo [OK] Git repository already exists
)

echo.

REM 7. Итоги
echo.
echo ============================================================
echo          INITIALIZATION COMPLETE
echo ============================================================
echo.
echo Next steps:
echo.
echo 1. Open in Obsidian:
echo    Obsidian -^> Open folder as vault -^> select this directory
echo.
echo 2. Open in your LLM agent:
echo    claude code .
echo    # or: cursor . / opencode . etc.
echo.
echo 3. Add first source:
echo    Save article to ai-assistant\raw\articles\
echo.
echo 4. Process source:
echo    ingest ai-assistant\raw\articles\your-file.md
echo.
echo 5. Start working:
echo    query [your question]
echo    lint
echo    expand [topic]
echo.
echo Documentation: docs\README.md
echo.

pause
