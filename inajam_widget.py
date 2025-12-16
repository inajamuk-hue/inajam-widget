import tkinter as tk
from datetime import datetime

class InAJamWidget:
    def __init__(self, root):
        self.root = root
        self.root.title("InAJam Property Brief")
        self.root.geometry("350x450")
        self.root.configure(bg='#1e3a8a')
        
        title = tk.Label(root, text="🏠 InAJam Property Brief", 
                        font=('Arial', 14, 'bold'), bg='#1e3a8a', fg='white')
        title.pack(pady=10)
        
        self.time_label = tk.Label(root, text="", font=('Arial', 24, 'bold'),
                                   bg='#1e3a8a', fg='white')
        self.time_label.pack(pady=5)
        
        self.date_label = tk.Label(root, text="", font=('Arial', 12),
                                   bg='#1e3a8a', fg='white')
        self.date_label.pack()
        
        news_frame = tk.Frame(root, bg='#3b82f6', padx=15, pady=15)
        news_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        news_title = tk.Label(news_frame, text="📰 TODAY'S UPDATE:",
                             font=('Arial', 11, 'bold'), bg='#3b82f6', fg='white')
        news_title.pack(anchor='w')
        
        news_label = tk.Label(news_frame, text="Renters Rights Bill confirmed for June 2025",
                             font=('Arial', 10), bg='#3b82f6', fg='white',
                             wraplength=280, justify='left')
        news_label.pack(anchor='w', pady=5)
        
        self.update_time()
        
    def update_time(self):
        now = datetime.now()
        self.time_label.config(text=now.strftime("%H:%M:%S"))
        self.date_label.config(text=now.strftime("%A, %d %B %Y"))
        self.root.after(1000, self.update_time)

if __name__ == "__main__":
    root = tk.Tk()
    InAJamWidget(root)
    root.mainloop()
