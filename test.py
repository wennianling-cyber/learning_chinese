#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试脚本 - 验证中文学习软件的核心功能
"""

import sqlite3
import os

def test_database():
    """测试数据库功能"""
    print("=== 测试数据库功能 ===")
    
    # 数据库路径
    db_path = "chinese_words.db"
    
    try:
        # 连接数据库
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # 创建表（如果不存在）
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chinese_words (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                character TEXT NOT NULL UNIQUE,
                pinyin TEXT NOT NULL,
                meaning TEXT NOT NULL,
                difficulty INTEGER DEFAULT 1,
                created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # 插入测试数据
        test_words = [
            ('你', 'nǐ', '你，第二人称代词', 1),
            ('好', 'hǎo', '好，表示赞同、满意', 1),
            ('中', 'zhōng', '中间，中心', 2),
            ('国', 'guó', '国家', 2),
            ('学', 'xué', '学习，求知', 2),
            ('习', 'xí', '练习，温习', 2),
            ('汉', 'hàn', '汉族，汉语', 3),
            ('字', 'zì', '文字，字符', 3),
        ]
        
        for word in test_words:
            try:
                cursor.execute(
                    "INSERT OR IGNORE INTO chinese_words (character, pinyin, meaning, difficulty) VALUES (?, ?, ?, ?)",
                    word
                )
            except sqlite3.IntegrityError:
                print(f"汉字 '{word[0]}' 已存在，跳过")
        
        conn.commit()
        
        # 查询数据
        cursor.execute("SELECT COUNT(*) FROM chinese_words")
        count = cursor.fetchone()[0]
        print(f"数据库中共有 {count} 个汉字")
        
        # 显示所有数据
        cursor.execute("SELECT character, pinyin, meaning, difficulty FROM chinese_words ORDER BY character")
        words = cursor.fetchall()
        
        print("\n字库内容:")
        print("汉字\t拼音\t\t含义\t\t\t难度")
        print("-" * 50)
        for word in words:
            print(f"{word[0]}\t{word[1]}\t\t{word[2][:15]}...\t{word[3]}")
        
        # 测试随机查询
        cursor.execute("SELECT character, pinyin, meaning FROM chinese_words ORDER BY RANDOM() LIMIT 1")
        random_word = cursor.fetchone()
        if random_word:
            print(f"\n随机汉字: {random_word[0]} ({random_word[1]}) - {random_word[2]}")
        
        conn.close()
        print("\n✅ 数据库测试完成！")
        
    except Exception as e:
        print(f"❌ 数据库测试失败: {e}")

def test_gui_components():
    """测试GUI组件"""
    print("\n=== 测试GUI组件 ===")
    
    try:
        import tkinter as tk
        from tkinter import ttk
        
        # 创建测试窗口
        root = tk.Tk()
        root.title("GUI测试")
        root.geometry("300x200")
        
        # 测试中文显示
        label = tk.Label(root, text="中文显示测试", font=("SimHei", 16))
        label.pack(pady=20)
        
        # 测试按钮
        button = tk.Button(root, text="测试按钮", font=("SimHei", 12))
        button.pack(pady=10)
        
        # 测试表格
        tree = ttk.Treeview(root, columns=('汉字', '拼音'), show='headings', height=3)
        tree.heading('汉字', text='汉字')
        tree.heading('拼音', text='拼音')
        tree.pack(pady=10)
        
        print("✅ GUI组件创建成功！")
        print("注意：请关闭测试窗口以继续...")
        
        # 显示窗口（会阻塞直到窗口关闭）
        root.mainloop()
        
    except Exception as e:
        print(f"❌ GUI测试失败: {e}")

def main():
    print("中文学习软件 - 功能测试")
    print("=" * 40)
    
    # 测试数据库
    test_database()
    
    # 测试GUI（可选）
    user_input = input("\n是否测试GUI组件？(y/n): ")
    if user_input.lower() in ['y', 'yes', '是']:
        test_gui_components()
    
    print("\n测试完成！现在可以运行 main.py 启动完整应用程序。")

if __name__ == "__main__":
    main()