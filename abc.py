import tkinter as tk
from tkinter import ttk, messagebox
import time
import threading


class PPTCountdownTimer:
    def __init__(self, root):
        self.root = root
        self.root.title("PPT演讲倒计时")
        # 窗口置顶、可拖动
        self.root.attributes('-topmost', True)
        self.root.attributes('-toolwindow', True)

        # 倒计时变量
        self.total_seconds = 0  # 设定总秒数
        self.remain_seconds = 0  # 剩余秒数
        self.running = False
        self.is_finish = False

        self.setup_ui()
        # 时间刷新线程
        self.update_thread = threading.Thread(target=self.update_display, daemon=True)
        self.update_thread.start()

    def setup_ui(self):
        # 输入倒计时分钟
        frame_set = ttk.Frame(self.root)
        frame_set.pack(pady=5)

        ttk.Label(frame_set, text="设置时长(分钟):").grid(row=0, column=0, padx=3)
        self.min_entry = ttk.Entry(frame_set, width=8)
        self.min_entry.grid(row=0, column=1, padx=3)
        self.min_entry.insert(0, "5")  # 默认5分钟

        ttk.Button(frame_set, text="确认设置", command=self.set_time).grid(row=0, column=2, padx=3)

        # 倒计时大字显示
        self.time_label = ttk.Label(
            self.root,
            text="00:00",
            font=("Arial", 30, "bold")
        )
        self.time_label.pack(pady=10)

        # 控制按钮
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(pady=5)

        self.start_btn = ttk.Button(btn_frame, text="开始", command=self.start_timer)
        self.start_btn.grid(row=0, column=0, padx=3)

        self.pause_btn = ttk.Button(btn_frame, text="暂停", command=self.pause_timer, state=tk.DISABLED)
        self.pause_btn.grid(row=0, column=1, padx=3)

        self.reset_btn = ttk.Button(btn_frame, text="重置", command=self.reset_timer)
        self.reset_btn.grid(row=0, column=2, padx=3)

    def set_time(self):
        """设置倒计时分钟转秒"""
        try:
            minute = int(self.min_entry.get())
            if minute <= 0:
                messagebox.showwarning("提示", "请输入大于0的数字")
                return
            self.total_seconds = minute * 60
            self.remain_seconds = self.total_seconds
            self.is_finish = False
            self.format_show()
        except ValueError:
            messagebox.showwarning("提示", "请输入合法数字")

    def format_show(self):
        """格式化显示 分:秒"""
        m = self.remain_seconds // 60
        s = self.remain_seconds % 60
        self.time_label.config(text=f"{m:02d}:{s:02d}")

    def start_timer(self):
        if not self.running and self.remain_seconds > 0:
            self.running = True
            self.start_btn.config(state=tk.DISABLED)
            self.pause_btn.config(state=tk.NORMAL)

    def pause_timer(self):
        if self.running:
            self.running = False
            self.start_btn.config(state=tk.NORMAL)
            self.pause_btn.config(state=tk.DISABLED)

    def reset_timer(self):
        self.running = False
        self.is_finish = False
        self.remain_seconds = self.total_seconds
        self.format_show()
        self.start_btn.config(state=tk.NORMAL)
        self.pause_btn.config(state=tk.DISABLED)

    def update_display(self):
        while True:
            if self.running:
                if self.remain_seconds > 0:
                    self.remain_seconds -= 1
                    self.format_show()
                else:
                    # 倒计时结束
                    self.running = False
                    if not self.is_finish:
                        self.is_finish = True
                        messagebox.showinfo("提醒", "演讲时间到！")
                    self.start_btn.config(state=tk.NORMAL)
                    self.pause_btn.config(state=tk.DISABLED)
            time.sleep(1)


if __name__ == "__main__":
    root = tk.Tk()
    app = PPTCountdownTimer(root)
    root.mainloop()