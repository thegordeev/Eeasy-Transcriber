# 🎤 Easy Transcriber

**Простое приложение для транскрибации русской речи в текст.**

Использует нейросетевую модель [GigaAM](https://github.com/salute-developers/GigaAM) от Sber AI — одну из лучших open-source моделей для распознавания русского языка.

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![Platform](https://img.shields.io/badge/Platform-macOS-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Возможности

- 🎯 **Высокая точность** — модель v3_e2e_rnnt отлично распознаёт русскую речь
- 📁 **Много форматов** — MP3, M4A, WAV, OGG, FLAC, AAC
- 🖱️ **Простой интерфейс** — просто перетащи файл в окно
- 📋 **Быстрое копирование** — результат одной кнопкой в буфер обмена
- ⏱️ **Длинные записи** — автоматически разбивает на части

---

## 📋 Требования

- **macOS** 10.15+ (Catalina или новее)
- **Python** 3.9 или выше
- **ffmpeg** (для конвертации аудио)
- ~2 ГБ свободного места (для модели и зависимостей)

---

## 🚀 Установка

### Шаг 1: Клонируй репозиторий

```bash
git clone https://github.com/thegordeev/Eeasy-Transcriber.git
cd Eeasy-Transcriber
```

### Шаг 2: Установи ffmpeg

```bash
# Через Homebrew (рекомендуется)
brew install ffmpeg

# Проверь установку
ffmpeg -version
```

> 💡 Если нет Homebrew: https://brew.sh

### Шаг 3: Создай виртуальное окружение

```bash
python3 -m venv venv
source venv/bin/activate
```

### Шаг 4: Установи зависимости

```bash
pip install torch torchaudio soundfile numpy PyQt6
```

### Шаг 5: Настрой путь в скрипте запуска

Открой файл `Easy Transcriber.command` и измени путь на свой:

```bash
cd "/путь/к/твоей/папке/Eeasy-Transcriber"
```

### Шаг 6: Сделай скрипт исполняемым

```bash
chmod +x "Easy Transcriber.command"
```

---

## 🎬 Использование

### Способ 1: Двойной клик (рекомендуется)

1. Дважды кликни на файл `Easy Transcriber.command`
2. Откроется Terminal и окно приложения
3. Перетащи аудиофайл в окно
4. Дождись результата
5. Нажми "Копировать текст"
6. Закрой окно приложения (Cmd+Q для закрытия Terminal)

### Способ 2: Из терминала

```bash
cd /путь/к/Eeasy-Transcriber
source venv/bin/activate
python3 transcriber_app.py
```

---

## 🖼️ Как это выглядит

```
┌─────────────────────────────────────┐
│       🎙 Easy Transcriber           │
├─────────────────────────────────────┤
│  ┌─────────────────────────────┐    │
│  │                             │    │
│  │   🎤 Перетащи аудиофайл    │    │
│  │        сюда                 │    │
│  │                             │    │
│  │   (mp3, m4a, wav, ogg)     │    │
│  │                             │    │
│  └─────────────────────────────┘    │
│                                     │
│  ✅ Готово!                         │
│                                     │
│  ┌─────────────────────────────┐    │
│  │ Распознанный текст будет   │    │
│  │ показан здесь...           │    │
│  └─────────────────────────────┘    │
│                                     │
│  [ 📋 Копировать текст ]            │
└─────────────────────────────────────┘
```

---

## ⚙️ Как это работает

1. **Конвертация** — ffmpeg преобразует аудио в WAV 16kHz mono
2. **Загрузка модели** — при первом запуске скачивается модель (~400 МБ)
3. **Разбиение** — длинные записи делятся на части по 20 секунд
4. **Распознавание** — нейросеть транскрибирует каждую часть
5. **Сборка** — результаты объединяются в итоговый текст

---

## 🔧 Решение проблем

### "command not found: python3"
Установи Python: https://www.python.org/downloads/

### "No module named 'PyQt6'"
Активируй виртуальное окружение и установи зависимости:
```bash
source venv/bin/activate
pip install PyQt6
```

### "ffmpeg: command not found"
Установи ffmpeg:
```bash
brew install ffmpeg
```

### Окно не открывается при клике на .command
Проверь путь внутри файла `Easy Transcriber.command` — он должен указывать на твою папку.

### Первый запуск очень долгий
Это нормально — модель скачивается один раз (~400 МБ). Следующие запуски будут быстрее.

---

## 📁 Структура проекта

```
Eeasy-Transcriber/
├── Easy Transcriber.command  # Скрипт запуска (двойной клик)
├── transcriber_app.py        # Главное приложение
├── gigaam/                   # Модуль распознавания речи
│   ├── __init__.py
│   ├── model.py
│   ├── encoder.py
│   ├── decoder.py
│   └── ...
├── venv/                     # Виртуальное окружение (создаётся)
├── README.md
└── .gitignore
```

---

## 🙏 Благодарности

- [GigaAM](https://github.com/salute-developers/GigaAM) — Sber AI за отличную модель
- [PyQt6](https://www.riverbankcomputing.com/software/pyqt/) — за GUI фреймворк

---

## 📄 Лицензия

MIT License — используй свободно!

---

## 🤝 Контрибьютинг

Pull requests приветствуются! Если нашёл баг или есть идея — создай Issue.
