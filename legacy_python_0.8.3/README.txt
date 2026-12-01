TUFF 0.8.3 — 3D-STYLE CONTROL CENTER
===================================
- Redesigned the Windows launcher shell with a deeper dark-violet visual system, improved sidebar hierarchy, larger spacing and updated active navigation states.
- Reworked the home hero panel and added an animated perspective 3D core (rotating shaded faces, depth rings and wireframe edges) rendered inside the app.
- Increased the default window size for a more spacious desktop dashboard.
- Existing pages, settings, Dynamic Island and app functions are retained; this is a visual refresh, not a feature rewrite.
- The 3D centerpiece is a perspective-rendered Canvas object, not a full real-time 3D engine. Windows runtime appearance still requires user-side testing.

TUFF 0.8.2 HOTFIX — MEDIA + LOGIN
================================
- Media Island now enumerates Windows media sessions and prioritizes a playing session instead of relying only on get_current_session().
- Track title and artist are shown separately; refresh interval reduced to about 2.2 seconds.
- Transport buttons target the active/playing Windows media session.
- Yandex Music WebView now uses private_mode=False and a persistent profile at %APPDATA%\TUFF\YandexMusicWebView. Sign-in cookies/local storage are retained between launches on this Windows account.
- The profile is local to this PC and is not uploaded by TUFF. Do not share the profile folder because it contains authenticated session data.

TUFF Launcher 0.8.3 — Windows Desktop

TUFF LAUNCHER 0.8.3
===================

Windows desktop gaming launcher with a black/purple neon interface.

CHANGES IN 0.7.9
----------------
- Added a floating Windows Dynamic Island above other applications with live weather temperature and current Windows media-session track metadata. Click to expand/collapse; middle-click drag to move.
- Added WinRT media-session support; if a player does not publish track metadata to Windows, the island shows that no active track is available.
- Added a dedicated MUSIC section that opens the official Yandex Music website in a separate TUFF WebView2 window; sign in directly with Yandex.
- Added the earlier TUFF CONTROL CENTER navigation layout: GAME UTILITIES, OPTIMIZER and TWEAKS, with a minimalist black-and-white sidebar.
- The Yandex Music WebView runs in a separate TUFF process so it does not freeze the main launcher window.

CHANGES IN 0.7.4
----------------
- build.bat now automatically installs the official Ollama Windows runtime and downloads a RAM-sized Qwen 2.5 model.
- Local AI setup runs during the build; no OpenAI account, API key or cloud AI subscription is used.
- Added a bundled Russian female Piper voice (Irina). The voice model is downloaded during build and packaged into TUFF.exe.
- Startup greeting is now short, friendly and fully Russian: "Приветик! Рада тебя видеть в Тафф. Хорошей игры!"
- Piper voice is preferred over Windows/Microsoft voices, avoiding fallback to an unrelated English system voice.
- Existing safe Windows command allowlist and Steam game launch paths are retained.
- Updated version labels and build script to 0.7.4.

FEATURES
--------
- Russian / English interface.
- Home HUD with weather status and no radar graphic.
- Weather from Open-Meteo; automatic approximate city lookup by IP if no city is entered.
- Current temperature, feels-like temperature, humidity, wind and precipitation.
- Hourly weather outlook for up to 24 hours; expected precipitation duration is an estimate based on hourly forecast intervals.
- Weather effects are drawn inside the launcher HUD; no separate full-screen transparent overlay.
- Optional startup greeting using a bundled Russian female voice (Piper Irina).
- PC information: Windows, CPU, physical/logical cores, RAM, GPU, system disk, screen resolution, architecture and device name.
- Steam and Discord path auto-detection plus manual executable selection.
- Game profiles limited to Rust, Counter-Strike 2, Minecraft and Rob Run.
- New Casino tab with European roulette (0–36) with a larger detailed wheel, 37 numbered pockets, brass/wood/green bowl styling, a moving ivory ball that slows and drops into the winning pocket, red/black/green zero, number/color/even-odd/range/dozen bets, virtual TUFF Coins and locally saved round history. No slots, real-money deposits or cash-out.
- CS2 launch via Steam AppID 730; Rust via Steam AppID 252490; ROB RUN via Steam AppID 4262460.
- Power Manager: Balanced, High Performance and Ultimate Performance when available.
- Map: Leaflet/OpenStreetMap, address search, geolocation with IP fallback, and Valhalla routes for car, walking and bicycle.
- Settings saved under %APPDATA%\TUFF\settings.json.
- Telegram support: https://t.me/wellvvex

AUTOMATIC LOCAL AI SETUP
------------------------
Run build.bat on the Windows PC where you intend to use TUFF.
The build script will:
1. Select Python 3.12/3.13 x64, then install pinned binary wheels for Piper and ONNX Runtime plus PyInstaller.
2. Download the Russian female Piper voice model (about 63 MB) and bundle it into TUFF.exe.
3. Download and silently install the official Ollama Windows installer if Ollama is not already installed.
4. Select a Qwen 2.5 model using installed system RAM and download it through Ollama:
   - under 8 GB: qwen2.5:0.5b
   - 8–12 GB: qwen2.5:1.5b
   - 12–24 GB: qwen2.5:3b
   - 24–40 GB: qwen2.5:7b
   - 40 GB or more: qwen2.5:14b
5. Build dist\TUFF\TUFF.exe (onedir output).

The Ollama installer and model download require an internet connection and can take a while. Model files may use several GB of disk space. Ollama runs locally and can use compatible CPU/GPU resources. The AI chat sends prompts to the local Ollama service at 127.0.0.1:11434, not to an external AI provider. The local model remains installed on the PC after the build. If the automatic setup fails because of network restrictions or disk space, the build still attempts to create the launcher; TUFF AI will need Ollama/model setup separately.

ROB RUN / STEAM
---------------
ROB RUN is the Steam Windows game by Kefir, AppID 4262460. The game card sends steam://rungameid/4262460 to Steam. Install the game in Steam first. Do not start its executable directly: the Steam launch path is used so Steam can initialize the game's Easy Anti-Cheat components. If Steam reports an installation or anti-cheat error, verify the game files in Steam Properties > Installed Files and follow the game's official support instructions.

VOICE GREETING
--------------
The Russian female Piper voice is bundled into TUFF.exe by build.bat. It works offline and does not rely on Windows speech voices. The voice model is the Russian Irina medium voice. The startup greeting is intentionally short. The Settings test button can be used at any time. If the Piper runtime fails, TUFF tries an installed Russian female Windows voice as a fallback.

WEATHER NOTES
-------------
Weather data is supplied by Open-Meteo. City lookup without a manually selected city uses IP geolocation and is approximate, not GPS. The expected start/end and duration of precipitation are estimates from hourly forecast data, not a guarantee.

REQUIREMENTS
------------
- Windows 10/11 recommended.
- Python 3.12 or 3.13 x64 for builds (the build script checks this automatically).
- Microsoft Edge WebView2 Runtime is required for the embedded map window.
- Internet connection during the first build for Python packages, Piper voice, Ollama installer and AI model. Local AI chat and Piper voice work offline after setup.

RUN FROM SOURCE
---------------
1. Run build.bat. If no compatible Python is detected, the script downloads the official Python 3.12.10 x64 installer directly from python.org and installs it into %LOCALAPPDATA%\TUFF\Python312.
2. The build script uses that private Python installation directly; the Python Launcher (py.exe) and PATH changes are not required.
3. After the build dependencies and assets are installed, the launcher is created at dist\TUFF\TUFF.exe.

BUILD EXE
---------
Double-click build.bat. It performs the local AI and voice downloads, then writes the executable to dist\TUFF\TUFF.exe. Keep the entire dist\TUFF folder. The batch file must be run on Windows. A Windows EXE build and GUI/audio verification have not been performed in this development environment.

MAP NOTES
---------
Map data and services are provided by public OpenStreetMap community services. Public endpoints may rate-limit or become unavailable. If geolocation is blocked for a local file/WebView context, enter the starting address manually. IP-based location is approximate and is not a GPS fix.

SAFETY
------
TUFF does not inject into games, modify anti-cheat, bypass anti-cheat, or execute arbitrary commands from AI text. Power-plan changes are explicit user actions. High performance modes may increase heat and battery consumption. Do not publish personal credentials in the project archive.

THIRD-PARTY COMPONENTS
----------------------
- Ollama is installed separately using its official Windows installer.
- Piper TTS is an open-source local speech engine; its package is distributed under GPL-3.0.
- The ru_RU-irina-medium voice model is distributed from the official Piper voice repository; consult its included model metadata for attribution/licensing.
- Qwen 2.5 model weights are downloaded directly by Ollama; consult the model's upstream license and terms.


TUFF Launcher 0.7.4: weather precipitation is rendered across the complete launcher window using a single click-through overlay. The overlay follows resize/move and hides while minimized.

BUILD FIX 0.7.4
---------------
The previous build could fail because Python was not installed or the Python Launcher was missing, and winget did not reliably complete the installation. Version 0.7.4 no longer depends on winget: if no supported x64 interpreter is found, build.bat downloads the official Python 3.12.10 x64 installer directly from python.org and installs it into %LOCALAPPDATA%\TUFF\Python312. It then invokes that exact python.exe path, installs pinned binary wheels for Piper 1.3.0 and ONNX Runtime 1.20.1, and builds the EXE. The Python Launcher and PATH configuration are not required.


0.7.4 NOTES
- Roulette animation refreshed to 160 smooth frames with continuous cubic deceleration and a gradual ball drop.
- Weather particle overlay is explicitly synchronized and stacked over the complete TUFF main window, without staying topmost over other apps.
- Build script installs official Python 3.12.10 x64 directly from python.org when no compatible interpreter is found; it does not rely on winget or py.exe.
- In Settings, use TEST VOICE GREETING to verify Piper Irina; if Piper is unavailable, the app attempts a Windows Russian voice fallback.


YANDEX MUSIC
------------
The MUSIC section opens https://music.yandex.ru/ in a separate embedded WebView2 window. Sign in on the official Yandex page. TUFF does not collect or store Yandex passwords or account cookies. Music availability, playback quality and catalog access depend on Yandex account, subscription and regional service rules. An internet connection and Microsoft Edge WebView2 Runtime are required.


FAST BUILD NOTES (0.7.9)
- build.bat now creates and reuses a local .venv; dependencies are cached.
- Pip is not upgraded on every build. PyInstaller no longer runs with --clean.
- The build uses --onedir for a faster build. Run dist\TUFF\TUFF.exe and keep the complete dist\TUFF folder together.
- Piper Irina model is downloaded only on the first build and reused afterwards.
- Ollama installation and large AI model download were removed from build.bat. Run setup_ai.bat separately if you want local AI; this is a one-time setup.


BUILD FIX 0.7.9
The build installs proxy-tools separately because pywebview depends on it and it may be published only as a source distribution. The remaining packages retain binary-only installation to avoid building ONNX/Piper from source.


DYNAMIC ISLAND (Windows): floating always-on-top capsule displays current weather temperature and active Windows media-session track metadata. Click to expand/collapse; middle-click drag to reposition. Track display depends on the player publishing metadata to Windows Media Session.


TUFF 0.7.9 changes
- Removed the Casino / roulette section and its saved game data handling.
- Added a redesigned TUFF MUSIC STUDIO start page with My Wave, Search, Playlists and Favorites shortcuts. Playback and sign-in stay on official Yandex Music pages inside a branded WebView window.
- Expanded Dynamic Island with current weather, Windows media-session track metadata and previous / play-pause / next controls where the active player exposes them.
- Full build now prepares Ollama and a local model, then copies the signed Ollama installer and model files into dist\TUFF\AI. The recipient can install the bundled AI once via setup_ai.bat; TUFF offers this on first launch if Ollama is absent.
- The full AI payload can be several gigabytes and makes the first build significantly longer. Subsequent builds reuse cached model files.


TUFF 0.8.1 — DEVELOPMENT UPDATE
--------------------------------
- Removed the separate Minecraft item from the sidebar. Minecraft Visuals controls now live inside the Minecraft card under Game Profiles.
- Added a global Right Shift hotkey to open / hide the compact Minecraft Visuals settings window, including while TUFF is not focused (Windows only).
- Added saved visual preferences: enable switch, filled boxes, nickname, health, distance, glow, box style and frame color. These are configuration controls; they do not take effect in Minecraft until the matching mod JAR is built and installed.
- Reworked the Windows Dynamic Island into a cleaner black media capsule with track title, media-state label, weather temperature, expanded controls and width animation. Left-click expands/collapses; right-click drag moves it.
- Added an automatic installer path for a loader-specific JAR bundled in the TUFF visuals folder. It detects the game directory and loader, then copies the matching JAR to mods without overwriting an existing file.

IMPORTANT LIMITATION
--------------------
This archive does NOT yet contain the actual TUFF Player Boxes Minecraft mod JARs for Fabric, Forge or NeoForge. The automatic installer is ready to copy a matching bundled JAR when those artifacts are added, but it will report that the mod is missing rather than download a fake or incompatible file. The visual mod itself still needs to be developed and built separately for each loader. Loader detection is best-effort based on version folder names and should be confirmed against the launcher profile before installation.

The Python source was syntax-checked in the development environment. The Right Shift hotkey uses the Windows global hotkey API; if another application already owns that shortcut, Windows may not register it. A Windows GUI run, TLauncher scan on a real PC, Minecraft launch, and Windows EXE build have not been tested here.
