import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd
import os
import re


class XlsxToCsvConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Конвертер XLSX в CSV")
        self.root.geometry("600x400")
        
        # Путь к выбранному файлу
        self.file_path = None
        
        self.setup_ui()
    
    def setup_ui(self):
        # Заголовок
        title_label = tk.Label(self.root, text="Конвертер XLSX в CSV", font=("Arial", 16))
        title_label.pack(pady=20)
        
        # Кнопка выбора файла
        self.select_button = tk.Button(self.root, text="Выбрать XLSX файл", command=self.select_file, 
                                      bg="#4CAF50", fg="white", font=("Arial", 12), width=20)
        self.select_button.pack(pady=10)
        
        # Метка для отображения выбранного файла
        self.file_label = tk.Label(self.root, text="Файл не выбран", fg="gray", wraplength=500)
        self.file_label.pack(pady=10)
        
        # Прогресс бар
        self.progress = ttk.Progressbar(self.root, length=400, mode='determinate')
        self.progress.pack(pady=20)
        
        # Кнопка конвертации
        self.convert_button = tk.Button(self.root, text="Конвертировать в CSV", 
                                       command=self.convert_file, bg="#2196F3", 
                                       fg="white", font=("Arial", 12), width=20, state=tk.DISABLED)
        self.convert_button.pack(pady=10)
        
        # Метка статуса
        self.status_label = tk.Label(self.root, text="", fg="blue")
        self.status_label.pack(pady=10)
        
        # Лог событий
        self.log_text = tk.Text(self.root, height=8, width=70)
        self.log_text.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
    def select_file(self):
        file_path = filedialog.askopenfilename(
            title="Выберите XLSX файл",
            filetypes=[("Excel файлы", "*.xlsx *.xls"), ("Все файлы", "*.*")]
        )
        
        if file_path:
            self.file_path = file_path
            filename = os.path.basename(file_path)
            
            # Проверяем, что файл имеет допустимое имя (не содержит недопустимых символов)
            if self.validate_filename(filename):
                self.file_label.config(text=f"Выбран файл: {filename}", fg="black")
                self.convert_button.config(state=tk.NORMAL)
                self.log_message(f"Выбран файл: {filename}")
            else:
                messagebox.showerror("Ошибка", "Имя файла содержит недопустимые символы")
                self.file_path = None
                self.file_label.config(text="Файл не выбран", fg="gray")
                self.convert_button.config(state=tk.DISABLED)
    
    def validate_filename(self, filename):
        # Проверяем, что имя файла не содержит недопустимых символов
        invalid_chars = r'[<>:"/\\|?*]'
        return not bool(re.search(invalid_chars, filename))
    
    def convert_file(self):
        if not self.file_path:
            messagebox.showerror("Ошибка", "Сначала выберите файл")
            return
        
        try:
            self.status_label.config(text="Конвертация в процессе...", fg="orange")
            self.progress['value'] = 0
            self.root.update()
            
            # Обновляем прогресс
            self.progress['value'] = 30
            self.root.update()
            
            # Чтение XLSX файла
            df = pd.read_excel(self.file_path)
            
            self.progress['value'] = 60
            self.root.update()
            
            # Определение пути для сохранения CSV
            base_name = os.path.splitext(os.path.basename(self.file_path))[0]
            output_path = os.path.join(os.path.dirname(self.file_path), f"{base_name}.csv")
            
            # Сохранение в CSV с кодировкой utf-8-sig для корректной кириллицы
            df.to_csv(output_path, index=False, encoding='utf-8-sig')
            
            self.progress['value'] = 100
            self.root.update()
            
            self.status_label.config(text="Конвертация завершена успешно!", fg="green")
            self.log_message(f"Файл успешно конвертирован: {output_path}")
            
            messagebox.showinfo("Успех", f"Файл успешно конвертирован!\nСохранен как: {output_path}")
            
        except Exception as e:
            self.status_label.config(text="Ошибка конвертации", fg="red")
            self.log_message(f"Ошибка: {str(e)}")
            messagebox.showerror("Ошибка", f"Произошла ошибка при конвертации:\n{str(e)}")
    
    def log_message(self, message):
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)


def main():
    root = tk.Tk()
    app = XlsxToCsvConverter(root)
    root.mainloop()


if __name__ == "__main__":
    main()