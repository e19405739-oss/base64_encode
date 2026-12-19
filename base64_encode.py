"""
base64_encode - Base64 Kodlayıcı
Otomatik oluşturulmuş Tkinter arayüzlü otomasyon aracı.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os, sys, threading, time, datetime, json, random, re, hashlib, shutil


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("14. Base64 Kodlayıcı")
        self.root.geometry("640x480")
        self.build_ui()

    def build_ui(self):
        ttk.Label(self.root, text="14. Base64 Kodlayıcı", font=("Segoe UI", 16, "bold")).pack(pady=10)
        ttk.Label(self.root, text="Metni base64'e çevirir", wraplength=600).pack(pady=5)

        frame = ttk.Frame(self.root)
        frame.pack(pady=10, fill="x", padx=20)

        ttk.Label(frame, text="Girdi / Parametre:").pack(anchor="w")
        self.entry = ttk.Entry(frame)
        self.entry.pack(fill="x", pady=5)

        ttk.Button(self.root, text="Çalıştır", command=self.run_task).pack(pady=10)
        ttk.Label(self.root, text="Çıktı:").pack(anchor="w", padx=20)

        self.output = tk.Text(self.root, height=15)
        self.output.pack(fill="both", expand=True, padx=20, pady=10)

    def log(self, msg):
        self.output.insert("end", f"[{datetime.datetime.now():%H:%M:%S}] {msg}\n")
        self.output.see("end")

    def run_task(self):
        value = self.entry.get().strip()
        threading.Thread(target=self._work, args=(value,), daemon=True).start()

    def _work(self, value):
        try:
            import base64
            self.log(f"Sonuç: {base64.b64encode((value or 'abc').encode()).decode()}")
        except Exception as e:
            self.log(f"HATA: {e}")


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
