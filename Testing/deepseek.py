import tkinter as tk
from tkinter import scrolledtext, messagebox
import threading
import json
import requests
from datetime import datetime

DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"  # 请确认实际API地址
HISTORY_FILE = "chat_history.json"
CONFIG_FILE = "config.json"

class ChatApp:
    def __init__(self, root):
        self.root = root
        self.root.title("DeepSeek Chat")
        
        # 初始化组件
        self.create_widgets()
        self.load_config()
        self.load_history()
        
        # 对话历史（内存中）
        self.conversation_history = []
        
        # 线程锁
        self.lock = threading.Lock()

    def create_widgets(self):
        # 聊天记录显示区域
        self.chat_display = scrolledtext.ScrolledText(
            self.root, wrap=tk.WORD, width=60, height=20
        )
        self.chat_display.pack(padx=10, pady=10)
        self.chat_display.config(state=tk.DISABLED)

        # 输入区域
        input_frame = tk.Frame(self.root)
        input_frame.pack(padx=10, pady=10, fill=tk.X)

        self.user_input = tk.Entry(input_frame, width=50)
        self.user_input.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.user_input.bind("<Return>", lambda event: self.send_message())

        send_btn = tk.Button(input_frame, text="发送", command=self.send_message)
        send_btn.pack(side=tk.RIGHT, padx=5)

        # 配置按钮
        config_btn = tk.Button(self.root, text="设置API Key", command=self.show_config_dialog)
        config_btn.pack(pady=5)

    def send_message(self):
        user_text = self.user_input.get()
        if not user_text.strip():
            return
        
        self._display_message("You", user_text)
        self.user_input.delete(0, tk.END)
        
        # 创建新线程处理API请求
        threading.Thread(target=self.process_api_request, args=(user_text,)).start()

    def process_api_request(self, user_input):
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }

            # 构造带历史上下文的prompt
            messages = [{"role": "user", "content": user_input}]
            if self.conversation_history:
                messages = self.conversation_history[-4:] + messages  # 保留最近4条历史

            data = {
                "model": "deepseek-chat",  # 根据实际模型调整
                "messages": messages,
                "temperature": 0.7
            }

            response = requests.post(
                DEEPSEEK_API_URL,
                headers=headers,
                json=data,
                timeout=30
            )
            response.raise_for_status()

            result = response.json()
            ai_response = result['choices'][0]['message']['content']
            
            # 更新对话历史
            with self.lock:
                self.conversation_history.append({"role": "user", "content": user_input})
                self.conversation_history.append({"role": "assistant", "content": ai_response})
                self.save_history()

            self._display_message("AI", ai_response)

        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("错误", f"API请求失败: {str(e)}"))

    def _display_message(self, sender, message):
        self.root.after(0, lambda: self._update_display(sender, message))

    def _update_display(self, sender, message):
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.insert(tk.END, f"{sender}: {message}\n\n")
        self.chat_display.yview(tk.END)
        self.chat_display.config(state=tk.DISABLED)

    def show_config_dialog(self):
        config_win = tk.Toplevel(self.root)
        config_win.title("API配置")
        
        tk.Label(config_win, text="API Key:").pack(padx=10, pady=5)
        api_entry = tk.Entry(config_win, width=40)
        api_entry.pack(padx=10, pady=5)
        api_entry.insert(0, self.api_key or "")
        
        def save_config():
            self.api_key = api_entry.get()
            self.save_config()
            config_win.destroy()
            messagebox.showinfo("成功", "配置已保存")
        
        tk.Button(config_win, text="保存", command=save_config).pack(pady=10)

    # 配置管理
    def load_config(self):
        try:
            with open(CONFIG_FILE, "r") as f:
                config = json.load(f)
                self.api_key = config.get("api_key", "")
        except FileNotFoundError:
            self.api_key = ""
            self.show_config_dialog()  # 首次运行提示配置

    def save_config(self):
        with open(CONFIG_FILE, "w") as f:
            json.dump({"api_key": self.api_key}, f)

    # 历史记录管理
    def load_history(self):
        try:
            with open(HISTORY_FILE, "r") as f:
                self.conversation_history = json.load(f)
        except FileNotFoundError:
            self.conversation_history = []

    def save_history(self):
        with open(HISTORY_FILE, "w") as f:
            json.dump(self.conversation_history, f)

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatApp(root)
    root.mainloop()