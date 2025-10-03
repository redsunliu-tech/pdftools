import tkinter as tk
from tkinter import scrolledtext, filedialog, messagebox
import os
from PIL import Image
import img2pdf

class PDFToolApp:
    def __init__(self, root):
        root.title("PDF工具")
        root.geometry("700x400")

        self.selected_files = []

        # 主框架
        main_frame = tk.Frame(root)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # 左侧按钮区
        left_frame = tk.Frame(main_frame, width=150)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

        self.btn_select = tk.Button(left_frame, text="选择文件/文件夹", command=self.select_files_or_folder)
        self.btn_select.pack(fill=tk.X, pady=10)

        self.btn_convert = tk.Button(left_frame, text="转换成PDF", command=self.convert_to_pdf)
        self.btn_convert.pack(fill=tk.X, pady=10)

        self.btn_clear = tk.Button(left_frame, text="清除", command=self.clear_all)
        self.btn_clear.pack(fill=tk.X, pady=10)

        # 右侧信息区
        right_frame = tk.Frame(main_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        # 上方信息框
        tk.Label(right_frame, text="选择的文件/文件夹信息：").pack(anchor=tk.W)
        self.info_selected = scrolledtext.ScrolledText(right_frame, height=7)
        self.info_selected.pack(fill=tk.X, padx=5, pady=5)

        # 下方信息框
        tk.Label(right_frame, text="转换结果信息：").pack(anchor=tk.W)
        self.info_result = scrolledtext.ScrolledText(right_frame, height=10)
        self.info_result.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    def select_files_or_folder(self):
        self.selected_files.clear()
        self.info_selected.delete(1.0, tk.END)
        choice = messagebox.askquestion("选择类型", "选择文件夹请点‘是’，选择图片文件请点‘否’")
        if choice == 'yes':
            folder = filedialog.askdirectory(title="选择图片文件夹")
            if folder:
                # 支持常见图片格式
                exts = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif')
                files = [os.path.join(folder, f) for f in os.listdir(folder) if f.lower().endswith(exts)]
                self.selected_files = files
                self.info_selected.insert(tk.END, f"文件夹: {folder}\n")
                for f in files:
                    self.info_selected.insert(tk.END, f"{f}\n")
        else:
            files = filedialog.askopenfilenames(title="选择图片文件", filetypes=[("图片文件", "*.jpg *.jpeg *.png *.bmp *.tiff *.gif")])
            self.selected_files = list(files)
            for f in files:
                self.info_selected.insert(tk.END, f"{f}\n")

    def convert_to_pdf(self):
        self.info_result.delete(1.0, tk.END)
        if not self.selected_files:
            self.info_result.insert(tk.END, "未选择任何图片文件！\n")
            return
        try:
            # 目标PDF文件名
            if len(self.selected_files) == 1:
                pdf_path = os.path.splitext(self.selected_files[0])[0] + ".pdf"
            else:
                # 多文件合并为一个PDF
                first_dir = os.path.dirname(self.selected_files[0])
                pdf_path = os.path.join(first_dir, "merged_images.pdf")
            # 转换
            with open(pdf_path, "wb") as f:
                f.write(img2pdf.convert(self.selected_files))
            self.info_result.insert(tk.END, f"成功转换为PDF文件：\n{pdf_path}\n")
        except Exception as e:
            self.info_result.insert(tk.END, f"转换失败：{str(e)}\n")

    def clear_all(self):
        self.selected_files.clear()
        self.info_selected.delete(1.0, tk.END)
        self.info_result.delete(1.0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = PDFToolApp(root)
    root.mainloop()