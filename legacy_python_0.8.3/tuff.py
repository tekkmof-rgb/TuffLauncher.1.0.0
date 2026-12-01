import os, sys, json, random, platform, subprocess, webbrowser, threading, urllib.request, urllib.parse, time, shutil, socket, tempfile, re, pathlib, math
import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime

BG='#070510'; PANEL='#100b20'; PANEL2='#17102d'; LINE='#39215f'; WHITE='#f5f0ff'; MUTED='#b7a9d6'; DIM='#796a98'; CYAN='#00eaff'; PURPLE='#b026ff'; PINK='#ff3bd4'
CONFIG=os.path.join(os.getenv('APPDATA') or os.path.expanduser('~'),'TUFF','settings.json')
T={
'en':{'overview':'Overview','utilities':'Game Utilities','ai':'TUFF AI','power':'Power Manager','games':'Game Profiles','map':'Map','optimizer':'Cleaner','tweaks':'Tweaks','music':'Music','music_title':'Yandex Music','music_sub':'Your playlists, search and recommendations in the official Yandex player. Sign in with your Yandex account.','music_open':'OPEN YANDEX MUSIC','music_browser':'OPEN IN BROWSER','settings':'Settings','workspace':'WORKSPACE','clock':'LOCAL TIME','hero':'CONTROL YOUR PLAY','headline':'Stay sharp.','sub':'A clean space for gaming tools and system settings.','game':'GAME UTILITIES','game_sub':'Launch your favorite apps and tools.','opt':'SYSTEM CLEANER','opt_sub':'Review and clean temporary Windows files.','tweak':'TWEAKS','tweak_sub':'Explore safe Windows settings.','open':'OPEN →','weather':'WEATHER','system':'SYSTEM','refresh':'REFRESH','weather_empty':'Set a city in Settings to see current weather.','weather_loading':'Loading weather…','weather_error':'Weather unavailable. Check city and internet.','wind':'Wind','humidity':'Humidity','utilities_title':'YOUR GAME TOOLKIT','utilities_sub':'Choose Steam.exe and Discord.exe in Settings to launch them directly.','steam_desc':'Launch the Steam desktop client.','discord_desc':'Launch the Discord desktop app.','launch':'LAUNCH','website':'OPEN WEBSITE','safe':'TUFF does not inject into games or bypass anti-cheat.','maintenance':'SYSTEM MAINTENANCE','maintenance_sub':'Shortcuts to built-in Windows tools. Review each action before making changes.','storage':'Storage settings','startup':'Startup apps','power':'Power settings','display':'Display settings','open_settings':'OPEN SETTINGS','tweak_library':'TWEAK LIBRARY','tweak_sub':'These entries open Windows settings; they do not silently change your PC.','game_mode':'Game Mode','game_bar':'Game Bar','graphics':'Graphics','notifications':'Notifications','view':'VIEW','settings_title':'TUFF SETTINGS','settings_sub':'Personalize your launcher.','language':'Interface language','location':'Weather location','city_hint':'Enter a city, e.g. Berlin or London','steam_path':'Steam executable','discord_path':'Discord executable','browse':'BROWSE','save':'SAVE SETTINGS','saved':'Settings saved.','choose':'Select application executable','missing':'File not found. Choose its location in Settings.','no_path':'No path selected — opening the official website.','version':'CONTROL CENTER • 0.8.3','about':'About TUFF','about_text':'TUFF Control Center\nA minimal gaming utility launcher.','storage_d':'Review temporary files and storage usage.','startup_d':'Choose which apps launch with Windows.','power_d':'Review power mode and battery options.','display_d':'Open display and graphics preferences.','game_mode_d':'Windows gaming mode settings.','game_bar_d':'Game Bar and capture options.','graphics_d':'Per-app graphics preferences.','notifications_d':'Reduce interruptions while gaming.','temp':'Temperature','support':'SUPPORT','support_text':'Need help or have a suggestion? Contact TUFF support on Telegram.','auto_find':'AUTO-DETECT','searching':'Searching for Steam and Discord…','found':'Application paths detected and saved.','not_found':'Could not find one or both apps. You can still select paths manually.','weather_snow':'Snowfall','weather_rain':'Rain','weather_storm':'Thunderstorm','weather_fog':'Fog','weather_clear':'Clear sky','session':'SESSION TIME','pc_full':'PC INFORMATION','pc_loading':'Collecting PC information…','cpu':'Processor','cores':'Cores / threads','ram':'Memory','gpu':'Graphics','os':'Operating system','arch':'Architecture','disk':'System drive','screen':'Screen','device':'Device','weather_error_city':'Could not find this city. Check the spelling and save again.'},
'ru':{'overview':'Обзор','utilities':'Игровые утилиты','ai':'TUFF AI','power':'Питание','games':'Профили игр','map':'Карта','optimizer':'Очистка','tweaks':'Твики','music':'Музыка','music_title':'Яндекс Музыка','music_sub':'Плейлисты, поиск и рекомендации в официальном плеере Яндекса. Войди в свой аккаунт.','music_open':'ОТКРЫТЬ ЯНДЕКС МУЗЫКУ','music_browser':'ОТКРЫТЬ В БРАУЗЕРЕ','settings':'Настройки','workspace':'РАБОЧАЯ ОБЛАСТЬ','clock':'МЕСТНОЕ ВРЕМЯ','hero':'КОНТРОЛИРУЙ СВОЮ ИГРУ','headline':'Будь на высоте.','sub':'Минималистичное пространство для игровых инструментов и настроек системы.','game':'ИГРОВЫЕ УТИЛИТЫ','game_sub':'Запускай любимые приложения и инструменты.','opt':'ОЧИСТКА СИСТЕМЫ','opt_sub':'Безопасная очистка временных файлов Windows.','tweak':'ТВИКИ','tweak_sub':'Безопасные настройки Windows.','open':'ОТКРЫТЬ →','weather':'ПОГОДА','system':'СИСТЕМА','refresh':'ОБНОВИТЬ','weather_empty':'Укажи город в настройках, чтобы увидеть погоду.','weather_loading':'Загружаю погоду…','weather_error':'Погода недоступна. Проверь город и интернет.','wind':'Ветер','humidity':'Влажность','utilities_title':'ТВОЙ ИГРОВОЙ НАБОР','utilities_sub':'Укажи Steam.exe и Discord.exe в настройках для прямого запуска.','steam_desc':'Запустить приложение Steam.','discord_desc':'Запустить приложение Discord.','launch':'ЗАПУСТИТЬ','website':'ОТКРЫТЬ САЙТ','safe':'TUFF не внедряется в игры и не обходит античит.','maintenance':'ОБСЛУЖИВАНИЕ СИСТЕМЫ','maintenance_sub':'Ярлыки встроенных инструментов Windows. Проверяй действие перед изменениями.','storage':'Память устройства','startup':'Автозагрузка','power':'Питание','display':'Экран','open_settings':'ОТКРЫТЬ НАСТРОЙКИ','tweak_library':'БИБЛИОТЕКА ТВИКОВ','tweak_sub':'Эти пункты открывают настройки Windows и сами ничего не меняют.','game_mode':'Игровой режим','game_bar':'Xbox Game Bar','graphics':'Графика','notifications':'Уведомления','view':'ОТКРЫТЬ','settings_title':'НАСТРОЙКИ TUFF','settings_sub':'Настрой лаунчер под себя.','language':'Язык интерфейса','location':'Город для погоды','city_hint':'Введи город, например Berlin или London','steam_path':'Путь к Steam.exe','discord_path':'Путь к Discord.exe','browse':'ОБЗОР','save':'СОХРАНИТЬ','saved':'Настройки сохранены.','choose':'Выбери исполняемый файл','missing':'Файл не найден. Укажи его расположение в настройках.','no_path':'Путь не указан — открываю официальный сайт.','version':'CONTROL CENTER • 0.8.3','about':'О TUFF','about_text':'TUFF Control Center\nМинималистичный игровой лаунчер.','storage_d':'Проверка временных файлов и занятого места.','startup_d':'Выбор приложений, запускаемых вместе с Windows.','power_d':'Режим питания и параметры батареи.','display_d':'Параметры экрана и графики.','game_mode_d':'Настройки игрового режима Windows.','game_bar_d':'Параметры Game Bar и записи.','graphics_d':'Графические предпочтения приложений.','notifications_d':'Уменьшение отвлечений во время игры.','temp':'Температура','support':'ПОДДЕРЖКА','support_text':'Нужна помощь или есть предложение? Напиши в поддержку TUFF в Telegram.','auto_find':'АВТОПОИСК','searching':'Ищу Steam и Discord…','found':'Пути к приложениям найдены и сохранены.','not_found':'Не удалось найти одно или оба приложения. Можно указать пути вручную.','weather_snow':'Снегопад','weather_rain':'Дождь','weather_storm':'Гроза','weather_fog':'Туман','weather_clear':'Ясно','session':'ВРЕМЯ СЕССИИ','pc_full':'ИНФОРМАЦИЯ О ПК','pc_loading':'Собираю информацию о компьютере…','cpu':'Процессор','cores':'Ядра / потоки','ram':'Оперативная память','gpu':'Видеокарта','os':'Операционная система','arch':'Архитектура','disk':'Системный диск','screen':'Разрешение экрана','device':'Имя устройства','weather_error_city':'Не удалось найти этот город. Проверь написание и сохрани ещё раз.'}
}
class App:
 def __init__(self,root):
  self.root=root; root.title('TUFF CONTROL CENTER 0.8.3'); root.geometry('1280x820'); root.minsize(1040,700); root.configure(bg='#05050a')
  self.cfg=self.load(); self.lang=self.cfg.get('language','ru'); self.voice_enabled=self.cfg.get('voice_enabled',True); self.page='overview'; self.weather=None; self.weather_hourly=[]; self.busy=False; self.weather_error=False; self.welcome_spoken=False; self.welcome_started=False; self.weather_overlay=None; self.global_weather_particles=[]; self.pc_info=self.get_pc_info(); self.session_label=None; self.ai_transcript=[]; self.ai_history=[{'role':'system','content':'Ты локальный помощник TUFF для Windows. Отвечай по-русски кратко и полезно. Не выдумывай результаты действий. Не предлагай произвольное выполнение команд и не проси выполнять опасные команды. TUFF выполняет только явно разрешённые локальные действия.'}]; self.ai_model_var=None; self.ai_models=[]
  self.stars=[(random.randrange(1100),random.randrange(180),random.choice([1,1,1,2])) for _ in range(110)]
  self.shell(); self.show('overview'); self.tick(); self.create_dynamic_island(); self.poll_media_session(); self.register_right_shift_hotkey(); self.root.protocol('WM_DELETE_WINDOW',self.on_close)
  self.fetch_weather()
  # Do not let a slow or unavailable weather lookup suppress the startup greeting.
  self.root.after(12000, self.startup_greeting_fallback)
  self.root.after(1800, self.offer_bundled_ai_setup)
 def tr(self,k): return T[self.lang].get(k,k)
 def load(self):
  try:
   with open(CONFIG,encoding='utf-8') as f:return json.load(f)
  except:return {}
 def save(self,notify=True):
  self.cfg.update(language=self.lang,city=self.city.get().strip(),steam_path=self.steam.get().strip(),discord_path=self.discord.get().strip(),voice_enabled=bool(getattr(self,'voice_var',None).get()) if getattr(self,'voice_var',None) else bool(self.voice_enabled))
  if getattr(self,'island_enabled_var',None) is not None:self.cfg['dynamic_island_enabled']=bool(self.island_enabled_var.get())
  if getattr(self,'island_weather_var',None) is not None:self.cfg['dynamic_island_weather']=bool(self.island_weather_var.get())
  if getattr(self,'island_music_var',None) is not None:self.cfg['dynamic_island_music']=bool(self.island_music_var.get())
  # Remove legacy cloud credentials: TUFF 0.6.9 uses local-only AI.
  self.cfg.pop('openai_api_key',None)
  if getattr(self,'ai_model_var',None) and self.ai_model_var.get().strip():self.cfg['local_ai_model']=self.ai_model_var.get().strip()
  self.voice_enabled=self.cfg.get('voice_enabled',True)
  os.makedirs(os.path.dirname(CONFIG),exist_ok=True)
  with open(CONFIG,'w',encoding='utf-8') as f:json.dump(self.cfg,f,ensure_ascii=False,indent=2)
  island=getattr(self,'dynamic_island',None)
  if island:
   try:island.destroy()
   except Exception:pass
  self.dynamic_island=None
  if self.cfg.get('dynamic_island_enabled',True):self.create_dynamic_island()
  if notify:messagebox.showinfo('TUFF',self.tr('saved'))
  self.fetch_weather()
 def shell(self):
  self.side=tk.Frame(self.root,bg='#090912',width=238); self.side.pack(side='left',fill='y'); self.side.pack_propagate(False)
  brand=tk.Frame(self.side,bg='#080808'); brand.pack(fill='x',padx=22,pady=(24,28))
  cv=tk.Canvas(brand,width=42,height=42,bg='#090912',highlightthickness=0); cv.pack(side='left'); cv.create_oval(3,3,39,39,outline='#8c5cff',width=2); cv.create_oval(8,8,34,34,outline='#28d7ff'); cv.create_text(21,21,text='T',fill=WHITE,font=('Segoe UI',15,'bold'))
  tk.Label(brand,text='TUFF\nCONTROL CENTER',bg='#080808',fg='#f5f5f5',font=('Segoe UI',11,'bold'),justify='left').pack(side='left',padx=10)
  self.workspace=tk.Label(self.side,bg='#090912',fg='#817b98',font=('Segoe UI',8,'bold')); self.workspace.pack(anchor='w',padx=24,pady=(0,10))
  self.navbox=tk.Frame(self.side,bg='#090912'); self.navbox.pack(fill='x'); self.nav={}
  tk.Frame(self.side,bg='#292929',height=1).pack(fill='x',padx=20,pady=(25,15))
  self.setbtn=tk.Button(self.side,command=lambda:self.show('settings'),anchor='w',relief='flat',bd=0,bg='#080808',fg='#bdbdbd',activebackground='#eeeeee',activeforeground='#080808',font=('Segoe UI',10),padx=16,pady=12); self.setbtn.pack(fill='x',padx=12)
  self.supportbtn=tk.Button(self.side,command=lambda:webbrowser.open('https://t.me/wellvvex'),anchor='w',relief='flat',bd=0,bg='#080808',fg='#bdbdbd',activebackground='#eeeeee',activeforeground='#080808',font=('Segoe UI',10),padx=16,pady=12)
  self.supportbtn.pack(fill='x',padx=12)
  self.ver=tk.Label(self.side,bg='#080808',fg='#777777',font=('Segoe UI',7)); self.ver.pack(side='bottom',pady=20)
  self.main=tk.Frame(self.root,bg='#080811'); self.main.pack(side='left',fill='both',expand=True)
  h=tk.Frame(self.main,bg=BG); h.pack(fill='x',padx=34,pady=(24,12)); self.heading=tk.Label(h,bg='#080811',fg='#f4f1ff',font=('Segoe UI',22,'bold')); self.heading.pack(side='left')
  self.clockcap=tk.Label(h,bg='#080811',fg='#8c83a8',font=('Segoe UI',7,'bold')); self.clockcap.pack(side='right'); self.clock=tk.Label(h,bg='#080811',fg='#d6d1e5',font=('Consolas',11,'bold')); self.clock.pack(side='right',padx=(12,8))
  self.body=tk.Frame(self.main,bg='#080811'); self.body.pack(fill='both',expand=True,padx=34,pady=(4,28)); self.navbuild()
 def navbuild(self):
  for w in self.navbox.winfo_children():w.destroy()
  self.nav={}; self.workspace.config(text='YOUR GAMING SPACE' if self.lang=='en' else 'ТВОЁ ИГРОВОЕ ПРОСТРАНСТВО'); self.setbtn.config(text='  ⚙    '+self.tr('settings')); self.supportbtn.config(text='  ↗    '+self.tr('support')); self.ver.config(text=self.tr('version'))
  groups=[
   ('GAME UTILITIES' if self.lang=='en' else 'ИГРОВЫЕ УТИЛИТЫ',[('overview','◈'),('utilities','⌘'),('games','▣'),('music','♫')]),
   ('OPTIMIZER' if self.lang=='en' else 'ОПТИМИЗАТОР',[('optimizer','⌁'),('power','ϟ')]),
   ('TWEAKS' if self.lang=='en' else 'ТВИКИ',[('tweaks','⚙'),('ai','✦'),('map','⌖')])]
  for heading,items in groups:
   tk.Label(self.navbox,text=heading,bg='#080808',fg='#777777',font=('Segoe UI',8,'bold'),anchor='w').pack(fill='x',padx=25,pady=(15,5))
   for key,glyph in items:
    b=tk.Button(self.navbox,text=f'  {glyph}    {self.tr(key)}',anchor='w',relief='flat',bd=0,bg='#090912',fg='#aaa4bc',activebackground='#24203a',activeforeground='#ffffff',font=('Segoe UI',10,'bold'),padx=16,pady=12,cursor='hand2',command=lambda k=key:self.show(k))
    b.pack(fill='x',padx=12,pady=1); self.nav[key]=b
  self.setbtn.config(bg='#080808',fg='#bdbdbd',activebackground='#eeeeee',activeforeground='#080808')
  self.supportbtn.config(bg='#080808',fg='#bdbdbd',activebackground='#eeeeee',activeforeground='#080808')
 def clear(self):
  for w in self.body.winfo_children():w.destroy()
 def card(self,parent,title,sub=''):
  f=tk.Frame(parent,bg='#121222',highlightbackground='#49356f',highlightthickness=1,bd=0)
  tk.Label(f,text=title,bg='#121222',fg='#f4f1ff',font=('Segoe UI',12,'bold')).pack(anchor='w',padx=18,pady=(15,4))
  if sub:tk.Label(f,text=sub,bg='#121222',fg='#aaa2c1',font=('Segoe UI',9),wraplength=600,justify='left').pack(anchor='w',padx=18,pady=(0,13))
  return f
 def btn(self,p,text,cmd,primary=False):return tk.Button(p,text=text,command=cmd,relief='flat',bd=0,cursor='hand2',bg='#a987ff' if primary else '#28213b',fg='#100b1b' if primary else '#f4f1ff',activebackground='#c1a8ff' if primary else '#45355f',activeforeground='#100b1b' if primary else '#ffffff',font=('Segoe UI',9,'bold'),padx=16,pady=10)
 def show(self,key):
  self.page=key; self.clear(); title={'overview':'overview','utilities':'utilities','ai':'TUFF AI','power':'POWER MANAGER','games':'GAME PROFILES','optimizer':'opt','music':'MUSIC PLAYER','tweaks':'tweak_library','map':'TUFF MAP','settings':'settings_title','minecraft':'MINECRAFT VISUALS'}[key]; self.heading.config(text=self.tr(title).upper())
  for k,b in self.nav.items():b.config(bg='#30234b' if k==key else '#090912',fg='#ffffff' if k==key else '#aaa4bc',activebackground='#3b2b5b',activeforeground='#ffffff')
  getattr(self,{'overview':'overview_page','utilities':'utilities_page','ai':'ai_page','power':'power_page','games':'games_page','optimizer':'optimizer_page','music':'music_page','tweaks':'tweaks_page','map':'map_page','settings':'settings_page','minecraft':'minecraft_page'}[key])()
 def overview_page(self):
  hero=tk.Frame(self.body,bg='#10101d',highlightbackground='#59417f',highlightthickness=1)
  hero.pack(fill='x',pady=(0,18))
  c=tk.Canvas(hero,height=300,bg='#10101d',highlightthickness=0)
  c.pack(fill='both',expand=True)
  # Stop any previous animation loop before creating a new dashboard.
  old_after=getattr(self,'weather_after_id',None)
  if old_after:
   try:self.root.after_cancel(old_after)
   except Exception:pass
  self.weather_after_id=None
  self.hero_canvas=c
  self.weather_particles=[]
  width=max(c.winfo_width(),900); height=260
  # Clean HUD: title on the left and a compact weather badge on the right.
  c.create_rectangle(0,0,5,height,fill=CYAN,outline='')
  c.create_text(24,22,anchor='w',text='TUFF  /  SYSTEM INTERFACE',fill='#b7a9d6',font=('Consolas',9,'bold'))
  c.create_text(24,72,anchor='w',text=self.tr('headline'),fill=WHITE,font=('Segoe UI',25,'bold'))
  c.create_text(26,106,anchor='w',text=self.tr('sub'),fill='#b7a9d6',font=('Segoe UI',9))
  c.create_line(24,132, width-24,132,fill='#39215f',width=1)
  c.create_text(24,155,anchor='w',text='STATUS  /  ONLINE',fill=CYAN,font=('Consolas',9,'bold'))
  c.create_text(210,155,anchor='w',text='WEATHER  /  LIVE',fill='#b7a9d6',font=('Consolas',9))
  # Weather badge: simple weather symbol + readable status, never a radar.
  self.hud_weather_box=(0,0,width,height)
  wx0,_,wx1,_=self.hud_weather_box
  cx=width-250
  code=(self.weather or {}).get('code',0)
  if code in (71,73,75,77,85,86): weather_icon='❄'
  elif code in (51,53,55,61,63,65,80,81,82): weather_icon='☂'
  elif code in (95,96,99): weather_icon='⚡'
  elif code in (45,48): weather_icon='≋'
  elif self.weather: weather_icon='☀'
  else: weather_icon='◌'
  c.create_text(cx,76,text=weather_icon,fill=CYAN,font=('Segoe UI Symbol',34,'bold'))
  c.create_text(width-205,52,anchor='w',text='WEATHER',fill='#b7a9d6',font=('Consolas',8,'bold'))
  c.create_text(width-205,82,anchor='w',text=self.weather_summary(),fill=WHITE,font=('Segoe UI',9,'bold'),width=max(110,wx1-(wx0+120)))
  c.create_text(width-205,106,anchor='w',text='LIVE CONDITIONS',fill='#8e80ad',font=('Consolas',7))
  self.draw_weather_hud()
  self.animate_weather_hud()

  row=tk.Frame(self.body,bg=BG); row.pack(fill='x')
  for title,desc,target in [('TUFF AI','Умный помощник и безопасные команды Windows.','ai'),('GAME PROFILES','Rust · CS2 · Minecraft · Rob Run','games'),('TUFF MAP','Поиск мест и реальные маршруты.','map')]:
   f=self.card(row,title,desc); f.pack(side='left',fill='both',expand=True,padx=(0,10)); self.btn(f,self.tr('open'),lambda k=target:self.show(k)).pack(anchor='w',padx=18,pady=(0,14))
  low=tk.Frame(self.body,bg=BG); low.pack(fill='both',expand=True,pady=(14,0))
  w=self.card(low,self.tr('weather'),self.weather_summary()); w.pack(side='left',fill='both',expand=True,padx=(0,10))
  self.weather_label=tk.Label(w,text=self.weather_details(),bg=PANEL,fg=MUTED,font=('Segoe UI',9),justify='left',anchor='w')
  self.weather_label.pack(anchor='w',padx=18,pady=(0,10))
  self.weather_station_label=tk.Label(w,text=self.weather_station_details(),bg=PANEL,fg=CYAN,font=('Segoe UI',9,'bold'),justify='left',anchor='w')
  self.weather_station_label.pack(anchor='w',padx=18,pady=(0,10))
  self.btn(w,self.tr('refresh'),self.fetch_weather).pack(anchor='w',padx=18,pady=(0,14))
  s=self.card(low,self.tr('pc_full'),''); s.pack(side='left',fill='both',expand=True)
  # Each PC characteristic gets its own aligned row instead of a wrapped text blob.
  specs=[]
  for line in self.pc_info.splitlines():
   if ': ' in line:
    label,value=line.split(': ',1); specs.append((label,value))
  self.session_value_label=None
  for i,(label,value) in enumerate(specs):
   line=tk.Frame(s,bg=PANEL)
   line.pack(fill='x',padx=16,pady=2)
   tk.Label(line,text=label.upper(),bg=PANEL,fg=CYAN,font=('Segoe UI',7,'bold'),anchor='w').pack(anchor='w')
   tk.Label(line,text=value,bg=PANEL,fg=WHITE,font=('Segoe UI',9,'bold'),anchor='w',wraplength=420,justify='left').pack(anchor='w',fill='x',pady=(1,5))
 def weather_summary(self):
  if self.weather:return f"{self.weather['city']} • {self.weather['desc']}"
  if self.busy:return 'Определяю местоположение и загружаю погоду…'
  if self.weather_error:return 'Погода недоступна. Проверь интернет или укажи город в настройках.'
  return 'Определяю погоду по местоположению…'
 def weather_details(self):
  if not self.weather:return ''
  d=self.weather
  return f"СЕЙЧАС: {d['desc']} • {d['temp']}°C\nОщущается: {d['feels']}°C • Ветер: {d['wind']} км/ч • Влажность: {d['humidity']}%\nВероятность осадков: {d.get('precip_prob',0)}% • Сейчас: {d.get('precip_mm',0)} мм"
 def weather_station_details(self):
  if not self.weather:return 'Почасовой прогноз появится после определения местоположения.'
  hours=self.weather_hourly[:24]
  if not hours:return 'Почасовой прогноз пока недоступен.'
  lines=['МЕТЕОСТАНЦИЯ • ПРОГНОЗ НА 24 ЧАСА']
  active=[]
  for h in hours:
   if h.get('wet') or h.get('code') in (71,73,75,77,85,86,51,53,55,61,63,65,80,81,82,95,96,99): active.append(h)
   elif active: break
  if active:
   first=active[0]['time']; last=active[-1]['time']
   duration=max(1,len(active))
   lines.append(f"Осадки ожидаются примерно {first}–{last} (около {duration} ч.)")
  else: lines.append('В ближайшие 8 часов значимые осадки не ожидаются.')
  for h in hours[:10]: lines.append(f"{h['time']}  {h['desc']}  {h['temp']}°C  ·  осадки {h['prob']}%")
  return '\n'.join(lines)
 def weather_desc(self,code):
  return {0:'Ясно',1:'Преимущественно ясно',2:'Переменная облачность',3:'Пасмурно',45:'Туман',48:'Изморозевый туман',51:'Морось',53:'Морось',55:'Сильная морось',61:'Небольшой дождь',63:'Дождь',65:'Ливень',71:'Снег',73:'Снегопад',75:'Сильный снегопад',77:'Снежная крупа',80:'Кратковременный дождь',81:'Ливневый дождь',82:'Сильный ливень',85:'Снег',86:'Сильный снег',95:'Гроза',96:'Гроза с градом',99:'Сильная гроза'}.get(code,'Переменная погода')
 def fetch_weather(self):
  if self.busy:return
  self.busy=True
  if self.page=='overview': self.show('overview')
  def worker():
   result=None
   try:
    city=self.cfg.get('city','').strip()
    lat=lon=None; place_name=''
    if city:
     q=urllib.parse.urlencode({'name':city,'count':5,'language':'ru','format':'json'})
     req=urllib.request.Request('https://geocoding-api.open-meteo.com/v1/search?'+q,headers={'User-Agent':'TUFF-Launcher/0.6.5'})
     with urllib.request.urlopen(req,timeout=12) as r:g=json.loads(r.read().decode('utf-8'))
     places=g.get('results') or []
     if not places: raise ValueError('Город не найден')
     place=next((x for x in places if x.get('name','').casefold()==city.casefold()),places[0])
     lat,lon=place['latitude'],place['longitude']; place_name=', '.join(x for x in (place.get('name'),place.get('admin1'),place.get('country')) if x)
    else:
     req=urllib.request.Request('https://ipwho.is/',headers={'User-Agent':'TUFF-Launcher/0.6.5'})
     with urllib.request.urlopen(req,timeout=10) as r:loc=json.loads(r.read().decode('utf-8'))
     if not loc.get('success',True): raise ValueError('Не удалось определить город по IP')
     lat,lon=loc.get('latitude'),loc.get('longitude')
     place_name=', '.join(x for x in (loc.get('city'),loc.get('region'),loc.get('country')) if x) or 'Ваш регион'
    params=urllib.parse.urlencode({'latitude':lat,'longitude':lon,'current':'temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m,weather_code,precipitation','hourly':'temperature_2m,precipitation_probability,precipitation,weather_code','forecast_days':2,'timezone':'auto'})
    with urllib.request.urlopen('https://api.open-meteo.com/v1/forecast?'+params,timeout=15) as r:data=json.loads(r.read().decode('utf-8'))
    cur=data['current']; hourly=data.get('hourly',{}); times=hourly.get('time',[]); now=cur.get('time','')
    start_idx=next((i for i,t in enumerate(times) if t>=now),0); hours=[]
    for i in range(start_idx,min(start_idx+24,len(times))):
     code=int(hourly.get('weather_code',[0]*len(times))[i] or 0); prob=int(hourly.get('precipitation_probability',[0]*len(times))[i] or 0); mm=float(hourly.get('precipitation',[0]*len(times))[i] or 0)
     hours.append({'time':times[i][-5:],'temp':round(hourly.get('temperature_2m',[0]*len(times))[i]),'prob':prob,'wet':mm>0.05 or prob>=35,'code':code,'desc':self.weather_desc(code)})
    code=int(cur.get('weather_code',0)); next_rain=next((h for h in hours if h['wet']),None)
    result={'city':place_name,'temp':round(cur['temperature_2m']),'feels':round(cur.get('apparent_temperature',cur['temperature_2m'])),'wind':round(cur['wind_speed_10m']),'humidity':int(cur['relative_humidity_2m']),'desc':self.weather_desc(code),'code':code,'precip_prob':hours[0]['prob'] if hours else 0,'precip_mm':round(float(cur.get('precipitation',0)),1),'next_rain':next_rain,'hours':hours,'timezone':data.get('timezone','')}
   except Exception as exc: result={'error':True,'message':str(exc)}
   def done():
    requested_city=city
    self.weather=None if result.get('error') else result
    self.weather_hourly=result.get('hours',[]) if self.weather else []
    self.weather_error=bool(result.get('error')); self.busy=False
    self.update_dynamic_island()
    if self.weather: self.root.after(350,self.start_global_weather_overlay)
    else: self.stop_global_weather_overlay()
    if self.page=='overview': self.show('overview')
    if self.weather and not self.welcome_spoken and self.voice_enabled:
     weather_snapshot=self.weather.copy()
     self.root.after(1200,lambda w=weather_snapshot:self.speak_welcome(w))
    old=getattr(self,'weather_refresh_id',None)
    if old:
     try:self.root.after_cancel(old)
     except Exception:pass
    self.weather_refresh_id=self.root.after(900000,self.fetch_weather)
    if requested_city != self.cfg.get('city','').strip():
     self.root.after(250,self.fetch_weather)
   try:self.root.after(0,done)
   except Exception:pass
  threading.Thread(target=worker,daemon=True).start()
 def start_global_weather_overlay(self):
  """Draw weather over the whole TUFF window using one click-through overlay.

  The overlay is created once and only follows the launcher window. It does not
  create per-frame windows, change opacity, or sit globally above other apps.
  """
  if os.name!='nt' or not self.weather:
   self.stop_global_weather_overlay()
   return
  try:
   if self.weather_overlay and self.weather_overlay.winfo_exists():
    self.sync_weather_overlay()
    self.build_global_weather_particles()
    return
   key='#010203'
   top=tk.Toplevel(self.root)
   top.withdraw()
   top.overrideredirect(True)
   top.configure(bg=key)
   top.transient(self.root)
   top.wm_attributes('-transparentcolor',key)
   top.attributes('-topmost',False)
   canvas=tk.Canvas(top,bg=key,highlightthickness=0,bd=0)
   canvas.pack(fill='both',expand=True)
   self.weather_overlay=top
   self.global_weather_canvas=canvas
   # Make the transparent overlay mouse-click-through and non-activating.
   try:
    import ctypes
    hwnd=top.winfo_id()
    user32=ctypes.windll.user32
    style=user32.GetWindowLongW(hwnd,-20)
    result=user32.SetWindowLongW(hwnd,-20,style|0x00080000|0x00000020|0x00000080|0x08000000)
    if not result and ctypes.get_last_error():raise OSError('Could not enable click-through overlay')
    if not user32.SetLayeredWindowAttributes(hwnd,0x00030201,0,0x00000001):
     raise OSError('Could not set transparent overlay color key')
   except Exception:
    top.destroy()
    self.weather_overlay=None
    self.global_weather_canvas=None
    return
   self.root.bind('<Configure>',self.sync_weather_overlay,add='+')
   self.root.bind('<Map>',self.sync_weather_overlay,add='+')
   self.root.bind('<FocusIn>',self.sync_weather_overlay,add='+')
   self.root.bind('<Visibility>',self.sync_weather_overlay,add='+')
   self.sync_weather_overlay()
   self.build_global_weather_particles()
   top.deiconify()
   top.lift()
   if not self.global_weather_after_id:
    self.global_weather_after_id=self.root.after(55,self.animate_global_weather_overlay)
  except Exception:
   # If Windows transparency is unavailable, retain the stable HUD-only effect.
   self.stop_global_weather_overlay()
 def build_global_weather_particles(self):
  canvas=getattr(self,'global_weather_canvas',None)
  top=getattr(self,'weather_overlay',None)
  if not canvas or not top or not top.winfo_exists():return
  try:
   w=max(1,self.root.winfo_width()); h=max(1,self.root.winfo_height())
   canvas.delete('all'); self.global_weather_particles=[]
   code=self.weather.get('code',0)
   if code in (71,73,75,77,85,86):kind='snow'
   elif code in (45,48):kind='fog'
   elif code in (95,96,99):kind='storm'
   elif code in (51,53,55,61,63,65,80,81,82):kind='rain'
   else:kind='clear'
   self.global_weather_kind=kind
   if kind=='snow':
    for _ in range(max(55,min(115,int(w*h/11500)))):
     x=random.uniform(0,w); y=random.uniform(0,h); r=random.choice((1.3,1.7,2.1,2.6,3.0))
     item=canvas.create_oval(x-r,y-r,x+r,y+r,fill='#e8f4ff',outline='')
     self.global_weather_particles.append((item,random.uniform(-0.45,0.45),random.uniform(0.9,2.2)))
   elif kind in ('rain','storm'):
    for _ in range(max(65,min(130,int(w*h/9500)))):
     x=random.uniform(0,w); y=random.uniform(0,h)
     item=canvas.create_line(x,y,x-3,y+12,fill='#9db9d7',width=1)
     self.global_weather_particles.append((item,-0.5,random.uniform(7,11)))
   elif kind=='fog':
    for _ in range(10):
     y=random.uniform(0,h); x=random.uniform(-w,w)
     item=canvas.create_line(x,y,x+random.uniform(w*.25,w*.7),y,fill='#8b9aaf',width=random.randint(3,7))
     self.global_weather_particles.append((item,random.choice((-.45,-.3,.3,.45)),0))
   elif kind=='clear':
    # No full-window particles in clear weather; the HUD keeps its sun icon.
    pass
  except Exception:pass
 def stop_global_weather_overlay(self):
  old_after=getattr(self,'global_weather_after_id',None)
  if old_after:
   try:self.root.after_cancel(old_after)
   except Exception:pass
  self.global_weather_after_id=None
  top=getattr(self,'weather_overlay',None)
  if top:
   try:top.destroy()
   except Exception:pass
  self.weather_overlay=None
  self.global_weather_canvas=None
  self.global_weather_particles=[]
 def sync_weather_overlay(self,event=None):
  top=getattr(self,'weather_overlay',None)
  if not top or not self.weather:return
  try:
   if event is not None and getattr(event,'widget',None) is not self.root:return
   if self.root.state()=='iconic':
    top.withdraw(); return
   x=self.root.winfo_rootx(); y=self.root.winfo_rooty()
   w=max(1,self.root.winfo_width()); h=max(1,self.root.winfo_height())
   top.geometry(f'{w}x{h}+{x}+{y}')
   if not top.winfo_viewable():top.deiconify()
   # Keep the transparent particle layer immediately above the TUFF root window.
   # It remains click-through and is not globally topmost over other applications.
   top.lift(self.root)
   if os.name=='nt':
    import ctypes
    user32=ctypes.windll.user32
    hwnd=top.winfo_id(); owner=self.root.winfo_id()
    user32.SetWindowPos(hwnd,owner,x,y,w,h,0x0010|0x0040)  # NOACTIVATE | SHOWWINDOW
  except Exception:pass
 def animate_global_weather_overlay(self):
  self.global_weather_after_id=None
  top=getattr(self,'weather_overlay',None); canvas=getattr(self,'global_weather_canvas',None)
  if not top or not canvas or not top.winfo_exists() or not self.weather:return
  try:
   if self.root.state()=='iconic':
    self.global_weather_after_id=self.root.after(250,self.animate_global_weather_overlay); return
   w=max(1,self.root.winfo_width()); h=max(1,self.root.winfo_height())
   if abs(top.winfo_width()-w)>8 or abs(top.winfo_height()-h)>8:
    self.sync_weather_overlay(); self.build_global_weather_particles()
   for item,vx,vy in self.global_weather_particles:
    canvas.move(item,vx,vy)
    coords=canvas.coords(item)
    if not coords:continue
    if self.global_weather_kind=='snow' and coords[1]>h+4:
     x=random.uniform(0,w); r=max(1,(coords[2]-coords[0])/2); canvas.coords(item,x-r,-r,x+r,r)
    elif self.global_weather_kind=='rain' and coords[1]>h+14:
     x=random.uniform(0,w); canvas.coords(item,x,-14,x-3,-2)
    elif self.global_weather_kind=='fog' and (coords[0]>w or coords[2]<0):
     canvas.move(item,-vx*int(w*2),0)
   self.global_weather_after_id=self.root.after(55,self.animate_global_weather_overlay)
  except Exception:
   self.global_weather_after_id=self.root.after(150,self.animate_global_weather_overlay)
 def create_dynamic_island(self):
  """Persistent Windows Dynamic Island-style media/weather capsule."""
  if os.name!='nt' or not self.cfg.get('dynamic_island_enabled',True):return
  try:
   win=tk.Toplevel(self.root); win.withdraw(); win.overrideredirect(True); win.attributes('-topmost',True); win.configure(bg='#000000')
   win.attributes('-alpha',0.98)
   shell=tk.Frame(win,bg='#050505',highlightbackground='#282828',highlightthickness=1)
   shell.pack(fill='both',expand=True)
   top=tk.Frame(shell,bg='#050505'); top.pack(fill='x',padx=15,pady=(10,8))
   self.island_art=tk.Label(top,text='♫',bg='#171717',fg='#ffffff',font=('Segoe UI Symbol',13,'bold'),width=3,height=1)
   self.island_art.pack(side='left',padx=(0,10))
   center=tk.Frame(top,bg='#050505'); center.pack(side='left',fill='x',expand=True)
   self.island_track=tk.Label(center,text='Нет активного воспроизведения',bg='#050505',fg='#f5f5f5',font=('Segoe UI',9,'bold'),anchor='w')
   self.island_track.pack(fill='x')
   self.island_subtitle=tk.Label(center,text='TUFF  •  MEDIA',bg='#050505',fg='#858585',font=('Segoe UI',7),anchor='w')
   self.island_subtitle.pack(fill='x',pady=(2,0))
   right=tk.Frame(top,bg='#050505'); right.pack(side='right',padx=(10,0))
   self.island_weather=tk.Label(right,text='☁  --°',bg='#050505',fg='#e8e8e8',font=('Segoe UI',9,'bold'))
   self.island_weather.pack(side='top',anchor='e')
   self.island_expand=tk.Label(right,text='⌄',bg='#050505',fg='#777777',font=('Segoe UI',11)); self.island_expand.pack(anchor='e')
   self.island_detail=tk.Frame(shell,bg='#050505')
   self.island_progress=tk.Canvas(self.island_detail,height=3,bg='#242424',highlightthickness=0)
   self.island_progress.pack(fill='x',padx=16,pady=(0,10))
   controls=tk.Frame(self.island_detail,bg='#050505'); controls.pack(fill='x',padx=13,pady=(0,11))
   self.island_detail_text=tk.Label(controls,text='DYNAMIC ISLAND',bg='#050505',fg='#777777',font=('Segoe UI',8,'bold'))
   self.island_detail_text.pack(side='left')
   actions=tk.Frame(controls,bg='#050505'); actions.pack(side='right')
   for label,cmd in [('⏮',lambda:self.media_command('previous')),('Ⅱ',lambda:self.media_command('toggle')),('⏭',lambda:self.media_command('next'))]:
    tk.Button(actions,text=label,command=cmd,bg='#171717',fg='#f5f5f5',activebackground='#303030',activeforeground='#ffffff',relief='flat',bd=0,font=('Segoe UI Symbol',10),width=4,pady=4).pack(side='left',padx=3)
   self.island_expanded=False
   def toggle(event=None):
    self.island_expanded=not self.island_expanded
    if self.island_expanded:
     self.island_detail.pack(fill='x'); self.island_expand.config(text='⌃'); self.animate_island_width(470)
    else:
     self.island_detail.pack_forget(); self.island_expand.config(text='⌄'); self.animate_island_width(360)
   for widget in (win,shell,top,self.island_art,self.island_track,self.island_subtitle,self.island_weather,self.island_expand):widget.bind('<Button-1>',toggle)
   def drag_start(e):win._drag=(e.x_root-win.winfo_x(),e.y_root-win.winfo_y())
   def drag_move(e):
    if hasattr(win,'_drag'):win.geometry(f'+{e.x_root-win._drag[0]}+{e.y_root-win._drag[1]}')
   for widget in (shell,top,self.island_track,self.island_subtitle):
    widget.bind('<Button-3>',drag_start); widget.bind('<B3-Motion>',drag_move)
   self.dynamic_island=win
   self.update_dynamic_island(); self.position_dynamic_island(); win.deiconify(); win.lift()
  except Exception:self.dynamic_island=None
 def animate_island_width(self,target):
  win=getattr(self,'dynamic_island',None)
  if not win:return
  try:
   x=(win.winfo_screenwidth()-target)//2; y=max(0,win.winfo_y()); current=max(360,win.winfo_width())
   step=24 if target>current else -24
   nxt=current+step
   if (step>0 and nxt>=target) or (step<0 and nxt<=target):nxt=target
   win.geometry(f'{nxt}x{win.winfo_reqheight()}+{x}+{y}')
   if nxt!=target:win.after(12,lambda:self.animate_island_width(target))
  except Exception:pass
 def position_dynamic_island(self):
  win=getattr(self,'dynamic_island',None)
  if not win:return
  try:
   win.update_idletasks(); w=470 if getattr(self,'island_expanded',False) else 360; h=win.winfo_reqheight()
   x=(win.winfo_screenwidth()-w)//2; y=12
   win.geometry(f'{w}x{h}+{x}+{y}'); win.attributes('-topmost',True); win.lift()
  except Exception:pass
 def update_dynamic_island(self):
  if not getattr(self,'island_weather',None):return
  weather=getattr(self,'weather',None)
  if weather and self.cfg.get('dynamic_island_weather',True):
   code=weather.get('code',0)
   icon='❄' if code in (71,73,75,77,85,86) else ('☂' if code in (51,53,55,61,63,65,80,81,82) else ('⚡' if code in (95,96,99) else ('≋' if code in (45,48) else '☀')))
   self.island_weather.config(text=f'{icon} {weather.get("temp","--")}°')
  else:self.island_weather.config(text='☁ --°')
  title=getattr(self,'media_title','') or ''
  artist=getattr(self,'media_artist','') or ''
  source=getattr(self,'media_source','') or ''
  if not self.cfg.get('dynamic_island_music',True):title='';artist='';source=''
  if title:
   self.island_track.config(text=title[:38]+'…' if len(title)>39 else title)
   subtitle=artist or source or 'СЕЙЧАС ИГРАЕТ'
   self.island_subtitle.config(text=subtitle[:46])
   self.island_art.config(text='♫',bg='#29203a',fg='#d8b8ff')
  else:
   self.island_track.config(text='Нет активного воспроизведения')
   self.island_subtitle.config(text='TUFF  •  MEDIA CENTER')
   self.island_art.config(text='TUFF',bg='#171717',fg='#ffffff')
  if getattr(self,'dynamic_island',None):self.position_dynamic_island()
 def _get_media_session(self, manager):
  """Choose a playing Windows media session, falling back to the most recent session with metadata."""
  sessions=[]
  try:sessions=list(manager.get_sessions())
  except Exception:pass
  try:
   current=manager.get_current_session()
   if current and all(current is not item for item in sessions):sessions.insert(0,current)
  except Exception:pass
  best=None; best_score=-1
  for session in sessions:
   try:
    info=session.get_playback_info()
    status=str(getattr(info,'playback_status','')).upper()
    score=3 if 'PLAYING' in status else (1 if 'PAUSED' in status else 0)
    if score>best_score:best=session;best_score=score
   except Exception:continue
  return best
 def media_command(self,action):
  """Send transport commands to the currently playing Windows media session."""
  def worker():
   try:
    import asyncio
    from winrt.windows.media.control import GlobalSystemMediaTransportControlsSessionManager as Manager
    async def send():
     manager=await Manager.request_async(); session=self._get_media_session(manager)
     if not session:return False
     controls=session.get_playback_info().controls
     if action=='previous' and controls.is_previous_enabled: await session.try_skip_previous_async()
     elif action=='next' and controls.is_next_enabled: await session.try_skip_next_async()
     elif action=='toggle':
      status=str(getattr(session.get_playback_info(),'playback_status','')).upper()
      if 'PLAYING' in status and controls.is_pause_enabled: await session.try_pause_async()
      elif controls.is_play_enabled: await session.try_play_async()
     return True
    asyncio.run(send())
   except Exception:pass
  threading.Thread(target=worker,daemon=True).start()
 def poll_media_session(self):
  """Poll all Windows media sessions so browser and desktop players can be detected."""
  def worker():
   title=artist=source=''
   try:
    import asyncio
    from winrt.windows.media.control import GlobalSystemMediaTransportControlsSessionManager as Manager
    async def read_session():
     manager=await Manager.request_async(); session=self._get_media_session(manager)
     if not session:return ('','','')
     props=await session.try_get_media_properties_async()
     name=(getattr(props,'title','') or '').strip()
     by=(getattr(props,'artist','') or '').strip()
     app=(getattr(session,'source_app_user_model_id','') or '').strip()
     return name,by,app.rsplit('.',1)[-1] if app else ''
    title,artist,source=asyncio.run(read_session())
   except Exception:pass
   def done():
    self.media_title=title;self.media_artist=artist;self.media_source=source
    # Keep a combined compatibility field for other TUFF components.
    self.media_track=(artist+' — '+title).strip(' — ')
    self.update_dynamic_island()
    self.root.after(2200,self.poll_media_session)
   try:self.root.after(0,done)
   except Exception:pass
  threading.Thread(target=worker,daemon=True).start()
 def startup_greeting_fallback(self):
  # Weather normally speaks first; this fallback guarantees an audible greeting
  # even when the network/weather provider is unavailable on startup.
  if not self.voice_enabled or self.welcome_spoken or self.welcome_started:
   return
  city=(self.cfg.get('city') or '').strip()
  if city:
   text=f"Приветик! Рада тебя видеть в Тафф. Сейчас загружу погоду для города {city}. Хорошей игры!"
  else:
   text="Приветик! Рада тебя видеть в Тафф. Хорошей игры!"
  self.speak_text(text,mark_welcome=True)
 def speak_welcome(self,weather):
  if os.name!='nt' or not self.voice_enabled or self.welcome_spoken or self.welcome_started:return
  condition=weather.get('desc','погода')
  if condition:condition=condition[:1].lower()+condition[1:]
  temperature=weather.get('temp')
  if temperature is None:return
  city=weather.get('city') or 'вашем городе'
  spoken=f"Приветик! Рада тебя видеть в Тафф. В городе {city} сейчас {condition}, температура {temperature} градусов. Хорошей игры!"
  self.speak_text(spoken,mark_welcome=True)
 def speak_text(self,spoken,mark_welcome=False):
  if os.name!='nt':
   if hasattr(self,'voice_status'):
    self.voice_status.config(text='Голосовое приветствие доступно только в Windows.',fg='#ff8a9b')
   return
  if mark_welcome:self.welcome_started=True
  def worker():
   ok=False; error=''; selected=''
   wav_path=None
   try:
    # Prefer the bundled Russian female Piper voice. It does not depend on Microsoft voices.
    base=getattr(sys,'_MEIPASS',os.path.dirname(os.path.abspath(__file__)))
    model_path=os.path.join(base,'voices','ru_RU-irina-medium.onnx')
    if os.path.isfile(model_path):
     import wave, winsound
     from piper import PiperVoice, SynthesisConfig
     voice=PiperVoice.load(model_path)
     wav_path=os.path.join(tempfile.gettempdir(),f'tuff_voice_{os.getpid()}_{threading.get_ident()}.wav')
     config=SynthesisConfig(volume=1.0,length_scale=1.12,noise_scale=0.72,noise_w_scale=0.85,normalize_audio=True)
     with wave.open(wav_path,'wb') as wav_file:
      voice.synthesize_wav(spoken,wav_file,syn_config=config)
     winsound.PlaySound(wav_path,winsound.SND_FILENAME)
     selected='Piper • Ирина (русский, женский)'
     ok=True
    else:
     raise FileNotFoundError('Не найдена встроенная модель женского голоса Piper.')
   except Exception as piper_exc:
    # Keep a system-voice fallback so speech still works if Piper runtime fails.
    try:
     encoded=__import__('base64').b64encode(spoken.encode('utf-8')).decode('ascii')
     ps=('$ErrorActionPreference=\'Stop\'; '
         '$text=[Text.Encoding]::UTF8.GetString([Convert]::FromBase64String(\''+encoded+'\')); '
         'Add-Type -AssemblyName System.Speech; '
         '$s=New-Object System.Speech.Synthesis.SpeechSynthesizer; '
         '$voices=@($s.GetInstalledVoices() | Where-Object { $_.Enabled }); '
         '$femaleRu=@($voices | Where-Object { $_.VoiceInfo.Gender -eq \'Female\' -and $_.VoiceInfo.Culture.Name -like \'ru*\' }); '
         'if($femaleRu.Count -gt 0){$chosen=$femaleRu[0]} '
         'else { throw \'Не установлен русский женский голос Windows.\' }; '
         '$s.SelectVoice($chosen.VoiceInfo.Name); $s.Rate=-1; $s.Volume=100; $s.SetOutputToDefaultAudioDevice(); '
         'Write-Output (\'TUFF_VOICE:\'+$chosen.VoiceInfo.Name); '
         'try { $s.Speak($text) } finally { $s.Dispose() }')
     result=subprocess.run(['powershell.exe','-NoLogo','-NoProfile','-NonInteractive','-STA','-ExecutionPolicy','Bypass','-Command',ps],capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=45,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
     ok=result.returncode==0
     output=(result.stdout or '').strip()
     selected=next((line.split('TUFF_VOICE:',1)[1].strip() for line in output.splitlines() if 'TUFF_VOICE:' in line),'')
     if not ok:error=(result.stderr or output or str(piper_exc)).strip()[-500:]
    except Exception as exc:error=str(exc)
   finally:
    if wav_path:
     try:os.remove(wav_path)
     except Exception:pass
   def finish():
    if mark_welcome:
     self.welcome_spoken=bool(ok)
     self.welcome_started=False
    if hasattr(self,'voice_status'):
     self.voice_status.config(text=('Голос воспроизведён: '+selected if selected else 'Голос успешно воспроизведён.') if ok else 'Не удалось воспроизвести голос: '+error,fg='#75e6a3' if ok else '#ff8a9b')
   try:self.root.after(0,finish)
   except Exception:pass
  threading.Thread(target=worker,daemon=True).start()
 def test_welcome_voice(self):
  if self.weather:
   w=self.weather; condition=w.get('desc','погода').lower(); city=w.get('city') or 'вашем городе'; temp=w.get('temp','')
   self.speak_text(f"Приветик! Рада тебя видеть в Тафф. В городе {city} сейчас {condition}, температура {temp} градусов. Хорошей игры!")
  else:
   city=(self.cfg.get('city') or '').strip()
   msg=(f"Приветик! Рада тебя видеть в Тафф. Сейчас загружу погоду для города {city}. Хорошей игры!" if city else "Приветик! Рада тебя видеть в Тафф. Хорошей игры!")
   self.speak_text(msg)
 def format_session(self):
  seconds=max(0,int(time.monotonic()-self.session_started))
  hours,rem=divmod(seconds,3600); minutes,secs=divmod(rem,60)
  return f"{hours:02d}:{minutes:02d}:{secs:02d}"
 def get_pc_info(self):
  def ram_info():
   total=available=0
   if os.name=='nt':
    try:
     import ctypes
     class MEMORYSTATUSEX(ctypes.Structure):
      _fields_=[('dwLength',ctypes.c_ulong),('dwMemoryLoad',ctypes.c_ulong),('ullTotalPhys',ctypes.c_ulonglong),('ullAvailPhys',ctypes.c_ulonglong),('ullTotalPageFile',ctypes.c_ulonglong),('ullAvailPageFile',ctypes.c_ulonglong),('ullTotalVirtual',ctypes.c_ulonglong),('ullAvailVirtual',ctypes.c_ulonglong),('ullAvailExtendedVirtual',ctypes.c_ulonglong)]
     m=MEMORYSTATUSEX(); m.dwLength=ctypes.sizeof(m)
     if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)):
      total=m.ullTotalPhys; available=m.ullAvailPhys
    except Exception:pass
   if not total:
    try:
     total=os.sysconf('SC_PAGE_SIZE')*os.sysconf('SC_PHYS_PAGES')
     available=os.sysconf('SC_PAGE_SIZE')*os.sysconf('SC_AVPHYS_PAGES')
    except Exception:pass
   return total,available
  def gb(n):return f"{n/(1024**3):.1f} GB" if n else "—"
  cpu=platform.processor().strip() or "—"
  if os.name=='nt':
   try:
    import winreg
    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as k:
     cpu=winreg.QueryValueEx(k,"ProcessorNameString")[0].strip()
   except Exception:pass
  total,avail=ram_info()
  try:
   import psutil
   core_text=f"{psutil.cpu_count(logical=False) or '—'} / {psutil.cpu_count(logical=True) or os.cpu_count() or '—'}"
  except Exception:core_text=str(os.cpu_count() or '—')
  disk_text="—"
  try:
   du=shutil.disk_usage(os.environ.get('SystemDrive','C:')+os.sep if os.name=='nt' else '/')
   disk_text=f"{gb(du.free)} free / {gb(du.total)}"
  except Exception:pass
  screen="—"
  try:screen=f"{self.root.winfo_screenwidth()} × {self.root.winfo_screenheight()}"
  except Exception:pass
  gpu="—"
  if os.name=='nt':
   try:
    ps="(Get-CimInstance Win32_VideoController | Select-Object -ExpandProperty Name) -join ', '"
    result=subprocess.run(["powershell","-NoProfile","-Command",ps],capture_output=True,text=True,timeout=4,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    if result.returncode==0 and result.stdout.strip():gpu=result.stdout.strip().replace('\r','').replace('\n',', ')
   except Exception:pass
  return (f"{self.tr('os')}: {platform.system()} {platform.release()}\n"
          f"{self.tr('cpu')}: {cpu}\n"
          f"{self.tr('cores')}: {core_text}\n"
          f"{self.tr('ram')}: {gb(total)} total / {gb(avail)} free\n"
          f"{self.tr('gpu')}: {gpu}\n"
          f"{self.tr('arch')}: {platform.machine()}\n"
          f"{self.tr('disk')}: {disk_text}\n"
          f"{self.tr('screen')}: {screen}\n"
          f"{self.tr('device')}: {socket.gethostname()}")

 def utilities_page(self):
  c=self.card(self.body,self.tr('utilities_title'),self.tr('utilities_sub')); c.pack(fill='x',pady=(0,14))
  for name,key,desc,url in [('Steam','steam_path','steam_desc','https://store.steampowered.com/'),('Discord','discord_path','discord_desc','https://discord.com/app/')]:
   r=tk.Frame(c,bg=PANEL); r.pack(fill='x',padx=18,pady=11); left=tk.Frame(r,bg=PANEL); left.pack(side='left',fill='x',expand=True); tk.Label(left,text=name,bg=PANEL,fg=WHITE,font=('Segoe UI',10,'bold')).pack(anchor='w'); tk.Label(left,text=self.tr(desc),bg=PANEL,fg=MUTED,font=('Segoe UI',9)).pack(anchor='w'); self.btn(r,self.tr('launch'),lambda k=key,u=url:self.launch(k,u)).pack(side='right')
  tk.Label(self.body,text=self.tr('safe'),bg=BG,fg=DIM,font=('Segoe UI',8)).pack(anchor='w',pady=8)
 def launch(self,key,url):
  path=self.cfg.get(key,'').strip()
  if path and os.path.isfile(path):
   try:
    if sys.platform=='win32':
     if os.path.basename(path).lower()=='update.exe':subprocess.Popen([path,'--processStart','Discord.exe'])
     else:os.startfile(path)
    else:subprocess.Popen([path])
   except Exception as e:messagebox.showerror('TUFF',str(e))
  elif path:messagebox.showwarning('TUFF',self.tr('missing'))
  else:messagebox.showinfo('TUFF',self.tr('no_path')); webbrowser.open(url)
 def row(self,parent,title,desc,action,cmd):
  r=tk.Frame(parent,bg=PANEL); r.pack(fill='x',padx=18,pady=10); l=tk.Frame(r,bg=PANEL); l.pack(side='left',fill='x',expand=True); tk.Label(l,text=title,bg=PANEL,fg=WHITE,font=('Segoe UI',10,'bold')).pack(anchor='w'); tk.Label(l,text=desc,bg=PANEL,fg=MUTED,font=('Segoe UI',9)).pack(anchor='w',pady=(3,0)); self.btn(r,action,cmd).pack(side='right')
 def optimizer_page(self):
  c=self.card(self.body,'TUFF CLEANER','Сканирование и очистка Windows Temp, пользовательской папки %TEMP% и Prefetch. Заблокированные системные файлы будут пропущены.'); c.pack(fill='x',pady=(0,14))
  self.clean_vars={}
  for key,label,path in [('win_temp','Windows Temp',os.path.join(os.environ.get('WINDIR',r'C:\Windows'),'Temp')),('user_temp','Пользовательская папка %TEMP%',tempfile.gettempdir()),('prefetch','Prefetch (не рекомендуется чистить регулярно)',os.path.join(os.environ.get('WINDIR',r'C:\Windows'),'Prefetch'))]:
   v=tk.BooleanVar(value=(key!='prefetch')); self.clean_vars[key]=v
   tk.Checkbutton(c,text=f'{label}  —  {path}',variable=v,bg=PANEL,fg=WHITE,selectcolor=PANEL2,activebackground=PANEL,activeforeground=WHITE,anchor='w',wraplength=760).pack(fill='x',padx=18,pady=5)
  self.clean_result=tk.Label(c,text='Нажми «Сканировать», чтобы оценить объём доступных файлов.',bg=PANEL,fg=MUTED,font=('Segoe UI',9)); self.clean_result.pack(anchor='w',padx=18,pady=10)
  rr=tk.Frame(c,bg=PANEL); rr.pack(anchor='w',padx=18,pady=(0,16)); self.btn(rr,'СКАНИРОВАТЬ',self.scan_temp).pack(side='left',padx=(0,8)); self.btn(rr,'ОЧИСТИТЬ ВЫБРАННОЕ',self.clean_temp,True).pack(side='left')
  c2=self.card(self.body,'ИНСТРУМЕНТЫ WINDOWS','Дополнительные системные панели.'); c2.pack(fill='x')
  for a,b,u in [('storage','storage_d','ms-settings:storagesense'),('startup','startup_d','ms-settings:startupapps'),('display','display_d','ms-settings:display')]:self.row(c2,self.tr(a),self.tr(b),self.tr('open_settings'),lambda x=u:self.open_uri(x))

 def scan_temp(self):
  paths=[]
  if self.clean_vars['win_temp'].get():paths.append(os.path.join(os.environ.get('WINDIR',r'C:\Windows'),'Temp'))
  if self.clean_vars['user_temp'].get():paths.append(tempfile.gettempdir())
  if self.clean_vars['prefetch'].get():paths.append(os.path.join(os.environ.get('WINDIR',r'C:\Windows'),'Prefetch'))
  total=0; count=0
  for base in paths:
   if not os.path.isdir(base):continue
   for root,dirs,files in os.walk(base):
    for name in files:
     fp=os.path.join(root,name)
     try:total+=os.path.getsize(fp); count+=1
     except OSError:pass
  self.clean_result.config(text=f'Найдено файлов: {count} • Потенциально: {total/1024/1024:.1f} MB. Некоторые файлы могут быть заняты Windows.')
 def clean_temp(self):
  paths=[]
  if self.clean_vars['win_temp'].get():paths.append(os.path.join(os.environ.get('WINDIR',r'C:\Windows'),'Temp'))
  if self.clean_vars['user_temp'].get():paths.append(tempfile.gettempdir())
  if self.clean_vars['prefetch'].get():paths.append(os.path.join(os.environ.get('WINDIR',r'C:\Windows'),'Prefetch'))
  if not paths:messagebox.showinfo('TUFF','Ничего не выбрано.');return
  if self.clean_vars['prefetch'].get() and not messagebox.askyesno('TUFF','Очистка Prefetch обычно не ускоряет Windows и может временно замедлить запуск приложений. Продолжить?'):return
  if not messagebox.askyesno('TUFF','Удалить доступные временные файлы из выбранных папок? Заблокированные файлы будут пропущены.'):return
  removed=0; freed=0; skipped=0
  for base in paths:
   if not os.path.isdir(base):continue
   for root,dirs,files in os.walk(base,topdown=False):
    for name in files:
     fp=os.path.join(root,name)
     try:
      size=os.path.getsize(fp); os.remove(fp); removed+=1; freed+=size
     except OSError:skipped+=1
    for name in dirs:
     dp=os.path.join(root,name)
     try:os.rmdir(dp)
     except OSError:pass
  self.clean_result.config(text=f'Удалено: {removed} файлов • Освобождено: {freed/1024/1024:.1f} MB • Пропущено: {skipped}')
 def bundled_ai_setup_path(self):
  base=os.path.dirname(sys.executable) if getattr(sys,'frozen',False) else os.path.dirname(os.path.abspath(__file__))
  return base,os.path.join(base,'setup_ai.bat')
 def ai_model_ready(self):
  ollama=self.find_ollama()
  if not ollama:return False
  base,_=self.bundled_ai_setup_path()
  model_file=os.path.join(base,'AI','model.txt')
  try:
   with open(model_file,encoding='utf-8-sig') as f:model=f.read().strip()
   if not model:return False
   name,_,tag=model.partition(':')
   tag=tag or 'latest'
   manifest=os.path.join(os.environ.get('USERPROFILE',os.path.expanduser('~')),'.ollama','models','manifests','registry.ollama.ai','library',name,tag)
   return os.path.isfile(manifest)
  except Exception:return False
 def run_bundled_ai_setup(self,ask=False):
  base,setup=self.bundled_ai_setup_path()
  if not os.path.isfile(setup):
   messagebox.showwarning('TUFF AI','Встроенный комплект ИИ не найден. Запусти build.bat из исходной папки, чтобы собрать полный комплект.')
   return
  if ask and not messagebox.askyesno('TUFF AI','Установить Ollama и локальную модель из комплекта TUFF? Это может занять несколько минут.'):
   return
  try:subprocess.Popen(['cmd','/c','start','"TUFF AI Setup"',setup],cwd=base)
  except Exception as e:messagebox.showerror('TUFF AI',f'Не удалось запустить установщик: {e}')
 def offer_bundled_ai_setup(self):
  if os.name!='nt' or self.ai_model_ready():return
  _,setup=self.bundled_ai_setup_path()
  if os.path.isfile(setup):self.run_bundled_ai_setup(ask=True)
 def ai_page(self):
  c=self.card(self.body,'TUFF AI — LOCAL MODE','ИИ работает на твоём ПК через локальную модель. Без OpenAI, API-ключей, аккаунтов и облачных запросов.'); c.pack(fill='both',expand=True)
  info=tk.Label(c,text='Локальный ИИ и модель входят в комплект сборки. При первом запуске TUFF предложит развернуть их на этом ПК.',bg=PANEL,fg=MUTED,font=('Segoe UI',8),wraplength=790,justify='left'); info.pack(anchor='w',padx=18,pady=(8,4))
  bar=tk.Frame(c,bg=PANEL); bar.pack(fill='x',padx=18,pady=(4,4))
  self.ai_status=tk.Label(bar,text='Проверяю локальный движок…',bg=PANEL,fg=CYAN,font=('Segoe UI',9)); self.ai_status.pack(side='left',fill='x',expand=True)
  self.btn(bar,'ОБНОВИТЬ МОДЕЛИ',self.local_ai_refresh).pack(side='right')
  modelrow=tk.Frame(c,bg=PANEL); modelrow.pack(fill='x',padx=18,pady=(4,8))
  tk.Label(modelrow,text='ЛОКАЛЬНАЯ МОДЕЛЬ',bg=PANEL,fg=WHITE,font=('Segoe UI',8,'bold')).pack(side='left',padx=(0,8))
  self.ai_model_var=tk.StringVar(value=self.cfg.get('local_ai_model',''))
  self.ai_model_menu=tk.OptionMenu(modelrow,self.ai_model_var,self.ai_model_var.get() or 'Модели ещё не найдены')
  self.ai_model_menu.config(bg=PANEL2,fg=WHITE,activebackground=PANEL2,activeforeground=WHITE,relief='flat',highlightthickness=0)
  self.ai_model_menu['menu'].config(bg=PANEL2,fg=WHITE)
  self.ai_model_menu.pack(side='left')
  self.btn(modelrow,'СКАЧАТЬ ПОДХОДЯЩУЮ МОДЕЛЬ',self.local_ai_install_model,True).pack(side='right')
  self.ai_log=tk.Text(c,height=13,bg=PANEL2,fg=WHITE,insertbackground=WHITE,relief='flat',wrap='word',font=('Segoe UI',10),padx=12,pady=10)
  self.ai_log.pack(fill='both',expand=True,padx=18,pady=10)
  if not self.ai_transcript:
   self.ai_log.insert('end','TUFF AI работает локально на твоём ПК.\n\nМодель поставляется вместе со сборкой. Если Ollama ещё не установлена на этом ПК, TUFF предложит установить её из комплекта.\n\nКоманды Windows (Steam, игры, настройки) продолжают выполняться локально.\n\n')
  else:
   for who,msg in self.ai_transcript:self.ai_log.insert('end',f'{who}: {msg}\n\n')
  actions=tk.Frame(c,bg=PANEL); actions.pack(fill='x',padx=18,pady=(0,8))
  self.btn(actions,'УСТАНОВИТЬ ИИ ИЗ КОМПЛЕКТА',lambda:self.run_bundled_ai_setup(ask=True),True).pack(side='left')
  self.btn(actions,'РЕКОМЕНДАЦИЯ ДЛЯ МОЕГО ПК',self.local_ai_recommend).pack(side='left',padx=8)
  rr=tk.Frame(c,bg=PANEL); rr.pack(fill='x',padx=18,pady=(0,16))
  self.ai_entry=tk.Entry(rr,bg=PANEL2,fg=WHITE,insertbackground=WHITE,relief='flat',font=('Segoe UI',10)); self.ai_entry.pack(side='left',fill='x',expand=True,ipady=10,padx=(0,8)); self.ai_entry.bind('<Return>',lambda e:self.ai_send())
  self.ai_send_button=self.btn(rr,'ОТПРАВИТЬ',self.ai_send,True); self.ai_send_button.pack(side='right')
  self.root.after(150,self.local_ai_refresh)
 def select_local_ai_model(self,name):
  self.ai_model_var.set(name)
  self.cfg['local_ai_model']=name
  try:
   os.makedirs(os.path.dirname(CONFIG),exist_ok=True)
   with open(CONFIG,'w',encoding='utf-8') as f:json.dump(self.cfg,f,ensure_ascii=False,indent=2)
  except Exception:pass
 def local_ai_recommend(self):
  total=self.get_total_ram_gb()
  if total < 8: model='qwen2.5:0.5b'
  elif total < 12: model='qwen2.5:1.5b'
  elif total < 24: model='qwen2.5:3b'
  elif total < 40: model='qwen2.5:7b'
  else: model='qwen2.5:14b'
  if getattr(self,'ai_model_var',None):self.ai_model_var.set(model)
  messagebox.showinfo('TUFF AI',f'По объёму оперативной памяти ({total:.1f} ГБ) рекомендую {model}. Ollama автоматически использует доступные CPU/GPU ресурсы. Если видеопамяти мало, модель может работать медленнее.')
 def get_total_ram_gb(self):
  try:
   import ctypes
   class M(ctypes.Structure):
    _fields_=[('dwLength',ctypes.c_ulong),('dwMemoryLoad',ctypes.c_ulong),('ullTotalPhys',ctypes.c_ulonglong),('ullAvailPhys',ctypes.c_ulonglong),('ullTotalPageFile',ctypes.c_ulonglong),('ullAvailPageFile',ctypes.c_ulonglong),('ullTotalVirtual',ctypes.c_ulonglong),('ullAvailVirtual',ctypes.c_ulonglong),('ullAvailExtendedVirtual',ctypes.c_ulonglong)]
   m=M(); m.dwLength=ctypes.sizeof(m)
   if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)):return m.ullTotalPhys/(1024**3)
  except Exception:pass
  try:
   import psutil
   return psutil.virtual_memory().total/(1024**3)
  except Exception:return 8.0
 def find_ollama(self):
  path=shutil.which('ollama')
  if path:return path
  for candidate in [os.path.join(os.environ.get('LOCALAPPDATA',''), 'Programs','Ollama','ollama.exe'),r'C:\Program Files\Ollama\ollama.exe']:
   if candidate and os.path.isfile(candidate):return candidate
  return None
 def local_ai_refresh(self):
  if not getattr(self,'ai_status',None):return
  self.ai_status.config(text='Ищу модели на этом компьютере…',fg=CYAN)
  def worker():
   try:
    req=urllib.request.Request('http://127.0.0.1:11434/api/tags')
    with urllib.request.urlopen(req,timeout=3) as r:data=json.loads(r.read().decode('utf-8'))
    models=[m.get('name','') for m in data.get('models',[]) if m.get('name')]
    def done():
     if not getattr(self,'ai_model_menu',None) or not self.ai_model_menu.winfo_exists():return
     self.ai_models=models
     menu=self.ai_model_menu['menu']; menu.delete(0,'end')
     for name in models:menu.add_command(label=name,command=lambda v=name:self.select_local_ai_model(v))
     current=self.ai_model_var.get()
     if current not in models and models:self.ai_model_var.set(models[0])
     if models:self.ai_status.config(text=f'Локальный движок доступен • моделей: {len(models)}',fg='#75e6a3')
     else:self.ai_status.config(text='Ollama запущен, но моделей пока нет. Скачай подходящую модель.',fg='#ffcf70')
    self.root.after(0,done)
   except Exception:
    def fail():
     if self.ai_status.winfo_exists():self.ai_status.config(text='Локальный движок не отвечает. Установи и запусти Ollama.',fg='#ffcf70')
    try:self.root.after(0,fail)
    except Exception:pass
  threading.Thread(target=worker,daemon=True).start()
 def local_ai_install_model(self):
  ollama=self.find_ollama()
  if not ollama:
   messagebox.showinfo('TUFF AI','Сначала установи Ollama. После установки вернись сюда и нажми эту кнопку ещё раз.')
   webbrowser.open('https://ollama.com/download/windows');return
  total=self.get_total_ram_gb()
  model='qwen2.5:0.5b' if total<8 else 'qwen2.5:1.5b' if total<12 else 'qwen2.5:3b' if total<24 else 'qwen2.5:7b' if total<40 else 'qwen2.5:14b'
  if getattr(self,'ai_model_var',None):self.ai_model_var.set(model)
  if getattr(self,'ai_status',None):self.ai_status.config(text=f'Загружаю {model}. Это может занять несколько минут…',fg=CYAN)
  def worker():
   try:
    result=subprocess.run([ollama,'pull',model],capture_output=True,text=True,timeout=3600,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    ok=result.returncode==0; detail=(result.stdout or result.stderr or '').strip()[-500:]
    msg=f'Модель {model} установлена. Можно общаться локально.' if ok else f'Не удалось скачать модель. {detail}'
    def done():
     if getattr(self,'ai_status',None) and self.ai_status.winfo_exists():self.ai_status.config(text=msg,fg='#75e6a3' if ok else '#ff8a9b')
     if ok:self.local_ai_refresh()
    self.root.after(0,done)
   except Exception as exc:
    error_text=str(exc)
    try:self.root.after(0,lambda:self.ai_status.config(text=f'Ошибка загрузки модели: {error_text}',fg='#ff8a9b') if self.ai_status.winfo_exists() else None)
    except Exception:pass
  threading.Thread(target=worker,daemon=True).start()
 def ai_say(self,who,msg):
  self.ai_transcript.append((who,msg))
  log=getattr(self,'ai_log',None)
  try:
   if log and log.winfo_exists():
    log.insert('end',f'{who}: {msg}\n\n'); log.see('end')
  except tk.TclError:pass
 def ai_send(self):
  if getattr(self,'ai_busy',False):return
  text=self.ai_entry.get().strip()
  if not text:return
  self.ai_entry.delete(0,'end'); self.ai_say('Ты',text); q=text.lower()
  if any(w in q for w in ('серые обои','серый фон','grey wallpaper','gray wallpaper')):
   if os.name!='nt':self.ai_say('TUFF AI','Изменение обоев доступно только в Windows.');return
   path=os.path.join(os.environ.get('APPDATA',''), 'TUFF','solid_gray.bmp'); os.makedirs(os.path.dirname(path),exist_ok=True)
   try:
    try:
     from PIL import Image
     Image.new('RGB',(1920,1080),(110,110,110)).save(path)
    except ImportError:
     import struct
     w,h=1920,1080; row=((w*3+3)//4)*4; data=bytes((110,110,110))*w+b'\x00'*(row-w*3); pixels=data*h
     with open(path,'wb') as f:f.write(b'BM'+struct.pack('<IHHI',54+len(pixels),0,0,54)+struct.pack('<IIIHHIIIIII',40,w,h,1,24,0,len(pixels),2835,2835,0,0)+pixels)
    import ctypes; ctypes.windll.user32.SystemParametersInfoW(20,0,path,3); self.ai_say('TUFF AI','Готово: установил однотонные серые обои.')
   except Exception as e:self.ai_say('TUFF AI',f'Не удалось изменить обои: {e}')
  elif 'cs2' in q or 'counter-strike' in q or 'контр-страйк' in q:
   self.launch_cs2(); self.ai_say('TUFF AI','Отправил запрос на запуск Counter-Strike 2 через Steam.')
  elif 'rust' in q or 'раст' in q:
   self.open_uri('steam://rungameid/252490'); self.ai_say('TUFF AI','Отправил запрос на запуск Rust через Steam.')
  elif 'rob run' in q or 'роб ран' in q or 'робран' in q:
   self.launch_rob_run(); self.ai_say('TUFF AI','Отправил запрос на запуск ROB RUN через Steam.')
  elif 'minecraft' in q or 'майнкрафт' in q:
   self.open_uri('minecraft://'); self.ai_say('TUFF AI','Передал запрос зарегистрированному лаунчеру Minecraft.')
  elif 'steam' in q or 'дискорд' in q or 'discord' in q:
   key='steam_path' if 'steam' in q else 'discord_path'; url='https://store.steampowered.com/' if key=='steam_path' else 'https://discord.com/app/'; self.launch(key,url); self.ai_say('TUFF AI','Команда обработана. Если приложение не настроено, открылся его официальный сайт.')
  elif any(w in q for w in ('высокую производительность','high performance','максимальную производительность')):
   self.set_power_scheme('high')
  elif 'сбаланс' in q:self.set_power_scheme('balanced')
  elif 'настройки экрана' in q or 'разрешение' in q:self.open_uri('ms-settings:display'); self.ai_say('TUFF AI','Открыл параметры экрана Windows.')
  elif 'очист' in q and ('temp' in q or 'временн' in q):self.open_uri('ms-settings:storagesense'); self.ai_say('TUFF AI','Открыл встроенные параметры контроля памяти Windows. Удаление временных файлов можно проверить и подтвердить там.')
  else:self.ask_local_ai(text)
 def ask_local_ai(self,user_text):
  model=(self.ai_model_var.get().strip() if getattr(self,'ai_model_var',None) else '') or self.cfg.get('local_ai_model','')
  if not model:
   self.ai_say('TUFF AI','Сначала установи Ollama и локальную модель: открой раздел TUFF AI и нажми «Скачать подходящую модель».');return
  self.ai_busy=True
  if getattr(self,'ai_send_button',None):self.ai_send_button.config(state='disabled',text='ДУМАЮ…')
  self.ai_say('TUFF AI',f'Обрабатываю запрос локально ({model})…')
  history=list(self.ai_history[-16:])+[{'role':'user','content':user_text}]
  def worker():
   try:
    payload=json.dumps({'model':model,'messages':history,'stream':False,'options':{'temperature':0.35}},ensure_ascii=False).encode('utf-8')
    req=urllib.request.Request('http://127.0.0.1:11434/api/chat',data=payload,headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=240) as response:data=json.loads(response.read().decode('utf-8'))
    answer=(data.get('message',{}).get('content') or '').strip() or 'Локальная модель вернула пустой ответ.'
    self.ai_history.extend([{'role':'user','content':user_text},{'role':'assistant','content':answer}])
   except urllib.error.URLError:answer='Не удалось подключиться к локальному Ollama на 127.0.0.1:11434. Проверь, что Ollama установлена и запущена; интернет для самого чата не нужен.'
   except Exception as exc:answer='Ошибка локальной модели: '+str(exc)
   def finish():
    self.ai_busy=False
    try:
     if getattr(self,'ai_send_button',None) and self.ai_send_button.winfo_exists():self.ai_send_button.config(state='normal',text='ОТПРАВИТЬ')
    except tk.TclError:pass
    self.ai_say('TUFF AI',answer)
   try:self.root.after(0,finish)
   except Exception:pass
  threading.Thread(target=worker,daemon=True).start()
 def power_page(self):
  c=self.card(self.body,'TUFF POWER MANAGER','Выбери доступную схему питания Windows. На ноутбуках высокая производительность увеличивает расход батареи и нагрев.'); c.pack(fill='x')
  self.power_status=tk.Label(c,text=self.get_power_scheme(),bg=PANEL,fg=MUTED,font=('Segoe UI',9)); self.power_status.pack(anchor='w',padx=18,pady=8)
  rr=tk.Frame(c,bg=PANEL); rr.pack(anchor='w',padx=18,pady=(4,16))
  self.btn(rr,'СБАЛАНСИРОВАННЫЙ',lambda:self.set_power_scheme('balanced')).pack(side='left',padx=(0,8)); self.btn(rr,'ВЫСОКАЯ ПРОИЗВОДИТЕЛЬНОСТЬ',lambda:self.set_power_scheme('high'),True).pack(side='left',padx=(0,8)); self.btn(rr,'МАКСИМАЛЬНАЯ (ЕСЛИ ДОСТУПНА)',lambda:self.set_power_scheme('ultimate')).pack(side='left')
  self.row(c,'Дополнительные параметры','Откроет системные настройки питания Windows.','ОТКРЫТЬ',lambda:self.open_uri('ms-settings:powersleep'))
 def get_power_scheme(self):
  if os.name!='nt':return 'Управление схемами питания доступно в Windows.'
  try:
   r=subprocess.run(['powercfg','/getactivescheme'],capture_output=True,timeout=5)
   raw=(r.stdout or b'')+(r.stderr or b'')
   output=raw.decode('utf-8','ignore')+' '+raw.decode('mbcs','ignore')
   match=re.search(r'[0-9a-fA-F]{8}-(?:[0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}',output)
   if not match:return 'Активная схема питания определена, название недоступно.'
   guid=match.group(0).lower()
   names={
    '381b4222-f694-41f0-9685-ff5bb260df2e':'Сбалансированная',
    '8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c':'Высокая производительность',
    'e9a42b02-d5df-448d-aa00-03f14749eb61':'Максимальная производительность',
   }
   return 'Активная схема: '+names.get(guid,'Пользовательская схема питания')
  except Exception:return 'Не удалось определить активную схему питания.'
 def set_power_scheme(self,kind):
  if os.name!='nt':messagebox.showwarning('TUFF','Эта функция доступна только в Windows.');return
  guids={'balanced':'381b4222-f694-41f0-9685-ff5bb260df2e','high':'8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c','ultimate':'e9a42b02-d5df-448d-aa00-03f14749eb61'}
  labels={'balanced':'Сбалансированная','high':'Высокая производительность','ultimate':'Максимальная производительность'}
  guid=guids[kind]
  try:
   if kind=='ultimate':
    dup=subprocess.run(['powercfg','/duplicatescheme',guid],capture_output=True,timeout=8)
    raw=(dup.stdout or b'')+(dup.stderr or b'')
    output=raw.decode('utf-8','ignore')+' '+raw.decode('mbcs','ignore')
    match=re.search(r'[0-9a-fA-F]{8}-(?:[0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}',output)
    if dup.returncode==0 and match:guid=match.group(0)
    elif dup.returncode!=0:
     # If already present, try activating the built-in scheme GUID directly.
     pass
   r=subprocess.run(['powercfg','/setactive',guid],capture_output=True,timeout=8)
   if r.returncode!=0:
    messagebox.showwarning('TUFF','Эта схема недоступна на данном устройстве. Попробуй «Высокую производительность».');return
   status='Активная схема: '+labels[kind]
   if hasattr(self,'power_status'):
    try:self.power_status.config(text=status)
    except tk.TclError:pass
   if hasattr(self,'ai_log') and self.page=='ai':self.ai_say('TUFF AI','Включена схема «'+labels[kind]+'».')
   messagebox.showinfo('TUFF','Включена схема: '+labels[kind]+'.')
  except Exception:messagebox.showerror('TUFF','Не удалось изменить схему питания. Запусти TUFF с обычными правами Windows и повтори попытку.')
 def find_cs2_install(self):
  roots=[]
  if os.name=='nt':
   import winreg
   for hive in (winreg.HKEY_CURRENT_USER,winreg.HKEY_LOCAL_MACHINE):
    for key in (r'Software\Valve\Steam',r'Software\WOW6432Node\Valve\Steam'):
     try:
      with winreg.OpenKey(hive,key) as k:
       value,_=winreg.QueryValueEx(k,'SteamPath'); roots.append(os.path.normpath(value))
     except OSError:pass
  roots.extend([os.path.join(os.environ.get('ProgramFiles','C:\\Program Files'),'Steam'),os.path.join(os.environ.get('ProgramFiles(x86)','C:\\Program Files (x86)'),'Steam')])
  seen=set()
  for root in roots:
   root=os.path.normpath(root)
   if root in seen or not os.path.isdir(root):continue
   seen.add(root); libraries=[root]
   vdf=os.path.join(root,'steamapps','libraryfolders.vdf')
   try:
    text=open(vdf,encoding='utf-8',errors='ignore').read()
    libraries.extend(re.findall(r'"path"\s+"([^"]+)"',text))
   except OSError:pass
   for library in libraries:
    manifest=os.path.join(library,'steamapps','appmanifest_730.acf')
    game=os.path.join(library,'steamapps','common','Counter-Strike Global Offensive','game','bin','win64','cs2.exe')
    if os.path.isfile(manifest) and os.path.isfile(game):return game
  return None
 def launch_cs2(self):
  path=self.find_cs2_install()
  try:
   if os.name=='nt':os.startfile('steam://rungameid/730')
   else:webbrowser.open('steam://rungameid/730')
   messagebox.showinfo('TUFF','Запрос на запуск Counter-Strike 2 отправлен через Steam.')
  except Exception as exc:messagebox.showerror('TUFF',f'Не удалось запустить CS2 через Steam: {exc}')
 def find_rob_run_install(self):
  roots=[]
  for key in ('steam_path',):
   path=self.cfg.get(key,'').strip()
   if path:roots.append(os.path.dirname(path))
  roots.extend([os.path.join(os.environ.get('ProgramFiles','C:\\Program Files'),'Steam'),os.path.join(os.environ.get('ProgramFiles(x86)','C:\\Program Files (x86)'),'Steam')])
  seen=set()
  for root in roots:
   root=os.path.normpath(root)
   if root in seen or not os.path.isdir(root):continue
   seen.add(root); libraries=[root]
   vdf=os.path.join(root,'steamapps','libraryfolders.vdf')
   try:
    raw=open(vdf,encoding='utf-8',errors='ignore').read()
    libraries.extend(re.findall(r'"path"\s+"([^"]+)"',raw))
   except OSError:pass
   for library in libraries:
    manifest=os.path.join(library,'steamapps','appmanifest_4262460.acf')
    if os.path.isfile(manifest):
     try:
      raw=open(manifest,encoding='utf-8',errors='ignore').read()
      match=re.search(r'"installdir"\s+"([^"]+)"',raw)
      if match:
       folder=os.path.join(library,'steamapps','common',match.group(1))
       if os.path.isdir(folder):return folder
     except OSError:pass
  return None
 def launch_rob_run(self):
  try:
   if os.name=='nt':os.startfile('steam://rungameid/4262460')
   else:webbrowser.open('steam://rungameid/4262460')
   installed=self.find_rob_run_install()
   if installed:
    messagebox.showinfo('TUFF','Запрос на запуск ROB RUN отправлен в Steam. Игра обнаружена в библиотеке.')
   else:
    messagebox.showinfo('TUFF','Запрос отправлен в Steam. Если ROB RUN ещё не установлен, Steam откроет страницу установки.')
  except Exception as exc:messagebox.showerror('TUFF',f'Не удалось передать запуск ROB RUN в Steam: {exc}')

 def draw_game_art(self,canvas,game,accent):
  canvas.delete('all'); canvas.configure(bg='#0b0716')
  w=canvas.winfo_reqwidth() or 160; h=112
  canvas.create_rectangle(0,0,520,h,fill='#0b0716',outline='')
  for i in range(7):
   canvas.create_line(i*85-20,0,i*85+30,h,fill='#17102a',width=1)
  cx,cy=72,55
  if game=='Rust':
   canvas.create_polygon(35,18,88,10,112,42,99,91,46,96,22,58,fill='#6f321f',outline=accent,width=3)
   canvas.create_text(cx,cy,text='R',fill='#ffe1c9',font=('Segoe UI',42,'bold'))
   canvas.create_line(31,20,104,89,fill='#d98a54',width=2)
  elif game=='Counter-Strike 2':
   canvas.create_polygon(24,18,92,18,112,55,92,92,24,92,7,55,fill='#142a4a',outline=accent,width=3)
   canvas.create_text(cx,cy,text='CS',fill='#e8f4ff',font=('Segoe UI',29,'bold'))
   canvas.create_line(72,20,72,90,fill=accent,width=2); canvas.create_line(34,55,110,55,fill=accent,width=2)
  elif game=='Minecraft':
   canvas.create_polygon(24,28,72,8,120,28,72,50,fill='#75bd48',outline='#b9ee75',width=2)
   canvas.create_polygon(24,28,72,50,72,101,24,77,fill='#4c8f36',outline='#b9ee75',width=2)
   canvas.create_polygon(72,50,120,28,120,77,72,101,fill='#286c36',outline='#b9ee75',width=2)
  else:
   canvas.create_polygon(26,84,47,24,70,53,90,16,112,84,fill='#123c55',outline=accent,width=3)
   canvas.create_text(cx,cy+8,text='RR',fill='#e7fbff',font=('Segoe UI',25,'bold'))
  canvas.create_text(175,54,text=game.upper(),anchor='w',fill=WHITE,font=('Segoe UI',15,'bold'))
  canvas.create_text(175,78,text='GAME PROFILE  /  TUFF',anchor='w',fill=accent,font=('Consolas',8,'bold'))
 def games_page(self):
  intro=self.card(self.body,'GAME LIBRARY','Выбери игру. Карточки оформлены отдельно; запуск передаётся её официальному лаунчеру.'); intro.pack(fill='x',pady=(0,14))
  grid=tk.Frame(self.body,bg=BG); grid.pack(fill='both',expand=True)
  games=[
   ('Rust','Открыть Rust через Steam.','steam://rungameid/252490','#ff8a45','ОТКРЫТЬ RUST'),
   ('Counter-Strike 2','Запуск Counter-Strike 2 через Steam.','cs2','#57b9ff','ЗАПУСТИТЬ CS2'),
   ('Minecraft','Передать запуск установленному Minecraft Launcher.','minecraft://','#78df68','ОТКРЫТЬ MINECRAFT'),
   ('Rob Run','Запуск официальной Steam-версии ROB RUN (AppID 4262460). Игра запускается через Steam вместе с Easy Anti-Cheat.','rob-run', '#b58aff','ЗАПУСТИТЬ ROB RUN'),
  ]
  for index,(name,desc,uri,accent,action) in enumerate(games):
   card=tk.Frame(grid,bg=PANEL,highlightbackground=LINE,highlightthickness=1)
   card.grid(row=index//2,column=index%2,sticky='nsew',padx=(0,10) if index%2==0 else (10,0),pady=8)
   art=tk.Canvas(card,height=112,bg='#0b0716',highlightthickness=0); art.pack(fill='x',padx=1,pady=1)
   self.draw_game_art(art,name,accent)
   tk.Label(card,text=desc,bg=PANEL,fg=MUTED,font=('Segoe UI',9),wraplength=340,justify='left').pack(anchor='w',padx=16,pady=(10,12))
   if name=='Counter-Strike 2':cmd=self.launch_cs2
   elif name=='Rob Run':cmd=self.launch_rob_run
   elif uri:cmd=lambda u=uri:self.open_uri(u)
   else:cmd=None
   b=self.btn(card,action,cmd or (lambda:None),bool(cmd)); b.pack(anchor='w',padx=16,pady=(0,15))
   if not cmd:b.config(state='disabled',bg='#211a2d',fg=DIM,cursor='arrow')
   if name=='Minecraft':
    self.btn(card,'MINECRAFT VISUALS  •  RIGHT SHIFT',self.open_minecraft_visuals,True).pack(anchor='w',padx=16,pady=(0,15))
    self.btn(card,'АВТОУСТАНОВКА В MODS',self.minecraft_auto_install).pack(anchor='w',padx=16,pady=(0,15))
  grid.grid_columnconfigure(0,weight=1); grid.grid_columnconfigure(1,weight=1); grid.grid_rowconfigure(0,weight=1); grid.grid_rowconfigure(1,weight=1)
  foot=tk.Label(self.body,text='CS2: Steam AppID 730  •  Rust: Steam AppID 252490  •  ROB RUN: Steam AppID 4262460  •  TUFF не внедряется в игровые процессы.',bg=BG,fg=DIM,font=('Segoe UI',8)); foot.pack(anchor='w',pady=(8,0))

 def music_page(self):
  # TUFF's own music-studio shell; playback and account access remain on Yandex's official service.
  hero=tk.Frame(self.body,bg='#080808',highlightbackground='#303030',highlightthickness=1)
  hero.pack(fill='x',pady=(0,14))
  art=tk.Canvas(hero,height=170,bg='#080808',highlightthickness=0); art.pack(fill='x',padx=18,pady=(15,4))
  art.create_oval(690,-115,940,135,outline='#454545',width=2); art.create_oval(730,-75,900,95,outline='#303030',width=2)
  art.create_text(24,36,anchor='w',text='TUFF  /  MUSIC STUDIO',fill='#888888',font=('Segoe UI',9,'bold'))
  art.create_text(24,82,anchor='w',text='ТВОЯ МУЗЫКА.',fill='#f5f5f5',font=('Segoe UI',25,'bold'))
  art.create_text(24,119,anchor='w',text='Твоя волна. Твои плейлисты. Твой звук.',fill='#a8a8a8',font=('Segoe UI',11))
  row=tk.Frame(hero,bg='#080808'); row.pack(fill='x',padx=18,pady=(0,18))
  self.btn(row,'▶  МОЯ ВОЛНА',lambda:self.open_music('https://music.yandex.ru/wave'),True).pack(side='left',padx=(0,8))
  self.btn(row,'ОТКРЫТЬ МУЗЫКУ',lambda:self.open_music('https://music.yandex.ru/home')).pack(side='left')
  # Quick destinations use official Yandex Music pages in the same branded WebView window.
  section=tk.Frame(self.body,bg=BG); section.pack(fill='x',pady=(0,12))
  tk.Label(section,text='ТВОЯ МУЗЫКА',bg=BG,fg=WHITE,font=('Segoe UI',12,'bold')).pack(anchor='w',pady=(2,10))
  tiles=[('МОЯ ВОЛНА','Персональная подборка под твой вкус','https://music.yandex.ru/wave','◉'),('ПОИСК','Ищи треки и исполнителей','https://music.yandex.ru/search','⌕'),('ПЛЕЙЛИСТЫ','Твои подборки и сохранённая музыка','https://music.yandex.ru/home','♫'),('ИЗБРАННОЕ','Любимые треки и альбомы','https://music.yandex.ru/collection','♡')]
  grid=tk.Frame(section,bg=BG); grid.pack(fill='x')
  for i,(title,desc,url,glyph) in enumerate(tiles):
   card=tk.Frame(grid,bg='#101010',highlightbackground='#303030',highlightthickness=1); card.grid(row=i//2,column=i%2,sticky='nsew',padx=(0,8) if i%2==0 else (8,0),pady=6)
   tk.Label(card,text=glyph,bg='#101010',fg=WHITE,font=('Segoe UI',22,'bold')).pack(anchor='w',padx=16,pady=(13,4))
   tk.Label(card,text=title,bg='#101010',fg=WHITE,font=('Segoe UI',10,'bold')).pack(anchor='w',padx=16)
   tk.Label(card,text=desc,bg='#101010',fg='#999999',font=('Segoe UI',8),wraplength=310,justify='left').pack(anchor='w',padx=16,pady=(4,10))
   self.btn(card,'ОТКРЫТЬ →',lambda u=url:self.open_music(u)).pack(anchor='w',padx=16,pady=(0,14))
  grid.grid_columnconfigure(0,weight=1); grid.grid_columnconfigure(1,weight=1)
  note=tk.Frame(self.body,bg='#101010',highlightbackground='#303030',highlightthickness=1); note.pack(fill='x',pady=(4,0))
  tk.Label(note,text='АККАУНТ И ВОСПРОИЗВЕДЕНИЕ',bg='#101010',fg=WHITE,font=('Segoe UI',9,'bold')).pack(anchor='w',padx=16,pady=(12,3))
  tk.Label(note,text='Вход выполняется на официальной странице Яндекс Музыки во встроенном окне TUFF. Пароль TUFF не читает. Сессия входа сохраняется в локальном профиле WebView на этом ПК, чтобы не входить заново при каждом запуске. Доступность «Моей волны» и отдельных функций зависит от аккаунта, подписки и региона.',bg='#101010',fg='#999999',font=('Segoe UI',8),wraplength=760,justify='left').pack(anchor='w',padx=16,pady=(0,13))
 def open_music(self,url='https://music.yandex.ru/home'):
  try:
   args=[sys.executable]
   if not getattr(sys,'frozen',False):args.append(os.path.abspath(__file__))
   args.append('--tuff-music-window='+url)
   subprocess.Popen(args,close_fds=True)
  except Exception as e:
   messagebox.showwarning('TUFF MUSIC',f'Не удалось запустить встроенное окно: {e}\nОткрываю Яндекс Музыку в браузере.')
   webbrowser.open(url)

 def open_minecraft_visuals(self):
  win=getattr(self,'mc_visual_window',None)
  if win and win.winfo_exists():
   if win.state()=='normal':win.withdraw()
   else:win.deiconify();win.lift()
   return
  win=tk.Toplevel(self.root); self.mc_visual_window=win; win.title('TUFF • Minecraft Visuals'); win.geometry('520x560'); win.configure(bg=BG); win.attributes('-topmost',True)
  tk.Label(win,text='MINECRAFT VISUALS',bg=BG,fg=WHITE,font=('Segoe UI',17,'bold')).pack(anchor='w',padx=22,pady=(20,4))
  tk.Label(win,text='Открывается по Right Shift • Java 1.21.11',bg=BG,fg=MUTED,font=('Segoe UI',9)).pack(anchor='w',padx=22,pady=(0,15))
  panel=tk.Frame(win,bg=PANEL,highlightbackground=LINE,highlightthickness=1);panel.pack(fill='both',expand=True,padx=18,pady=(0,18))
  self.mc_visual_vars={}
  for key,label,default in [('enabled','Включить Player Boxes',True),('fill','Заливка бокса',True),('nickname','Ник игрока',True),('health','Полоса здоровья',True),('distance','Дистанция',False),('glow','Свечение',False)]:
   var=tk.BooleanVar(value=self.cfg.get('mc_'+key,default));self.mc_visual_vars[key]=var
   tk.Checkbutton(panel,text=label,variable=var,bg=PANEL,fg=WHITE,activebackground=PANEL,activeforeground=WHITE,selectcolor=PANEL2,font=('Segoe UI',10),command=self.save_mc_visual_options).pack(anchor='w',padx=18,pady=6)
  tk.Label(panel,text='Стиль бокса',bg=PANEL,fg=WHITE,font=('Segoe UI',9,'bold')).pack(anchor='w',padx=18,pady=(14,4))
  self.mc_style=tk.StringVar(value=self.cfg.get('mc_style','Filled Box'))
  tk.OptionMenu(panel,self.mc_style,'Filled Box','3D Box','Corner Box','Full Box').pack(anchor='w',padx=18)
  tk.Label(panel,text='Цвет рамки',bg=PANEL,fg=WHITE,font=('Segoe UI',9,'bold')).pack(anchor='w',padx=18,pady=(12,3))
  self.mc_color=tk.StringVar(value=self.cfg.get('mc_color','#7C4DFF'))
  tk.Entry(panel,textvariable=self.mc_color,bg=PANEL2,fg=WHITE,insertbackground=WHITE,relief='flat').pack(anchor='w',padx=18,ipady=6)
  tk.Label(panel,text='Папка игры и установка мода находятся в карточке Minecraft → Игровые профили.',bg=PANEL,fg=MUTED,font=('Segoe UI',8),wraplength=450,justify='left').pack(anchor='w',padx=18,pady=18)
  self.btn(panel,'СОХРАНИТЬ НАСТРОЙКИ',self.save_mc_visual_options,True).pack(anchor='w',padx=18,pady=(0,16))
 def save_mc_visual_options(self):
  for key,var in getattr(self,'mc_visual_vars',{}).items():self.cfg['mc_'+key]=bool(var.get())
  if hasattr(self,'mc_style'):self.cfg['mc_style']=self.mc_style.get()
  if hasattr(self,'mc_color'):self.cfg['mc_color']=self.mc_color.get().strip()
  try:os.makedirs(os.path.dirname(CONFIG),exist_ok=True);json.dump(self.cfg,open(CONFIG,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
  except Exception:pass
 def register_right_shift_hotkey(self):
  if os.name!='nt':return
  try:
   import ctypes
   self._hotkey_user32=ctypes.windll.user32
   if self._hotkey_user32.RegisterHotKey(None,0x5446,0x4000,0xA1):
    self.root.after(120,self.poll_right_shift_hotkey)
  except Exception:pass
 def poll_right_shift_hotkey(self):
  try:
   import ctypes
   class MSG(ctypes.Structure):_fields_=[('hwnd',ctypes.c_void_p),('message',ctypes.c_uint),('wParam',ctypes.c_size_t),('lParam',ctypes.c_ssize_t),('time',ctypes.c_uint),('ptx',ctypes.c_long),('pty',ctypes.c_long)]
   msg=MSG()
   while self._hotkey_user32.PeekMessageW(ctypes.byref(msg),None,0x0312,0x0312,1):
    if msg.message==0x0312 and msg.wParam==0x5446:self.open_minecraft_visuals()
   self.root.after(120,self.poll_right_shift_hotkey)
  except Exception:pass
 def minecraft_auto_install(self):
  found=self.minecraft_candidates()
  if not found:
   messagebox.showwarning('TUFF Visuals','Не нашёл папку TLauncher/.minecraft. Проверь установку TLauncher.');return
  chosen=next((x for x in found if os.path.isdir(os.path.join(x,'mods'))),found[0])
  loader=self.detect_minecraft_loader(chosen)
  if loader not in ('fabric','forge','neoforge'):
   messagebox.showwarning('TUFF Visuals','Игровая папка найдена, но загрузчик Fabric / Forge / NeoForge не определён.');return
  base=getattr(sys,'_MEIPASS',os.path.dirname(os.path.abspath(__file__)))
  candidates=[os.path.join(base,'visuals',f'tuff-visuals-{loader}-1.21.11.jar'),os.path.join(os.path.dirname(os.path.abspath(__file__)),'visuals',f'tuff-visuals-{loader}-1.21.11.jar')]
  jar=next((x for x in candidates if os.path.isfile(x)),None)
  mods=os.path.join(chosen,'mods')
  if not jar:
   messagebox.showinfo('TUFF Visuals','TLauncher найден:\n'+chosen+'\nЗагрузчик: '+loader+'\n\nНо совместимый TUFF Visuals .jar пока не включён в пакет. Папка mods не изменялась. Как только мод будет собран и добавлен в TUFF, эта кнопка установит его автоматически — без выбора файла.');return
  try:
   os.makedirs(mods,exist_ok=True)
   dest=os.path.join(mods,os.path.basename(jar))
   if os.path.exists(dest):messagebox.showinfo('TUFF Visuals','Мод уже установлен:\n'+dest);return
   with open(jar,'rb') as f:header=f.read(4)
   if header!=b'PK\x03\x04':raise RuntimeError('Встроенный файл не является корректным JAR-архивом.')
   shutil.copy2(jar,dest)
   self.cfg['minecraft_game_dir']=chosen
   messagebox.showinfo('TUFF Visuals','Готово! Мод установлен в папку mods:\n'+dest)
  except Exception as e:messagebox.showerror('TUFF Visuals','Не удалось установить мод:\n'+str(e))
 def detect_minecraft_loader(self,path):
  versions=os.path.join(path,'versions'); names=[]
  try:names=os.listdir(versions) if os.path.isdir(versions) else []
  except Exception:pass
  joined=' '.join(names).lower()
  if 'neoforge' in joined:return 'neoforge'
  if 'fabric' in joined:return 'fabric'
  if 'forge' in joined:return 'forge'
  return ''
 def minecraft_candidates(self):
  """Find common TLauncher/Minecraft game directories without changing files."""
  roots=[]
  appdata=os.environ.get('APPDATA','')
  local=os.environ.get('LOCALAPPDATA','')
  home=os.path.expanduser('~')
  for p in [os.path.join(appdata,'.minecraft'),os.path.join(appdata,'.tlauncher'),os.path.join(appdata,'TLauncher'),os.path.join(local,'TLauncher'),os.path.join(home,'.minecraft'),os.path.join(home,'TLauncher','.minecraft')]:
   if p and os.path.isdir(p) and p not in roots:roots.append(p)
  # TLauncher profiles may point to a custom gameDir in launcher_profiles.json.
  for base in list(roots):
   profile=os.path.join(base,'launcher_profiles.json')
   try:
    data=json.load(open(profile,encoding='utf-8'))
    for item in data.get('profiles',{}).values():
     gd=item.get('gameDir')
     if gd and os.path.isdir(os.path.expandvars(gd)):
      gd=os.path.abspath(os.path.expandvars(gd))
      if gd not in roots:roots.append(gd)
   except Exception:pass
  return roots
 def minecraft_page(self):
  c=self.card(self.body,'MINECRAFT JAVA 1.21.11','TLauncher auto-detection · Fabric / Forge / NeoForge · установка в папку mods'); c.pack(fill='x',pady=(0,12))
  inner=tk.Frame(c,bg=PANEL); inner.pack(fill='x',padx=18,pady=(0,16))
  self.mc_dir=tk.StringVar(value=self.cfg.get('minecraft_game_dir',''))
  self.mc_status=tk.Label(inner,text='Нажми «Найти TLauncher», чтобы просканировать игровые папки.',bg=PANEL,fg=MUTED,font=('Segoe UI',9),justify='left',wraplength=740); self.mc_status.pack(anchor='w',pady=(0,10))
  self.input(inner,'Папка игры (.minecraft / game directory)',self.mc_dir,True)
  row=tk.Frame(inner,bg=PANEL); row.pack(anchor='w',pady=12)
  self.btn(row,'НАЙТИ TLAUNCHER',self.minecraft_scan,True).pack(side='left',padx=(0,8))
  self.btn(row,'ВЫБРАТЬ ПАПКУ',self.minecraft_browse).pack(side='left',padx=(0,8))
  self.btn(row,'УСТАНОВИТЬ JAR-МОД',self.minecraft_install).pack(side='left')
  self.mc_detect=tk.Label(inner,text='Загрузчик: не определён  •  mods: не проверена',bg=PANEL,fg=WHITE,font=('Segoe UI',9,'bold')); self.mc_detect.pack(anchor='w',pady=(2,0))
  note=self.card(self.body,'ВАЖНО ПРО СОВМЕСТИМОСТЬ','TUFF не будет подсовывать несовместимый файл. Для установки нужен собранный .jar именно под твою версию и загрузчик.'); note.pack(fill='x')
  tk.Label(note,text='Сейчас в исходном архиве 0.7.9 нет готовых Minecraft .jar-модов. Поэтому менеджер умеет находить каталог и безопасно устанавливать выбранный тобой .jar, но сам мод Player Boxes ещё не собран.',bg=PANEL,fg='#e8c98c',font=('Segoe UI',9),wraplength=740,justify='left').pack(anchor='w',padx=18,pady=(0,15))
  if self.mc_dir.get():self.minecraft_inspect(self.mc_dir.get())
 def minecraft_scan(self):
  found=self.minecraft_candidates()
  if not found:
   self.mc_status.config(text='TLauncher / .minecraft не найдена. Выбери папку вручную.',fg='#ff9b9b');return
  chosen=next((x for x in found if os.path.isdir(os.path.join(x,'mods'))),found[0])
  self.mc_dir.set(chosen); self.cfg['minecraft_game_dir']=chosen
  self.minecraft_inspect(chosen)
  if len(found)>1:self.mc_status.config(text='Найдено игровых папок: '+str(len(found))+'. Выбрана первая с mods (или стандартная). При необходимости выбери другую вручную.',fg=MUTED)
  else:self.mc_status.config(text='Игровая папка найдена автоматически.',fg='#9de7b0')
 def minecraft_browse(self):
  p=filedialog.askdirectory(title='Выбери папку Minecraft / TLauncher')
  if p:self.mc_dir.set(p);self.cfg['minecraft_game_dir']=p;self.minecraft_inspect(p)
 def minecraft_inspect(self,path):
  if not os.path.isdir(path):
   self.mc_detect.config(text='Папка не существует.',fg='#ff9b9b');return
  mods=os.path.join(path,'mods'); versions=os.path.join(path,'versions')
  loader='Не определён'
  try:
   names=os.listdir(versions) if os.path.isdir(versions) else []
   joined=' '.join(names).lower()
   if 'fabric' in joined:loader='Fabric'
   elif 'neoforge' in joined:loader='NeoForge'
   elif 'forge' in joined:loader='Forge'
  except Exception:pass
  status='mods найдена' if os.path.isdir(mods) else 'mods отсутствует (создастся при установке)'
  self.mc_detect.config(text=f'Загрузчик: {loader}  •  {status}',fg='#9de7b0' if loader!='Не определён' else '#e8c98c')
 def minecraft_install(self):
  game=self.mc_dir.get().strip()
  if not game or not os.path.isdir(game):
   messagebox.showwarning('TUFF Minecraft','Сначала найди TLauncher или выбери папку игры.');return
  jar=filedialog.askopenfilename(title='Выбери совместимый TUFF Visuals .jar',filetypes=[('Minecraft mod','*.jar')])
  if not jar:return
  name=os.path.basename(jar).lower()
  if not any(x in name for x in ('fabric','forge','neoforge')):
   if not messagebox.askyesno('Проверка загрузчика','В названии файла не указан Fabric / Forge / NeoForge. Всё равно скопировать?'):return
  try:
   mods=os.path.join(game,'mods');os.makedirs(mods,exist_ok=True)
   dest=os.path.join(mods,os.path.basename(jar))
   if os.path.exists(dest):
    messagebox.showwarning('TUFF Minecraft','Файл с таким именем уже есть. Старый мод не перезаписан.');return
   shutil.copy2(jar,dest)
   self.cfg['minecraft_game_dir']=game
   messagebox.showinfo('TUFF Minecraft','Файл скопирован в:\n'+dest+'\n\nПроверь совместимость с Minecraft 1.21.11 и своим загрузчиком.')
  except Exception as e:messagebox.showerror('TUFF Minecraft','Не удалось установить мод:\n'+str(e))
 def map_page(self):
  c=self.card(self.body,'TUFF MAP','OpenStreetMap · поиск адресов · геолокация · автомобильные, пешие и велосипедные маршруты.'); c.pack(fill='x')
  self.row(c,'Интерактивная карта','OpenStreetMap • поиск мест • геолокация • маршруты через Valhalla','ОТКРЫТЬ КАРТУ',self.open_map)
 def open_map(self):
  path=os.path.join(getattr(sys,'_MEIPASS',os.path.dirname(os.path.abspath(__file__))),'map.html')
  if not os.path.isfile(path):
   messagebox.showwarning('TUFF','Файл map.html не найден рядом с приложением.')
   return
  try:
   import webview
   webview.create_window('TUFF / MAP',url=pathlib.Path(path).as_uri(),width=1280,height=820,min_size=(900,620),background_color='#070510')
   webview.start(gui='edgechromium' if os.name=='nt' else None,debug=False)
  except Exception:
   webbrowser.open(pathlib.Path(path).as_uri())
 def tweaks_page(self):
  c=self.card(self.body,self.tr('tweak_library'),self.tr('tweak_sub')); c.pack(fill='x',pady=(0,14))
  for a,b,u in [('game_mode','game_mode_d','ms-settings:gaming-gamemode'),('game_bar','game_bar_d','ms-settings:gaming-gamebar'),('graphics','graphics_d','ms-settings:display-advancedgraphics'),('notifications','notifications_d','ms-settings:notifications')]:self.row(c,self.tr(a),self.tr(b),self.tr('view'),lambda x=u:self.open_uri(x))
 def settings_page(self):
  c=self.card(self.body,self.tr('settings_title'),self.tr('settings_sub')); c.pack(fill='x'); b=tk.Frame(c,bg=PANEL); b.pack(fill='x',padx=18,pady=(0,18))
  tk.Label(b,text=self.tr('language'),bg=PANEL,fg=WHITE,font=('Segoe UI',10,'bold')).pack(anchor='w',pady=(4,6)); rr=tk.Frame(b,bg=PANEL); rr.pack(anchor='w',pady=(0,12)); self.btn(rr,'Русский',lambda:self.change_lang('ru'),self.lang=='ru').pack(side='left',padx=(0,8)); self.btn(rr,'English',lambda:self.change_lang('en'),self.lang=='en').pack(side='left')
  self.city=tk.StringVar(value=self.cfg.get('city','')); self.steam=tk.StringVar(value=self.cfg.get('steam_path','')); self.discord=tk.StringVar(value=self.cfg.get('discord_path',''))
  self.input(b,self.tr('location'),self.city); self.input(b,self.tr('steam_path'),self.steam,True); self.input(b,self.tr('discord_path'),self.discord,True)
  tk.Label(b,text='TUFF AI использует локальную модель на твоём ПК. Настройка и загрузка модели находятся в разделе TUFF AI; облачные API-ключи не нужны.',bg=PANEL,fg=MUTED,font=('Segoe UI',8),wraplength=760,justify='left').pack(anchor='w',pady=(18,4))
  self.island_enabled_var=tk.BooleanVar(value=bool(self.cfg.get('dynamic_island_enabled',True)))
  self.island_weather_var=tk.BooleanVar(value=bool(self.cfg.get('dynamic_island_weather',True)))
  self.island_music_var=tk.BooleanVar(value=bool(self.cfg.get('dynamic_island_music',True)))
  tk.Label(b,text='DYNAMIC ISLAND',bg=PANEL,fg=WHITE,font=('Segoe UI',10,'bold')).pack(anchor='w',pady=(16,4))
  for label,var in [('Показывать плавающий остров поверх окон',self.island_enabled_var),('Показывать погоду и температуру',self.island_weather_var),('Показывать текущую музыку',self.island_music_var)]:
   tk.Checkbutton(b,text=label,variable=var,bg=PANEL,fg=WHITE,activebackground=PANEL,activeforeground=WHITE,selectcolor=PANEL2).pack(anchor='w',pady=2)
  self.voice_var=tk.BooleanVar(value=bool(self.cfg.get('voice_enabled',True)))
  tk.Checkbutton(b,text='Голосовое приветствие при запуске (город, погода, температура)',variable=self.voice_var,bg=PANEL,fg=WHITE,activebackground=PANEL,activeforeground=WHITE,selectcolor=PANEL2).pack(anchor='w',pady=(14,4))
  self.voice_status=tk.Label(b,text='Тест: женский русский голос Piper «Ирина»; если он недоступен — системный русский голос Windows.',bg=PANEL,fg=MUTED,font=('Segoe UI',8),wraplength=760,justify='left'); self.voice_status.pack(anchor='w',pady=(2,5))
  self.btn(b,'ПРОВЕРИТЬ ГОЛОСОВОЕ ПРИВЕТСТВИЕ',self.test_welcome_voice).pack(anchor='w',pady=(2,4))
  self.btn(b,self.tr('auto_find'),self.auto_detect_apps).pack(anchor='w',pady=(12,0))
  self.btn(b,self.tr('save'),self.save,True).pack(anchor='w',pady=(15,0)); self.btn(b,self.tr('about'),lambda:messagebox.showinfo('TUFF',self.tr('about_text'))).pack(anchor='w',pady=(8,0))
 def input(self,parent,label,var,browse=False,secret=False):
  tk.Label(parent,text=label,bg=PANEL,fg=WHITE,font=('Segoe UI',9,'bold')).pack(anchor='w',pady=(10,4)); r=tk.Frame(parent,bg=PANEL); r.pack(fill='x'); e=tk.Entry(r,textvariable=var,bg=PANEL2,fg=WHITE,insertbackground=WHITE,relief='flat',font=('Segoe UI',10),show='•' if secret else ''); e.pack(side='left',fill='x',expand=True,ipady=8,padx=(0,8))
  if browse:self.btn(r,self.tr('browse'),lambda v=var:self.browse(v)).pack(side='right')
  return e

 def draw_3d_core(self,canvas,cx,cy):
  """Draw a rotating perspective 3D wireframe core for the dashboard hero."""
  self.core_canvas=canvas; self.core_center=(cx,cy); self.core_angle=0.0
  self.core_items=[]
  self._render_3d_core()
 def _render_3d_core(self):
  c=getattr(self,'core_canvas',None)
  if not c or not c.winfo_exists():return
  for item in getattr(self,'core_items',[]):
   try:c.delete(item)
   except Exception:pass
  self.core_items=[]
  cx,cy=self.core_center; a=self.core_angle
  verts=[]
  for x,y,z in [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]:
   ca,sa=math.cos(a),math.sin(a); cb,sb=math.cos(a*.63),math.sin(a*.63)
   xr=x*ca-z*sa; zr=x*sa+z*ca; yr=y*cb-zr*sb; zr2=y*sb+zr*cb
   scale=74/(3.8-zr2*.45); verts.append((cx+xr*scale,cy+yr*scale))
  faces=[([0,1,2,3],'#30244b'),([4,5,6,7],'#4c3373'),([0,1,5,4],'#38265b'),([2,3,7,6],'#211a38')]
  for face,col in faces:
   pts=[v for idx in face for v in verts[idx]]
   self.core_items.append(c.create_polygon(*pts,fill=col,outline='#a987ff',width=1.4))
  edges=[(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
  for i,j in edges:self.core_items.append(c.create_line(*verts[i],*verts[j],fill='#d8c8ff',width=1.6))
  self.core_items.append(c.create_oval(cx-105,cy-105,cx+105,cy+105,outline='#49376b',width=1))
  self.core_items.append(c.create_oval(cx-118,cy-118,cx+118,cy+118,outline='#28223b',width=1,dash=(3,7)))
  self.core_items.append(c.create_text(cx,cy+135,text='TUFF  /  CORE',fill='#b7a9d6',font=('Consolas',8,'bold')))
 def animate_3d_core(self):
  if getattr(self,'page',None)!='overview' or not getattr(self,'core_canvas',None):return
  self.core_angle+=.035
  self._render_3d_core()
  self.core_after_id=self.root.after(45,self.animate_3d_core)

 def draw_weather_hud(self):
  c=getattr(self,'hero_canvas',None)
  if not c:return
  for particle in getattr(self,'weather_particles',[]):
   try:c.delete(particle[0])
   except Exception:pass
  self.weather_particles=[]
  if not self.weather:return
  code=self.weather.get('code',0)
  if code in (71,73,75,77,85,86):kind='snow'
  elif code in (45,48):kind='fog'
  elif code in (95,96,99):kind='storm'
  elif code in (51,53,55,61,63,65,80,81,82):kind='rain'
  else:kind='clear'
  self.weather_kind=kind
  x0,y0,x1,y1=getattr(self,'hud_weather_box',(0,0,1080,260))
  width=max(100,x1-x0)
  # Use small, individually tracked particles. No random resizing or mismatched reset coordinates.
  if kind=='snow':
   for _ in range(28):
    x=random.uniform(x0+12,x1-12); y=random.uniform(8,y1-8); r=random.choice((1.4,1.8,2.2))
    item=c.create_oval(x-r,y-r,x+r,y+r,fill='#dce8f5',outline='')
    self.weather_particles.append((item,random.uniform(-0.22,0.22),random.uniform(0.55,1.25)))
  elif kind in ('rain','storm'):
   for _ in range(36):
    x=random.uniform(x0+8,x1-8); y=random.uniform(0,y1)
    item=c.create_line(x,y,x-2,y+7,fill='#879ab4',width=1)
    self.weather_particles.append((item,-0.35,random.uniform(4.0,6.0)))
   if kind=='storm':
    item=c.create_line(x1-72,18,x1-88,48,x1-68,48,x1-84,76,fill='#d9dce5',width=2)
    self.weather_particles.append((item,0,0))
  elif kind=='fog':
   for i in range(8):
    y=32+i*34
    item=c.create_line(x0+12,y,x1-12,y,fill='#465365',width=5)
    self.weather_particles.append((item,random.choice((-0.35,-0.2,0.2,0.35)),0))
  else:
   item=c.create_oval(x1-70,24,x1-28,66,outline='#aab6c8',width=2)
   self.weather_particles.append((item,0,0))
 def animate_weather_hud(self):
  c=getattr(self,'hero_canvas',None)
  if not c or not c.winfo_exists() or getattr(self,'page',None)!='overview':
   self.weather_after_id=None
   return
  x0,y0,x1,y1=getattr(self,'hud_weather_box',(0,0,1080,260))
  for item,vx,vy in getattr(self,'weather_particles',[]):
   try:
    if self.weather_kind=='snow':
     c.move(item,vx,vy)
     coords=c.coords(item)
     if len(coords)>=4 and coords[1]>y1-2:
      x=random.uniform(x0+12,x1-12); r=max(1,(coords[2]-coords[0])/2)
      c.coords(item,x-r,y0-4,x+r,y0-4+2*r)
    elif self.weather_kind in ('rain','storm') and vy:
     c.move(item,vx,vy)
     coords=c.coords(item)
     if coords and coords[1]>y1:
      x=random.uniform(x0+8,x1-8); c.coords(item,x,y0-10,x-2,y0-3)
    elif self.weather_kind=='fog':
     c.move(item,vx,0)
     coords=c.coords(item)
     if coords and (coords[0]<x0 or coords[2]>x1):
      c.move(item,-vx*8,0)
   except Exception:pass
  # Keep exactly one scheduled animation callback alive.
  self.weather_after_id=self.root.after(110,self.animate_weather_hud)
 def auto_detect_apps(self):
  if getattr(self,'detecting',False):return
  self.detecting=True
  messagebox.showinfo('TUFF',self.tr('searching'))
  def worker():
   found={}
   candidates=[]
   pf=os.environ.get('ProgramFiles','C:\\Program Files')
   pfx=os.environ.get('ProgramFiles(x86)','C:\\Program Files (x86)')
   lad=os.environ.get('LOCALAPPDATA','')
   roaming=os.environ.get('APPDATA','')
   candidates += [
    ('steam_path',os.path.join(pf,'Steam','steam.exe')),
    ('steam_path',os.path.join(pfx,'Steam','steam.exe')),
    ('steam_path',os.path.join('C:\\','Steam','steam.exe')),
    ('discord_path',os.path.join(lad,'Discord','Update.exe')),
    ('discord_path',os.path.join(lad,'Programs','Discord','Discord.exe')),
    ('discord_path',os.path.join(roaming,'Microsoft','Windows','Start Menu','Programs','Discord Inc','Discord.lnk')),
   ]
   # Search common install trees and other mounted drives without entering Windows/system folders.
   roots=[p for p in [pf,pfx,lad,roaming] if p and os.path.isdir(p)]
   if os.name=='nt':
    for letter in 'CDEFGHIJKLMNOPQRSTUVWXYZ':
     root=letter+':\\'
     if os.path.isdir(root) and root not in roots: roots.append(root)
   for key,path in candidates:
    if os.path.isfile(path):
     if key not in found:
      found[key]=path
   skip={'Windows','WinSxS','$Recycle.Bin','System Volume Information','ProgramData','Recovery','PerfLogs'}
   for root in roots:
    if all(k in found for k in ('steam_path','discord_path')):break
    # Avoid exhaustive traversal of system folders; only walk likely app folders and user profiles.
    try:
     for current,dirs,files in os.walk(root):
      dirs[:] = [d for d in dirs if d not in skip and not d.startswith('.')]
      low=current.lower()
      if 'steam.exe' in files and 'steam_path' not in found:
       found['steam_path']=os.path.join(current,'steam.exe')
      if 'discord.exe' in files and 'discord_path' not in found:
       found['discord_path']=os.path.join(current,'discord.exe')
      if all(k in found for k in ('steam_path','discord_path')):break
      # Limit scanning depth on drive roots; user/app folders get a deeper search.
      if root.endswith(':\\') and current.count(os.sep)>3:
       dirs[:]=[]
    except (PermissionError,OSError):pass
   # Discord Update.exe can launch the installed client.
   if 'discord_path' not in found:
    update=os.path.join(lad,'Discord','Update.exe')
    if os.path.isfile(update):found['discord_path']=update
   def done():
    self.detecting=False
    if 'steam_path' in found:self.steam.set(found['steam_path'])
    if 'discord_path' in found:self.discord.set(found['discord_path'])
    self.save(False)
    messagebox.showinfo('TUFF',self.tr('found') if len(found)==2 else self.tr('not_found'))
    if self.page=='settings':self.show('settings')
   self.root.after(0,done)
  threading.Thread(target=worker,daemon=True).start()

 def on_close(self):
  try:
   if os.name=='nt' and hasattr(self,'_hotkey_user32'):self._hotkey_user32.UnregisterHotKey(None,0x5446)
  except Exception:pass
  try:
   if getattr(self,'dynamic_island',None):self.dynamic_island.destroy()
  except Exception:pass
  self.root.destroy()
 def browse(self,var):
  p=filedialog.askopenfilename(title=self.tr('choose'),filetypes=[('Windows application','*.exe'),('All files','*.*')])
  if p:var.set(p)
 def change_lang(self,lang):
  self.lang=lang; self.save(False); self.navbuild(); self.clockcap.config(text=self.tr('clock')); self.show(self.page)
 def open_uri(self,u):
  try:os.startfile(u) if sys.platform=='win32' else webbrowser.open(u)
  except Exception as e:messagebox.showerror('TUFF',str(e))
 def tick(self):
  self.clock.config(text=datetime.now().astimezone().strftime('%H:%M:%S'))
  self.clockcap.config(text=self.tr('clock'))
  self.root.after(1000,self.tick)
if __name__=='__main__':
 music_arg=next((a.split('=',1)[1] for a in sys.argv if a.startswith('--tuff-music-window=')),None)
 if music_arg:
  import webview
  webview.create_window('TUFF MUSIC STUDIO  /  Яндекс Музыка',url=music_arg,width=1220,height=850,min_size=(900,640),background_color='#080808')
  profile=os.path.join(os.getenv('APPDATA') or os.path.expanduser('~'),'TUFF','YandexMusicWebView')
  os.makedirs(profile,exist_ok=True)
  webview.start(gui='edgechromium' if os.name=='nt' else None,debug=False,private_mode=False,storage_path=profile)
 else:
  root=tk.Tk(); App(root); root.mainloop()
