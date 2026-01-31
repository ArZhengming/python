import tkinter as tk
from tkinter import messagebox

# 创建主窗口
root = tk.Tk()
root.title("简单窗口程序")

# 设置窗口大小
root.geometry("300x200")

# 定义一个按钮点击事件的回调函数
def on_button_click():
    messagebox.showinfo("信息", "你点击了按钮！")

# 创建一个按钮
button = tk.Button(root, text="点击我", command=on_button_click)
button.pack(pady=50)

# 进入主事件循环
root.mainloop()
