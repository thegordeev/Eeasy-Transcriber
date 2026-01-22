# Easy Transcriber

Простое приложение для транскрибации русской речи с использованием модели [GigaAM](https://github.com/salute-developers/GigaAM).

## Возможности

- 🎤 Распознавание русской речи с высокой точностью
- 📁 Поддержка форматов: MP3, M4A, WAV, OGG, FLAC, AAC
- 🖱️ Простой drag & drop интерфейс
- 📋 Копирование результата в буфер обмена

## Установка

### 1. Клонируй репозиторий
```bash
git clone https://github.com/egorwow70/EasyTranscriber.git
cd EasyTranscriber
```

### 2. Создай виртуальное окружение
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Установи зависимости
```bash
pip install torch torchaudio soundfile numpy PyQt6
pip install -e .
```

### 4. Установи ffmpeg (macOS)
```bash
brew install ffmpeg
```

## Использование

### macOS
Двойной клик на `Easy Transcriber.command` — откроется терминал и окно приложения.

### Из терминала
```bash
cd /path/to/EasyTranscriber
source venv/bin/activate
python3 transcriber_app.py
```

## Как это работает

1. Перетащи аудиофайл в окно
2. Подожди пока модель загрузится и обработает аудио
3. Скопируй результат кнопкой

## Модель

Используется модель `v3_e2e_rnnt` от Sber AI — одна из лучших моделей для распознавания русской речи.

## Лицензия

MIT
