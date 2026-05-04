import tkinter as tk
from tkinter import filedialog, messagebox

class TextFilterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("TXT 行筛选工具")

        self.lines = []
        self.index = 0
        self.kept_lines = []

        # UI
        self.label = tk.Label(root, text="请选择一个txt文件", wraplength=600, font=("Arial", 14), justify="left")
        self.label.pack(padx=20, pady=20)

        self.progress = tk.Label(root, text="")
        self.progress.pack()

        self.btn = tk.Button(root, text="打开文件", command=self.load_file)
        self.btn.pack(pady=10)

        # 绑定按键（无需回车）
        root.bind("<y>", self.keep_line)
        root.bind("<n>", self.skip_line)
        root.bind("<q>", self.quit_app)

        root.bind("<Y>", self.keep_line)
        root.bind("<N>", self.skip_line)
        root.bind("<Q>", self.quit_app)

    def load_file(self):
        path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
        if not path:
            return

        self.input_path = path
        self.output_path = path.replace(".txt", "_filtered.txt")

        with open(path, "r", encoding="utf-8") as f:
            self.lines = f.readlines()

        self.index = 0
        self.kept_lines = []

        self.show_line()

    def show_line(self):
        if self.index >= len(self.lines):
            self.finish()
            return

        line = self.lines[self.index].strip()
        self.label.config(text=line if line else "(空行)")
        self.progress.config(text=f"{self.index + 1} / {len(self.lines)}")

    def keep_line(self, event=None):
        if self.index < len(self.lines):
            self.kept_lines.append(self.lines[self.index])
            self.index += 1
            self.show_line()

    def skip_line(self, event=None):
        if self.index < len(self.lines):
            self.index += 1
            self.show_line()

    def quit_app(self, event=None):
        self.finish()

    def finish(self):
        if hasattr(self, "output_path"):
            with open(self.output_path, "w", encoding="utf-8") as f:
                f.writelines(self.kept_lines)

            messagebox.showinfo("完成", f"已保存到:\n{self.output_path}")

        self.root.quit()


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("700x300")
    app = TextFilterGUI(root)
    root.mainloop()