#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
中文学习软件主程序
Chinese Learning Software

功能:
- 字库管理 (添加、删除、编辑汉字)
- 复习学习 (随机显示汉字进行学习)
- 数据持久化存储
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import sqlite3
import random
import os

class ChineseLearningApp:
    def __init__(self, root):
        self.root = root
        self.root.title("中文学习软件 - Chinese Learning Software")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # 初始化数据库
        self.init_database()
        
        # 创建主界面
        self.create_main_interface()
        
    def init_database(self):
        """初始化SQLite数据库"""
        self.db_path = os.path.join(os.path.dirname(__file__), 'chinese_words.db')
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 创建汉字表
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
        
        # 创建练习记录表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS practice_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                character TEXT NOT NULL,
                practice_type TEXT NOT NULL,  -- 'study' 或 'trace'
                practice_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (character) REFERENCES chinese_words (character)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def create_main_interface(self):
        """创建主界面"""
        # 主标题
        title_label = tk.Label(
            self.root, 
            text="中文学习软件", 
            font=("SimHei", 24, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        title_label.pack(pady=20)
        
        # 按钮框架
        button_frame = tk.Frame(self.root, bg='#f0f0f0')
        button_frame.pack(pady=20)
        
        # 字库管理按钮
        manage_btn = tk.Button(
            button_frame,
            text="字库管理",
            font=("SimHei", 16),
            width=15,
            height=2,
            bg='#3498db',
            fg='white',
            cursor='hand2',
            command=self.open_word_management
        )
        manage_btn.pack(side=tk.LEFT, padx=10)
        
        # 开始复习按钮
        study_btn = tk.Button(
            button_frame,
            text="开始复习",
            font=("SimHei", 16),
            width=15,
            height=2,
            bg='#e74c3c',
            fg='white',
            cursor='hand2',
            command=self.start_study
        )
        study_btn.pack(side=tk.LEFT, padx=10)
        
        # 描红练习按钮
        trace_btn = tk.Button(
            button_frame,
            text="描红练习",
            font=("SimHei", 16),
            width=15,
            height=2,
            bg='#9b59b6',
            fg='white',
            cursor='hand2',
            command=self.start_trace_practice
        )
        trace_btn.pack(side=tk.LEFT, padx=10)
        
        # 统计信息
        self.create_statistics_panel()
        
    def create_statistics_panel(self):
        """创建统计信息面板"""
        stats_frame = tk.LabelFrame(
            self.root, 
            text="字库统计", 
            font=("SimHei", 12),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        stats_frame.pack(pady=20, padx=50, fill='x')
        
        # 获取统计数据
        total_words = self.get_total_words()
        study_count = self.get_study_count()
        trace_count = self.get_trace_count()
        
        stats_text = f"总字数: {total_words}    复习次数: {study_count}    描红次数: {trace_count}"
        stats_label = tk.Label(
            stats_frame,
            text=stats_text,
            font=("SimHei", 14),
            bg='#f0f0f0',
            fg='#34495e'
        )
        stats_label.pack(pady=10)
    
    def get_total_words(self):
        """获取字库中的总字数"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM chinese_words")
            count = cursor.fetchone()[0]
            conn.close()
            return count
        except sqlite3.Error:
            return 0
    
    def get_study_count(self):
        """获取复习练习次数"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM practice_history WHERE practice_type = 'study'")
            count = cursor.fetchone()[0]
            conn.close()
            return count
        except sqlite3.Error:
            return 0
    
    def get_trace_count(self):
        """获取描红练习次数"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM practice_history WHERE practice_type = 'trace'")
            count = cursor.fetchone()[0]
            conn.close()
            return count
        except sqlite3.Error:
            return 0
    
    def open_word_management(self):
        """打开字库管理界面"""
        WordManagementWindow(self.root, self.db_path)
        # 刷新统计信息
        self.refresh_statistics()
    
    def start_study(self):
        """开始复习学习"""
        # 检查是否有字库数据
        if self.get_total_words() == 0:
            messagebox.showinfo("提示", "字库为空，请先添加一些汉字！")
            return
        
        StudyWindow(self.root, self.db_path)
    
    def start_trace_practice(self):
        """开始描红练习"""
        # 检查是否有字库数据
        if self.get_total_words() == 0:
            messagebox.showinfo("提示", "字库为空，请先添加一些汉字！")
            return
        
        TracePracticeWindow(self.root, self.db_path)
    
    def refresh_statistics(self):
        """刷新统计信息"""
        # 这里可以添加刷新逻辑
        pass


class WordManagementWindow:
    """字库管理窗口"""
    
    def __init__(self, parent, db_path):
        self.db_path = db_path
        self.window = tk.Toplevel(parent)
        self.window.title("字库管理")
        self.window.geometry("700x500")
        self.window.configure(bg='#f8f9fa')
        
        self.create_management_interface()
        self.load_words()
    
    def create_management_interface(self):
        """创建字库管理界面"""
        # 标题
        title_label = tk.Label(
            self.window,
            text="字库管理",
            font=("SimHei", 18, "bold"),
            bg='#f8f9fa',
            fg='#2c3e50'
        )
        title_label.pack(pady=15)
        
        # 添加新字按钮框架
        add_frame = tk.Frame(self.window, bg='#f8f9fa')
        add_frame.pack(pady=10)
        
        add_btn = tk.Button(
            add_frame,
            text="添加新字",
            font=("SimHei", 12),
            bg='#27ae60',
            fg='white',
            cursor='hand2',
            command=self.add_new_word
        )
        add_btn.pack(side=tk.LEFT, padx=5)
        
        delete_btn = tk.Button(
            add_frame,
            text="删除选中",
            font=("SimHei", 12),
            bg='#e74c3c',
            fg='white',
            cursor='hand2',
            command=self.delete_selected_word
        )
        delete_btn.pack(side=tk.LEFT, padx=5)
        
        edit_btn = tk.Button(
            add_frame,
            text="编辑选中",
            font=("SimHei", 12),
            bg='#f39c12',
            fg='white',
            cursor='hand2',
            command=self.edit_selected_word
        )
        edit_btn.pack(side=tk.LEFT, padx=5)
        
        # 字库列表
        list_frame = tk.Frame(self.window, bg='#f8f9fa')
        list_frame.pack(pady=10, padx=20, fill='both', expand=True)
        
        # 创建Treeview表格
        columns = ('汉字', '拼音', '含义', '难度')
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        # 设置列标题
        for col in columns:
            self.tree.heading(col, text=col)
            if col == '汉字':
                self.tree.column(col, width=80, anchor='center')
            elif col == '拼音':
                self.tree.column(col, width=120, anchor='center')
            elif col == '含义':
                self.tree.column(col, width=300, anchor='w')
            else:
                self.tree.column(col, width=80, anchor='center')
        
        # 添加滚动条
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    
    def load_words(self):
        """加载字库数据"""
        # 清空现有数据
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT character, pinyin, meaning, difficulty FROM chinese_words ORDER BY character")
            words = cursor.fetchall()
            
            for word in words:
                self.tree.insert('', 'end', values=word)
            
            conn.close()
        except sqlite3.Error as e:
            messagebox.showerror("数据库错误", f"加载数据失败: {e}")
    
    def add_new_word(self):
        """添加新字"""
        AddWordDialog(self.window, self.db_path, self.load_words)
    
    def delete_selected_word(self):
        """删除选中的字"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("提示", "请选择要删除的汉字")
            return
        
        if messagebox.askyesno("确认删除", "确定要删除选中的汉字吗？"):
            try:
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                
                for item in selected:
                    values = self.tree.item(item, 'values')
                    character = values[0]
                    cursor.execute("DELETE FROM chinese_words WHERE character = ?", (character,))
                
                conn.commit()
                conn.close()
                
                self.load_words()
                messagebox.showinfo("成功", "删除成功！")
                
            except sqlite3.Error as e:
                messagebox.showerror("数据库错误", f"删除失败: {e}")
    
    def edit_selected_word(self):
        """编辑选中的字"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("提示", "请选择要编辑的汉字")
            return
        
        if len(selected) > 1:
            messagebox.showwarning("提示", "请只选择一个汉字进行编辑")
            return
        
        values = self.tree.item(selected[0], 'values')
        EditWordDialog(self.window, self.db_path, values, self.load_words)


class AddWordDialog:
    """添加新字对话框"""
    
    def __init__(self, parent, db_path, refresh_callback):
        self.db_path = db_path
        self.refresh_callback = refresh_callback
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("添加新字")
        self.dialog.geometry("400x300")
        self.dialog.configure(bg='#f8f9fa')
        self.dialog.resizable(False, False)
        
        # 设置对话框为模态
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.create_dialog_interface()
        
        # 居中显示
        self.dialog.update_idletasks()
        x = (self.dialog.winfo_screenwidth() // 2) - (self.dialog.winfo_width() // 2)
        y = (self.dialog.winfo_screenheight() // 2) - (self.dialog.winfo_height() // 2)
        self.dialog.geometry(f"+{x}+{y}")
    
    def create_dialog_interface(self):
        """创建对话框界面"""
        # 标题
        title_label = tk.Label(
            self.dialog,
            text="添加新汉字",
            font=("SimHei", 16, "bold"),
            bg='#f8f9fa',
            fg='#2c3e50'
        )
        title_label.pack(pady=20)
        
        # 输入框架
        input_frame = tk.Frame(self.dialog, bg='#f8f9fa')
        input_frame.pack(pady=20, padx=30, fill='x')
        
        # 汉字输入
        tk.Label(input_frame, text="汉字:", font=("SimHei", 12), bg='#f8f9fa').grid(row=0, column=0, sticky='w', pady=5)
        self.character_entry = tk.Entry(input_frame, font=("SimHei", 14), width=20)
        self.character_entry.grid(row=0, column=1, pady=5, padx=(10, 0))
        
        # 拼音输入
        tk.Label(input_frame, text="拼音:", font=("SimHei", 12), bg='#f8f9fa').grid(row=1, column=0, sticky='w', pady=5)
        self.pinyin_entry = tk.Entry(input_frame, font=("SimHei", 14), width=20)
        self.pinyin_entry.grid(row=1, column=1, pady=5, padx=(10, 0))
        
        # 含义输入
        tk.Label(input_frame, text="含义:", font=("SimHei", 12), bg='#f8f9fa').grid(row=2, column=0, sticky='w', pady=5)
        self.meaning_entry = tk.Entry(input_frame, font=("SimHei", 14), width=20)
        self.meaning_entry.grid(row=2, column=1, pady=5, padx=(10, 0))
        
        # 难度选择
        tk.Label(input_frame, text="难度:", font=("SimHei", 12), bg='#f8f9fa').grid(row=3, column=0, sticky='w', pady=5)
        self.difficulty_var = tk.StringVar(value="1")
        difficulty_combo = ttk.Combobox(
            input_frame, 
            textvariable=self.difficulty_var,
            values=["1", "2", "3", "4", "5"],
            state="readonly",
            width=17
        )
        difficulty_combo.grid(row=3, column=1, pady=5, padx=(10, 0))
        
        # 按钮框架
        button_frame = tk.Frame(self.dialog, bg='#f8f9fa')
        button_frame.pack(pady=30)
        
        save_btn = tk.Button(
            button_frame,
            text="保存",
            font=("SimHei", 12),
            bg='#27ae60',
            fg='white',
            cursor='hand2',
            command=self.save_word
        )
        save_btn.pack(side=tk.LEFT, padx=10)
        
        cancel_btn = tk.Button(
            button_frame,
            text="取消",
            font=("SimHei", 12),
            bg='#95a5a6',
            fg='white',
            cursor='hand2',
            command=self.dialog.destroy
        )
        cancel_btn.pack(side=tk.LEFT, padx=10)
    
    def save_word(self):
        """保存新字到数据库"""
        character = self.character_entry.get().strip()
        pinyin = self.pinyin_entry.get().strip()
        meaning = self.meaning_entry.get().strip()
        difficulty = int(self.difficulty_var.get())
        
        if not character or not pinyin or not meaning:
            messagebox.showwarning("输入错误", "请填写所有必填字段！")
            return
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO chinese_words (character, pinyin, meaning, difficulty) VALUES (?, ?, ?, ?)",
                (character, pinyin, meaning, difficulty)
            )
            conn.commit()
            conn.close()
            
            messagebox.showinfo("成功", "汉字添加成功！")
            self.refresh_callback()
            self.dialog.destroy()
            
        except sqlite3.IntegrityError:
            messagebox.showerror("错误", "该汉字已存在！")
        except sqlite3.Error as e:
            messagebox.showerror("数据库错误", f"保存失败: {e}")


class EditWordDialog:
    """编辑汉字对话框"""
    
    def __init__(self, parent, db_path, word_data, refresh_callback):
        self.db_path = db_path
        self.refresh_callback = refresh_callback
        self.original_character = word_data[0]  # 保存原始汉字用于更新
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("编辑汉字")
        self.dialog.geometry("400x300")
        self.dialog.configure(bg='#f8f9fa')
        self.dialog.resizable(False, False)
        
        # 设置对话框为模态
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.create_dialog_interface(word_data)
        
        # 居中显示
        self.dialog.update_idletasks()
        x = (self.dialog.winfo_screenwidth() // 2) - (self.dialog.winfo_width() // 2)
        y = (self.dialog.winfo_screenheight() // 2) - (self.dialog.winfo_height() // 2)
        self.dialog.geometry(f"+{x}+{y}")
    
    def create_dialog_interface(self, word_data):
        """创建编辑对话框界面"""
        # 标题
        title_label = tk.Label(
            self.dialog,
            text="编辑汉字",
            font=("SimHei", 16, "bold"),
            bg='#f8f9fa',
            fg='#2c3e50'
        )
        title_label.pack(pady=20)
        
        # 输入框架
        input_frame = tk.Frame(self.dialog, bg='#f8f9fa')
        input_frame.pack(pady=20, padx=30, fill='x')
        
        # 汉字输入
        tk.Label(input_frame, text="汉字:", font=("SimHei", 12), bg='#f8f9fa').grid(row=0, column=0, sticky='w', pady=5)
        self.character_entry = tk.Entry(input_frame, font=("SimHei", 14), width=20)
        self.character_entry.grid(row=0, column=1, pady=5, padx=(10, 0))
        self.character_entry.insert(0, word_data[0])
        
        # 拼音输入
        tk.Label(input_frame, text="拼音:", font=("SimHei", 12), bg='#f8f9fa').grid(row=1, column=0, sticky='w', pady=5)
        self.pinyin_entry = tk.Entry(input_frame, font=("SimHei", 14), width=20)
        self.pinyin_entry.grid(row=1, column=1, pady=5, padx=(10, 0))
        self.pinyin_entry.insert(0, word_data[1])
        
        # 含义输入
        tk.Label(input_frame, text="含义:", font=("SimHei", 12), bg='#f8f9fa').grid(row=2, column=0, sticky='w', pady=5)
        self.meaning_entry = tk.Entry(input_frame, font=("SimHei", 14), width=20)
        self.meaning_entry.grid(row=2, column=1, pady=5, padx=(10, 0))
        self.meaning_entry.insert(0, word_data[2])
        
        # 难度选择
        tk.Label(input_frame, text="难度:", font=("SimHei", 12), bg='#f8f9fa').grid(row=3, column=0, sticky='w', pady=5)
        self.difficulty_var = tk.StringVar(value=str(word_data[3]))
        difficulty_combo = ttk.Combobox(
            input_frame, 
            textvariable=self.difficulty_var,
            values=["1", "2", "3", "4", "5"],
            state="readonly",
            width=17
        )
        difficulty_combo.grid(row=3, column=1, pady=5, padx=(10, 0))
        
        # 按钮框架
        button_frame = tk.Frame(self.dialog, bg='#f8f9fa')
        button_frame.pack(pady=30)
        
        save_btn = tk.Button(
            button_frame,
            text="保存",
            font=("SimHei", 12),
            bg='#27ae60',
            fg='white',
            cursor='hand2',
            command=self.save_changes
        )
        save_btn.pack(side=tk.LEFT, padx=10)
        
        cancel_btn = tk.Button(
            button_frame,
            text="取消",
            font=("SimHei", 12),
            bg='#95a5a6',
            fg='white',
            cursor='hand2',
            command=self.dialog.destroy
        )
        cancel_btn.pack(side=tk.LEFT, padx=10)
    
    def save_changes(self):
        """保存编辑后的汉字"""
        character = self.character_entry.get().strip()
        pinyin = self.pinyin_entry.get().strip()
        meaning = self.meaning_entry.get().strip()
        difficulty = int(self.difficulty_var.get())
        
        if not character or not pinyin or not meaning:
            messagebox.showwarning("输入错误", "请填写所有必填字段！")
            return
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE chinese_words SET character=?, pinyin=?, meaning=?, difficulty=? WHERE character=?",
                (character, pinyin, meaning, difficulty, self.original_character)
            )
            conn.commit()
            conn.close()
            
            messagebox.showinfo("成功", "汉字编辑成功！")
            self.refresh_callback()
            self.dialog.destroy()
            
        except sqlite3.IntegrityError:
            messagebox.showerror("错误", "该汉字已存在！")
        except sqlite3.Error as e:
            messagebox.showerror("数据库错误", f"保存失败: {e}")


class StudyWindow:
    """复习学习窗口"""
    
    def __init__(self, parent, db_path):
        self.db_path = db_path
        self.current_word = None
        self.show_answer = False
        
        self.window = tk.Toplevel(parent)
        self.window.title("复习学习")
        self.window.geometry("600x500")
        self.window.configure(bg='#ecf0f1')
        
        self.create_study_interface()
        self.load_random_word()
    
    def create_study_interface(self):
        """创建复习学习界面"""
        # 标题
        title_label = tk.Label(
            self.window,
            text="复习学习",
            font=("SimHei", 20, "bold"),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        title_label.pack(pady=20)
        
        # 汉字显示区域
        self.character_frame = tk.Frame(self.window, bg='#ecf0f1')
        self.character_frame.pack(pady=30)
        
        self.character_label = tk.Label(
            self.character_frame,
            text="",
            font=("SimHei", 60, "bold"),
            bg='#ecf0f1',
            fg='#e74c3c',
            width=3,
            height=2
        )
        self.character_label.pack()
        
        # 拼音和含义显示区域
        self.info_frame = tk.Frame(self.window, bg='#ecf0f1')
        self.info_frame.pack(pady=20)
        
        self.pinyin_label = tk.Label(
            self.info_frame,
            text="",
            font=("SimHei", 18),
            bg='#ecf0f1',
            fg='#3498db'
        )
        self.pinyin_label.pack(pady=5)
        
        self.meaning_label = tk.Label(
            self.info_frame,
            text="",
            font=("SimHei", 16),
            bg='#ecf0f1',
            fg='#27ae60'
        )
        self.meaning_label.pack(pady=5)
        
        # 按钮区域
        button_frame = tk.Frame(self.window, bg='#ecf0f1')
        button_frame.pack(pady=40)
        
        self.show_answer_btn = tk.Button(
            button_frame,
            text="显示答案",
            font=("SimHei", 14),
            bg='#f39c12',
            fg='white',
            cursor='hand2',
            command=self.toggle_answer
        )
        self.show_answer_btn.pack(side=tk.LEFT, padx=10)
        
        next_btn = tk.Button(
            button_frame,
            text="下一个",
            font=("SimHei", 14),
            bg='#3498db',
            fg='white',
            cursor='hand2',
            command=self.load_random_word
        )
        next_btn.pack(side=tk.LEFT, padx=10)
        
        close_btn = tk.Button(
            button_frame,
            text="关闭",
            font=("SimHei", 14),
            bg='#95a5a6',
            fg='white',
            cursor='hand2',
            command=self.window.destroy
        )
        close_btn.pack(side=tk.LEFT, padx=10)
    
    def load_random_word(self):
        """加载随机汉字"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT character, pinyin, meaning FROM chinese_words ORDER BY RANDOM() LIMIT 1")
            word = cursor.fetchone()
            
            if word:
                self.current_word = word
                self.character_label.config(text=word[0])
                self.show_answer = False
                self.pinyin_label.config(text="")
                self.meaning_label.config(text="")
                self.show_answer_btn.config(text="显示答案")
                
                # 记录学习历史
                cursor.execute(
                    "INSERT INTO practice_history (character, practice_type) VALUES (?, 'study')",
                    (word[0],)
                )
                conn.commit()
            else:
                messagebox.showinfo("提示", "字库为空！")
            
            conn.close()
                
        except sqlite3.Error as e:
            messagebox.showerror("数据库错误", f"加载数据失败: {e}")
    
    def toggle_answer(self):
        """切换显示/隐藏答案"""
        if not self.current_word:
            return
        
        if self.show_answer:
            # 隐藏答案
            self.pinyin_label.config(text="")
            self.meaning_label.config(text="")
            self.show_answer_btn.config(text="显示答案")
            self.show_answer = False
        else:
            # 显示答案
            self.pinyin_label.config(text=f"拼音: {self.current_word[1]}")
            self.meaning_label.config(text=f"含义: {self.current_word[2]}")
            self.show_answer_btn.config(text="隐藏答案")
            self.show_answer = True


class TracePracticeWindow:
    """描红练习窗口"""
    
    def __init__(self, parent, db_path):
        self.db_path = db_path
        self.current_word = None
        self.canvas_size = 400
        self.grid_size = 300  # 米字格大小
        self.strokes = []  # 存储用户的笔画
        
        self.window = tk.Toplevel(parent)
        self.window.title("描红练习")
        self.window.geometry("800x600")
        self.window.configure(bg='#f8f9fa')
        
        self.create_trace_interface()
        self.load_random_word()
    
    def create_trace_interface(self):
        """创建描红练习界面"""
        # 标题
        title_label = tk.Label(
            self.window,
            text="描红练习",
            font=("SimHei", 20, "bold"),
            bg='#f8f9fa',
            fg='#2c3e50'
        )
        title_label.pack(pady=20)
        
        # 主要内容框架
        main_frame = tk.Frame(self.window, bg='#f8f9fa')
        main_frame.pack(pady=10, fill='both', expand=True)
        
        # 左侧：汉字信息
        info_frame = tk.Frame(main_frame, bg='#f8f9fa')
        info_frame.pack(side='left', padx=20, fill='y')
        
        # 当前汉字显示
        self.char_display = tk.Label(
            info_frame,
            text="",
            font=("SimHei", 40, "bold"),
            bg='#ecf0f1',
            fg='#2c3e50',
            width=6,
            height=2,
            relief='raised',
            bd=2
        )
        self.char_display.pack(pady=20)
        
        # 拼音显示
        self.pinyin_display = tk.Label(
            info_frame,
            text="",
            font=("SimHei", 16),
            bg='#f8f9fa',
            fg='#3498db'
        )
        self.pinyin_display.pack(pady=5)
        
        # 含义显示
        self.meaning_display = tk.Label(
            info_frame,
            text="",
            font=("SimHei", 14),
            bg='#f8f9fa',
            fg='#27ae60'
        )
        self.meaning_display.pack(pady=5)
        
        # 右侧：描红画布
        canvas_frame = tk.Frame(main_frame, bg='#f8f9fa')
        canvas_frame.pack(side='right', padx=20, fill='both', expand=True)
        
        # 画布标题
        canvas_title = tk.Label(
            canvas_frame,
            text="在米字格中描写汉字",
            font=("SimHei", 14),
            bg='#f8f9fa',
            fg='#34495e'
        )
        canvas_title.pack(pady=10)
        
        # 创建画布
        self.canvas = tk.Canvas(
            canvas_frame,
            width=self.canvas_size,
            height=self.canvas_size,
            bg='white',
            relief='sunken',
            bd=2
        )
        self.canvas.pack(pady=10)
        
        # 绑定鼠标事件
        self.canvas.bind("<Button-1>", self.start_stroke)
        self.canvas.bind("<B1-Motion>", self.draw_stroke)
        self.canvas.bind("<ButtonRelease-1>", self.end_stroke)
        
        # 绘制米字格
        self.draw_grid()
        
        # 工具栏框架
        toolbar_frame = tk.Frame(canvas_frame, bg='#f8f9fa')
        toolbar_frame.pack(pady=10)
        
        # 笔画粗细控制
        tk.Label(toolbar_frame, text="笔画粗细:", font=("SimHei", 10), bg='#f8f9fa').pack(side=tk.LEFT, padx=5)
        self.stroke_width = tk.IntVar(value=4)
        stroke_scale = tk.Scale(
            toolbar_frame,
            from_=1, to=10,
            variable=self.stroke_width,
            orient=tk.HORIZONTAL,
            length=100,
            bg='#f8f9fa'
        )
        stroke_scale.pack(side=tk.LEFT, padx=5)
        
        # 颜色选择
        tk.Label(toolbar_frame, text="笔画颜色:", font=("SimHei", 10), bg='#f8f9fa').pack(side=tk.LEFT, padx=5)
        self.stroke_color = tk.StringVar(value='#e74c3c')
        colors = [('#e74c3c', '红色'), ('#3498db', '蓝色'), ('#27ae60', '绿色'), ('#8e44ad', '紫色'), ('#2c3e50', '黑色')]
        
        for color, name in colors:
            color_btn = tk.Radiobutton(
                toolbar_frame,
                text=name,
                variable=self.stroke_color,
                value=color,
                font=("SimHei", 8),
                bg='#f8f9fa',
                activebackground='#f8f9fa'
            )
            color_btn.pack(side=tk.LEFT, padx=2)
        
        # 按钮框架
        button_frame = tk.Frame(self.window, bg='#f8f9fa')
        button_frame.pack(pady=20)
        
        # 清除按钮
        clear_btn = tk.Button(
            button_frame,
            text="清除笔画",
            font=("SimHei", 12),
            bg='#e74c3c',
            fg='white',
            cursor='hand2',
            command=self.clear_strokes
        )
        clear_btn.pack(side=tk.LEFT, padx=10)
        
        # 显示/隐藏汉字
        self.show_char_btn = tk.Button(
            button_frame,
            text="显示汉字",
            font=("SimHei", 12),
            bg='#f39c12',
            fg='white',
            cursor='hand2',
            command=self.toggle_character_display
        )
        self.show_char_btn.pack(side=tk.LEFT, padx=10)
        
        # 撤销上一笔画
        undo_btn = tk.Button(
            button_frame,
            text="撤销",
            font=("SimHei", 12),
            bg='#9b59b6',
            fg='white',
            cursor='hand2',
            command=self.undo_last_stroke
        )
        undo_btn.pack(side=tk.LEFT, padx=10)
        
        # 下一个汉字
        next_btn = tk.Button(
            button_frame,
            text="下一个字",
            font=("SimHei", 12),
            bg='#3498db',
            fg='white',
            cursor='hand2',
            command=self.next_character
        )
        next_btn.pack(side=tk.LEFT, padx=10)
        
        # 练习模式切换
        self.practice_mode = tk.StringVar(value='描红')
        mode_btn = tk.Button(
            button_frame,
            text="切换模式",
            font=("SimHei", 12),
            bg='#16a085',
            fg='white',
            cursor='hand2',
            command=self.toggle_practice_mode
        )
        mode_btn.pack(side=tk.LEFT, padx=10)
        
        # 关闭窗口
        close_btn = tk.Button(
            button_frame,
            text="关闭",
            font=("SimHei", 12),
            bg='#95a5a6',
            fg='white',
            cursor='hand2',
            command=self.window.destroy
        )
        close_btn.pack(side=tk.LEFT, padx=10)
        
        # 初始化状态
        self.char_visible = False
    
    def draw_grid(self):
        """绘制米字格"""
        # 计算米字格位置（居中）
        start_x = (self.canvas_size - self.grid_size) // 2
        start_y = (self.canvas_size - self.grid_size) // 2
        end_x = start_x + self.grid_size
        end_y = start_y + self.grid_size
        
        # 存储网格边界用于后续绘制汉字
        self.grid_bounds = (start_x, start_y, end_x, end_y)
        
        # 绘制外框
        self.canvas.create_rectangle(
            start_x, start_y, end_x, end_y,
            outline='#2c3e50',
            width=3,
            tags='grid'
        )
        
        # 绘制中央十字线
        center_x = start_x + self.grid_size // 2
        center_y = start_y + self.grid_size // 2
        
        # 垂直中线
        self.canvas.create_line(
            center_x, start_y, center_x, end_y,
            fill='#7f8c8d',
            width=2,
            tags='grid'
        )
        
        # 水平中线
        self.canvas.create_line(
            start_x, center_y, end_x, center_y,
            fill='#7f8c8d',
            width=2,
            tags='grid'
        )
        
        # 绘制对角线
        # 左上到右下
        self.canvas.create_line(
            start_x, start_y, end_x, end_y,
            fill='#bdc3c7',
            width=1,
            dash=(5, 5),
            tags='grid'
        )
        
        # 右上到左下
        self.canvas.create_line(
            end_x, start_y, start_x, end_y,
            fill='#bdc3c7',
            width=1,
            dash=(5, 5),
            tags='grid'
        )
    
    def draw_character_guide(self):
        """在米字格中绘制汉字轮廓作为描红指导"""
        if not self.current_word:
            return
        
        # 清除之前的汉字
        self.canvas.delete('character')
        
        if self.char_visible:
            # 计算汉字位置（居中显示）
            center_x = self.grid_bounds[0] + self.grid_size // 2
            center_y = self.grid_bounds[1] + self.grid_size // 2
            
            # 绘制浅色汉字作为描红指导
            self.canvas.create_text(
                center_x, center_y,
                text=self.current_word[0],
                font=("SimHei", int(self.grid_size * 0.6), "bold"),
                fill='#ecf0f1',
                tags='character'
            )
    
    def start_stroke(self, event):
        """开始绘制笔画"""
        self.last_x = event.x
        self.last_y = event.y
        # 创建新的笔画
        self.current_stroke = []
    
    def draw_stroke(self, event):
        """绘制笔画"""
        if hasattr(self, 'last_x') and hasattr(self, 'last_y'):
            # 绘制线条
            line_id = self.canvas.create_line(
                self.last_x, self.last_y, event.x, event.y,
                fill=self.stroke_color.get(),
                width=self.stroke_width.get(),
                capstyle='round',
                smooth=True,
                tags='stroke'
            )
            
            # 记录笔画
            self.current_stroke.append(line_id)
            
            self.last_x = event.x
            self.last_y = event.y
    
    def end_stroke(self, event):
        """结束绘制笔画"""
        if hasattr(self, 'current_stroke'):
            self.strokes.append(self.current_stroke)
    
    def clear_strokes(self):
        """清除所有笔画"""
        self.canvas.delete('stroke')
        self.strokes = []
    
    def toggle_character_display(self):
        """切换汉字显示/隐藏"""
        self.char_visible = not self.char_visible
        
        if self.char_visible:
            self.show_char_btn.config(text="隐藏汉字")
            self.draw_character_guide()
        else:
            self.show_char_btn.config(text="显示汉字")
            self.canvas.delete('character')
    
    def load_random_word(self):
        """加载随机汉字"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT character, pinyin, meaning FROM chinese_words ORDER BY RANDOM() LIMIT 1")
            word = cursor.fetchone()
            
            if word:
                self.current_word = word
                self.char_display.config(text=word[0])
                self.pinyin_display.config(text=f"拼音: {word[1]}")
                self.meaning_display.config(text=f"含义: {word[2]}")
                
                # 记录描红练习历史
                cursor.execute(
                    "INSERT INTO practice_history (character, practice_type) VALUES (?, 'trace')",
                    (word[0],)
                )
                conn.commit()
                
                # 如果当前显示汉字，更新指导
                if self.char_visible:
                    self.draw_character_guide()
            else:
                messagebox.showinfo("提示", "字库为空！")
            
            conn.close()
                
        except sqlite3.Error as e:
            messagebox.showerror("数据库错误", f"加载数据失败: {e}")
    
    def next_character(self):
        """加载下一个汉字"""
        self.clear_strokes()
        self.load_random_word()
    
    def undo_last_stroke(self):
        """撤销最后一笔画"""
        if self.strokes:
            # 获取最后一笔画
            last_stroke = self.strokes.pop()
            # 删除该笔画的所有线段
            for line_id in last_stroke:
                self.canvas.delete(line_id)
    
    def toggle_practice_mode(self):
        """切换练习模式"""
        current_mode = self.practice_mode.get()
        if current_mode == '描红':
            self.practice_mode.set('临摹')
            # 临摹模式：不显示汉字轮廓
            self.char_visible = False
            self.canvas.delete('character')
            self.show_char_btn.config(text="显示汉字", state='disabled')
        else:
            self.practice_mode.set('描红')
            # 描红模式：可以显示汉字轮廓
            self.show_char_btn.config(state='normal')
        
        # 更新模式提示
        self.window.title(f"描红练习 - {self.practice_mode.get()}模式")


if __name__ == "__main__":
    root = tk.Tk()
    app = ChineseLearningApp(root)
    root.mainloop()