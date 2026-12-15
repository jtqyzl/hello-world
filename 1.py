import tkinter as tk
from tkinter import ttk
import random
import math

class EncouragementDialog:
    def __init__(self, master):
        self.master = master
        # 随机窗口标题
        titles = ["�", "⭐", "🌟", "✨", "🎯", "�", "�", "🌈"]
        master.title(random.choice(titles))

        # 窗口尺寸
        window_width = 400
        window_height = 200

        # 全边界随机定位
        screen_width = master.winfo_screenwidth()
        screen_height = master.winfo_screenheight()
        x = random.randint(0, max(0, screen_width - window_width))
        y = random.randint(0, max(0, screen_height - window_height))
        master.geometry(f"{window_width}x{window_height}+{x}+{y}")

        # 禁用窗口关闭
        master.protocol("WM_DELETE_WINDOW", self.null_action)

        # 动画控制
        self.animation_step = 0
        self.heart_scale = 1.0
        self.color_index = 0
        
        # 构建界面
        self.create_widgets()
        
        # 启动动画
        self.animate_emoji()
        self.animate_colors()

    def null_action(self):
        """拦截关闭操作"""
        pass
    
    def animate_emoji(self):
        """表情跳动动画"""
        try:
            # 使用正弦波创建跳动效果
            self.animation_step += 0.2
            scale = 1.0 + 0.3 * math.sin(self.animation_step)
            size = int(28 * scale)
            
            self.emoji_label.config(font=("Arial", size))
            
            # 继续动画
            self.master.after(50, self.animate_emoji)
        except tk.TclError:
            pass
    
    def animate_colors(self):
        """文字颜色渐变动画"""
        try:
            # 彩虹色循环（鼓励主题配色）
            colors = ["#FF6B35", "#F7931E", "#FDC830", "#37B34A", 
                     "#4ECDC4", "#3498DB", "#9B59B6", "#E74C3C"]
            
            self.color_index = (self.color_index + 1) % len(colors)
            self.text_label.config(fg=colors[self.color_index])
            
            # 继续动画
            self.master.after(500, self.animate_colors)
        except tk.TclError:
            pass

    def create_widgets(self):
        """创建界面组件"""
        # 主框架使用默认背景
        main_frame = ttk.Frame(self.master)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # 多种鼓励语句
        encouragement_texts = [
            "你可以的！加油！�",
            "相信自己，你比想象中更强大 ⭐",
            "每一次努力都不会白费 �",
            "今天也要元气满满哦 ✨",
            "你已经做得很棒了 �",
            "困难只是暂时的，你一定能克服 �",
            "保持微笑，好运会来的 �",
            "你的努力终将闪闪发光 �",
            "不要放弃，成功就在前方 �",
            "你值得拥有最好的一切 🌈",
            "每一天都是新的开始 �",
            "相信过程，享受当下 �",
            "你的潜力无限大 🔥",
            "勇敢迈出下一步 �",
            "你是独一无二的存在 🦄",
            "坚持下去，胜利属于你 🏆",
            "今天的你比昨天更优秀 �",
            "别怕失败，那是成长的阶梯 🪜",
            "你的笑容能照亮世界 ☀️",
            "永远不要低估自己的力量 ⚡"
        ]
        
        # 随机选择一句话
        selected_text = random.choice(encouragement_texts)
        
        # 文字标签（使用 tk.Label 以支持更好的样式）
        self.text_label = tk.Label(
            main_frame,
            text=selected_text,
            font=("楷体", 14, "bold"),
            fg="#FF6B35",
            wraplength=350,
            bg="#FFF8E7"
        )
        self.text_label.pack(pady=10, fill=tk.X)

        # 动态表情（使用 tk.Label 以支持动画）
        emojis = ["💪", "⭐", "🌟", "✨", "🎯", "�", "�", "🌈", "�", "�"]
        self.emoji = random.choice(emojis)
        
        self.emoji_label = tk.Label(
            main_frame,
            text=self.emoji,
            font=("Arial", 28),
            fg="#FF6B35",
            bg="#FFF8E7"
        )
        self.emoji_label.pack(pady=5)

        # 确认按钮（使用 tk.Button 以支持更好的样式）
        button_texts = ["收到！�", "我会加油 �", "谢谢鼓励 ⭐", "继续努力 �", "充满能量 ✨"]
        confirm_btn = tk.Button(
            main_frame,
            text=random.choice(button_texts),
            command=self.master.destroy,
            font=("微软雅黑", 12, "bold"),
            fg="#FFFFFF",
            bg="#FF6B35",
            activebackground="#F7931E",
            activeforeground="#FFFFFF",
            relief=tk.RAISED,
            bd=3,
            padx=20,
            pady=8,
            cursor="hand2"
        )
        confirm_btn.pack(pady=15)
        
        # 添加按钮悬停效果
        def on_enter(e):
            confirm_btn['bg'] = '#F7931E'
        
        def on_leave(e):
            confirm_btn['bg'] = '#FF6B35'
        
        confirm_btn.bind("<Enter>", on_enter)
        confirm_btn.bind("<Leave>", on_leave)
        
        # 设置主框架背景色
        main_frame.configure(style='Encouragement.TFrame')

def create_sequential_dialogs():
    root = tk.Tk()
    root.withdraw()

    # 自定义样式
    style = ttk.Style()
    style.configure('Encouragement.TFrame', background='#FFF8E7')

    # 弹窗状态控制（减少数量，增加趣味性）
    dialog_controller = {
        "count": 0,
        "max_count": 20,  # 减少到20个，避免过度骚扰
        "delay_range": (300, 800)
    }

    def generate_dialog():
        if dialog_controller["count"] < dialog_controller["max_count"]:
            try:
                dialog = tk.Toplevel()
                EncouragementDialog(dialog)
                dialog_controller["count"] += 1
                delay = random.randint(*dialog_controller["delay_range"])
                root.after(delay, generate_dialog)
            except tk.TclError:
                root.destroy()

    root.after(100, generate_dialog)
    root.mainloop()

if __name__ == "__main__":
    create_sequential_dialogs()
