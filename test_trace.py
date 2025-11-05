#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
描红功能测试脚本
测试米字格绘制、鼠标交互、颜色设置等功能
"""

import tkinter as tk
from tkinter import messagebox
import sqlite3

def test_trace_functionality():
    """测试描红功能的基本组件"""
    print("=== 描红功能测试 ===")
    
    # 创建测试窗口
    root = tk.Tk()
    root.title("描红功能测试")
    root.geometry("600x500")
    root.configure(bg='#f8f9fa')
    
    # 测试画布
    canvas_size = 350
    canvas = tk.Canvas(
        root,
        width=canvas_size,
        height=canvas_size,
        bg='white',
        relief='sunken',
        bd=2
    )
    canvas.pack(pady=20)
    
    # 绘制测试米字格
    def draw_test_grid():
        """绘制测试米字格"""
        grid_size = 250
        start_x = (canvas_size - grid_size) // 2
        start_y = (canvas_size - grid_size) // 2
        end_x = start_x + grid_size
        end_y = start_y + grid_size
        
        # 外框
        canvas.create_rectangle(start_x, start_y, end_x, end_y, outline='#2c3e50', width=3)
        
        # 中央十字线
        center_x = start_x + grid_size // 2
        center_y = start_y + grid_size // 2
        
        canvas.create_line(center_x, start_y, center_x, end_y, fill='#7f8c8d', width=2)
        canvas.create_line(start_x, center_y, end_x, center_y, fill='#7f8c8d', width=2)
        
        # 对角线
        canvas.create_line(start_x, start_y, end_x, end_y, fill='#bdc3c7', width=1, dash=(5, 5))
        canvas.create_line(end_x, start_y, start_x, end_y, fill='#bdc3c7', width=1, dash=(5, 5))
        
        print("✅ 米字格绘制成功")
    
    # 测试汉字显示
    def draw_test_character():
        """绘制测试汉字"""
        center_x = canvas_size // 2
        center_y = canvas_size // 2
        
        canvas.create_text(
            center_x, center_y,
            text="中",
            font=("SimHei", 120, "bold"),
            fill='#ecf0f1'
        )
        print("✅ 汉字显示测试成功")
    
    # 测试鼠标绘制
    def test_mouse_drawing():
        """测试鼠标绘制功能"""
        drawing = False
        last_x = None
        last_y = None
        
        def start_draw(event):
            nonlocal drawing, last_x, last_y
            drawing = True
            last_x = event.x
            last_y = event.y
        
        def draw(event):
            nonlocal last_x, last_y
            if drawing and last_x and last_y:
                canvas.create_line(
                    last_x, last_y, event.x, event.y,
                    fill='#e74c3c',
                    width=4,
                    capstyle='round',
                    smooth=True
                )
                last_x = event.x
                last_y = event.y
        
        def end_draw(event):
            nonlocal drawing
            drawing = False
        
        canvas.bind("<Button-1>", start_draw)
        canvas.bind("<B1-Motion>", draw)
        canvas.bind("<ButtonRelease-1>", end_draw)
        
        print("✅ 鼠标绘制功能已启用")
    
    # 控制按钮
    button_frame = tk.Frame(root, bg='#f8f9fa')
    button_frame.pack(pady=20)
    
    # 绘制米字格按钮
    grid_btn = tk.Button(
        button_frame,
        text="绘制米字格",
        font=("SimHei", 12),
        bg='#3498db',
        fg='white',
        command=draw_test_grid
    )
    grid_btn.pack(side=tk.LEFT, padx=10)
    
    # 显示汉字按钮
    char_btn = tk.Button(
        button_frame,
        text="显示汉字",
        font=("SimHei", 12),
        bg='#27ae60',
        fg='white',
        command=draw_test_character
    )
    char_btn.pack(side=tk.LEFT, padx=10)
    
    # 清除画布按钮
    clear_btn = tk.Button(
        button_frame,
        text="清除画布",
        font=("SimHei", 12),
        bg='#e74c3c',
        fg='white',
        command=lambda: canvas.delete("all")
    )
    clear_btn.pack(side=tk.LEFT, padx=10)
    
    # 关闭按钮
    close_btn = tk.Button(
        button_frame,
        text="关闭测试",
        font=("SimHei", 12),
        bg='#95a5a6',
        fg='white',
        command=root.destroy
    )
    close_btn.pack(side=tk.LEFT, padx=10)
    
    # 启用绘制功能
    test_mouse_drawing()
    
    # 自动绘制米字格
    draw_test_grid()
    
    print("\n🎨 描红功能测试界面已打开")
    print("请在画布中用鼠标绘制，测试各个功能按钮")
    print("关闭测试窗口以继续...")
    
    root.mainloop()

def test_database_trace_records():
    """测试描红练习记录功能"""
    print("\n=== 测试描红练习记录 ===")
    
    try:
        # 连接数据库
        conn = sqlite3.connect("chinese_words.db")
        cursor = conn.cursor()
        
        # 检查practice_history表是否存在
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='practice_history'")
        if cursor.fetchone():
            print("✅ 练习历史表存在")
            
            # 查询描红练习记录
            cursor.execute("SELECT COUNT(*) FROM practice_history WHERE practice_type = 'trace'")
            trace_count = cursor.fetchone()[0]
            print(f"✅ 描红练习记录数: {trace_count}")
            
            # 显示最近的练习记录
            cursor.execute(
                "SELECT character, practice_date FROM practice_history WHERE practice_type = 'trace' ORDER BY practice_date DESC LIMIT 5"
            )
            recent_traces = cursor.fetchall()
            
            if recent_traces:
                print("最近的描红练习记录:")
                for char, date in recent_traces:
                    print(f"  - {char} ({date})")
            else:
                print("暂无描红练习记录")
                
        else:
            print("❌ 练习历史表不存在")
        
        conn.close()
        
    except sqlite3.Error as e:
        print(f"❌ 数据库测试失败: {e}")

def main():
    """主测试函数"""
    print("描红功能专项测试")
    print("=" * 40)
    
    # 测试界面组件
    user_input = input("是否测试描红界面组件？(y/n): ")
    if user_input.lower() in ['y', 'yes', '是']:
        test_trace_functionality()
    
    # 测试数据库记录
    test_database_trace_records()
    
    print("\n✅ 描红功能测试完成！")
    print("现在可以在主程序中使用完整的描红功能。")

if __name__ == "__main__":
    main()