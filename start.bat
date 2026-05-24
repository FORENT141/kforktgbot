@echo off
chcp 65001 >nul
echo ======================================
echo Kwork Monitor Bot - Запуск на Windows
echo ======================================
echo.

REM Проверка наличия Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ОШИБКА] Python не установлен. Пожалуйста, установите Python с https://python.org
    pause
    exit /b 1
)

REM Проверка версии Python
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo Текущая версия Python: %PYTHON_VERSION%

REM Проверка, что версия >= 3.9
python -c "import sys; exit(0 if sys.version_info >= (3, 9) else 1)" >nul 2>&1
if errorlevel 1 (
    echo.
    echo [ОШИБКА] Требуется Python 3.9 или выше!
    echo Текущая версия: %PYTHON_VERSION%
    echo.
    echo Пожалуйста, установите Python 3.9+ с https://python.org
    echo Рекомендуемая версия: Python 3.10 или 3.11
    pause
    exit /b 1
)

echo [OK] Версия Python подходит
echo.

echo [1/5] Создание виртуального окружения...
if not exist "venv" (
    python -m venv venv
    echo Виртуальное окружение создано
) else (
    echo Виртуальное окружение уже существует
)

echo.
echo [2/5] Активация виртуального окружения...
call venv\Scripts\activate.bat

echo.
echo [3/5] Установка зависимостей...
pip install -r requirements.txt

echo.
echo [4/5] Установка браузеров Playwright...
playwright install webkit

echo.
echo [5/5] Запуск бота...
python main.py

pause
