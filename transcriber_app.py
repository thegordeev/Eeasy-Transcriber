#!/usr/bin/env python3
"""
GigaAM Transcriber - простое приложение для транскрибации аудио
Перетащи аудиофайл в окно и получи текст!
"""

import sys
import os
import tempfile
import subprocess
from pathlib import Path

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, 
    QLabel, QTextEdit, QPushButton
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QDragEnterEvent, QDropEvent


class TranscribeWorker(QThread):
    progress = pyqtSignal(str)
    finished = pyqtSignal(str)
    error = pyqtSignal(str)
    
    def __init__(self, audio_path):
        super().__init__()
        self.audio_path = audio_path
    
    def run(self):
        try:
            self.progress.emit("Конвертация аудио...")
            
            # Конвертируем в wav если нужно
            wav_path = self.audio_path
            if not self.audio_path.lower().endswith('.wav'):
                wav_path = tempfile.mktemp(suffix='.wav')
                subprocess.run([
                    'ffmpeg', '-i', self.audio_path,
                    '-ar', '16000', '-ac', '1', wav_path, '-y'
                ], capture_output=True, check=True)
            
            self.progress.emit("Загрузка модели GigaAM...")
            
            import gigaam
            import soundfile as sf
            import torch
            
            waveform, sample_rate = sf.read(wav_path)
            waveform = torch.tensor(waveform).float()
            if waveform.dim() == 1:
                waveform = waveform.unsqueeze(0)
            
            duration = waveform.shape[1] / sample_rate
            
            model = gigaam.load_model("v3_e2e_rnnt")
            
            self.progress.emit(f"Транскрибация ({duration:.0f} сек)...")
            
            if duration <= 25:
                result = model.transcribe(wav_path)
            else:
                chunk_duration = 20
                chunk_samples = int(chunk_duration * sample_rate)
                results = []
                num_chunks = int(waveform.shape[1] / chunk_samples) + 1
                
                for i in range(num_chunks):
                    start_sample = i * chunk_samples
                    end_sample = min((i + 1) * chunk_samples, waveform.shape[1])
                    
                    if start_sample >= waveform.shape[1]:
                        break
                    
                    chunk = waveform[:, start_sample:end_sample]
                    temp_chunk = tempfile.mktemp(suffix='.wav')
                    sf.write(temp_chunk, chunk.squeeze().numpy(), sample_rate)
                    
                    text = model.transcribe(temp_chunk)
                    results.append(text)
                    
                    os.remove(temp_chunk)
                    self.progress.emit(f"Обработано {i+1}/{num_chunks} частей...")
                
                result = " ".join(results)
            
            if wav_path != self.audio_path and os.path.exists(wav_path):
                os.remove(wav_path)
            
            self.finished.emit(result)
            
        except Exception as e:
            self.error.emit(str(e))


class DropZone(QLabel):
    file_dropped = pyqtSignal(str)
    
    def __init__(self):
        super().__init__()
        self.setAcceptDrops(True)
        self.setText("🎤\n\nПеретащи аудиофайл сюда\n\n(mp3, m4a, wav, ogg)")
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setStyleSheet("""
            QLabel {
                border: 3px dashed #666;
                border-radius: 20px;
                background-color: #2a2a2a;
                color: #888;
                font-size: 18px;
                padding: 40px;
            }
        """)
        self.setMinimumHeight(200)
    
    def dragEnterEvent(self, event: QDragEnterEvent):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
    
    def dropEvent(self, event: QDropEvent):
        urls = event.mimeData().urls()
        if urls:
            file_path = urls[0].toLocalFile()
            if file_path.lower().endswith(('.mp3', '.m4a', '.wav', '.ogg', '.flac', '.aac')):
                self.file_dropped.emit(file_path)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GigaAM Transcriber")
        self.setFixedSize(600, 600)
        self.setStyleSheet("QMainWindow { background-color: #1e1e1e; }")
        
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        title = QLabel("🎙 GigaAM Transcriber")
        title.setStyleSheet("color: white; font-size: 24px; font-weight: bold;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        self.drop_zone = DropZone()
        self.drop_zone.file_dropped.connect(self.start_transcription)
        layout.addWidget(self.drop_zone)
        
        self.progress_label = QLabel("")
        self.progress_label.setStyleSheet("color: #4a9eff; font-size: 14px;")
        self.progress_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.progress_label)
        
        self.result_text = QTextEdit()
        self.result_text.setReadOnly(True)
        self.result_text.setStyleSheet("""
            QTextEdit {
                background-color: #2a2a2a;
                color: white;
                border: 1px solid #444;
                border-radius: 10px;
                padding: 15px;
                font-size: 14px;
            }
        """)
        self.result_text.setPlaceholderText("Здесь появится результат транскрибации...")
        layout.addWidget(self.result_text)
        
        self.copy_btn = QPushButton("📋 Копировать текст")
        self.copy_btn.setStyleSheet("""
            QPushButton {
                background-color: #4a9eff;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 12px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #3a8eef; }
            QPushButton:disabled { background-color: #555; }
        """)
        self.copy_btn.clicked.connect(self.copy_result)
        self.copy_btn.setEnabled(False)
        layout.addWidget(self.copy_btn)
        
        self.worker = None
    
    def start_transcription(self, file_path):
        self.result_text.clear()
        self.copy_btn.setEnabled(False)
        self.drop_zone.setText(f"📂 {Path(file_path).name}")
        
        self.worker = TranscribeWorker(file_path)
        self.worker.progress.connect(self.on_progress)
        self.worker.finished.connect(self.on_finished)
        self.worker.error.connect(self.on_error)
        self.worker.start()
    
    def on_progress(self, message):
        self.progress_label.setText(message)
    
    def on_finished(self, result):
        self.progress_label.setText("✅ Готово!")
        self.result_text.setText(result)
        self.copy_btn.setEnabled(True)
        self.drop_zone.setText("🎤\n\nПеретащи аудиофайл сюда\n\n(mp3, m4a, wav, ogg)")
    
    def on_error(self, error):
        self.progress_label.setText(f"❌ Ошибка: {error}")
        self.drop_zone.setText("🎤\n\nПеретащи аудиофайл сюда\n\n(mp3, m4a, wav, ogg)")
    
    def copy_result(self):
        clipboard = QApplication.clipboard()
        clipboard.setText(self.result_text.toPlainText())
        self.copy_btn.setText("✅ Скопировано!")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
