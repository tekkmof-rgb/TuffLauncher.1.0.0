TUFF BUILDER
============

Запуск: BUILD_TUFF.bat в корне проекта.

АВТОМАТИЧЕСКАЯ УСТАНОВКА:
- Открой BUILD_TUFF.bat и выбери пункт 6 (AUTO SETUP).
- Скрипт через winget установит Python, CMake и Visual Studio 2022 C++ Build Tools.
- Затем aqtinstall скачает Qt 6.8.3 MSVC 2022 x64 с Qt Quick 3D и нужными модулями.
- Потребуется интернет; загрузка может занять несколько гигабайт.
- Установщики могут запросить подтверждение UAC. При необходимости перезагрузи ПК.

Для автоматической установки нужен winget (Microsoft App Installer).

Меню билдера:
- BUILD собирает приложение в build.
- REBUILD удаляет build и собирает с нуля.
- DEPLOY использует windeployqt и формирует dist\TUFF.
- CHECK проверяет окружение.
- AUTO SETUP скачивает и устанавливает инструменты разработки.

Сборка использует Visual Studio 2022 generator x64. На другом компьютере
копируется вся папка dist\TUFF, а не только TUFF.exe.
