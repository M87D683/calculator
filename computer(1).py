# Python file
"""
简单计算器
"""

import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("计算器")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        
        self.expression = ""
        self.result_var = tk.StringVar()
        
        # 显示屏幕
        entry = tk.Entry(root, textvariable=self.result_var, font=('Arial', 20),
                        justify='right', bd=10, relief=tk.GROOVE)
        entry.grid(row=0, column=0, columnspan=4, sticky='nsew', padx=5, pady=5)
        
        # 按钮布局
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '=', '+',
            'C'
        ]
        
        row, col = 1, 0
        for button in buttons:
            if button == 'C':
                btn = tk.Button(root, text=button, command=self.clear,
                              bg='#ff6b6b', fg='white', font=('Arial', 12))
            elif button == '=':
                btn = tk.Button(root, text=button, command=self.calculate,
                              bg='#4ecdc4', fg='white', font=('Arial', 12))
            else:
                btn = tk.Button(root, text=button, command=lambda x=button: self.append(x),
                              font=('Arial', 12))
            
            btn.grid(row=row, column=col, sticky='nsew', padx=2, pady=2, ipady=10)
            col += 1
            if col > 3:
                col = 0
                row += 1
        
        # 设置网格权重
        for i in range(5):
            root.grid_rowconfigure(i, weight=1)
        for i in range(4):
            liroot.grid_columnconfigure(i, weight=1)
    
    def append(self, value):
        self.expression += str(value)
        self.result_var.set(self.expression)
    
    def calculate(self):
        try:
            result = eval(self.expression)
            self.result_var.set(result)
            self.expression = str(result)
        except:
            self.result_var.set("错误")
            self.expression = ""
    
    def clear(self):
        self.expression = ""
        self.result_var.set("")

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()