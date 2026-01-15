import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import os
import sys

# ==========================
# ỨNG DỤNG MR HOP THANOS
# ==========================

class MrHopThanosApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mr hop thanos")
        self.root.geometry("600x350")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e1e")

        self.input_file = tk.StringVar()
        self.keyword = tk.StringVar()

        self.create_style()
        self.create_widgets()

    def create_style(self):
        style = ttk.Style()
        style.theme_use("default")

        style.configure(
            "TProgressbar",
            troughcolor="#2b2b2b",
            background="#00ff99",
            thickness=20
        )

    def create_widgets(self):
        # ===== CHỌN FILE =====
        frame_file = tk.LabelFrame(
            self.root,
            text=" Chọn file đầu vào (.txt) ",
            bg="#1e1e1e",
            fg="#ffffff",
            bd=1
        )
        frame_file.pack(fill="x", padx=15, pady=10)

        entry_file = tk.Entry(
            frame_file,
            textvariable=self.input_file,
            bg="#2b2b2b",
            fg="#ffffff",
            insertbackground="white"
        )
        entry_file.pack(side="left", fill="x", expand=True, padx=10, pady=10)

        btn_browse = tk.Button(
            frame_file,
            text="Browse",
            command=self.browse_file,
            bg="#444444",
            fg="white",
            width=10
        )
        btn_browse.pack(side="right", padx=10)

        # ===== TỪ KHÓA =====
        frame_keyword = tk.LabelFrame(
            self.root,
            text=" Nhập từ khóa cần tìm ",
            bg="#1e1e1e",
            fg="#ffffff",
            bd=1
        )
        frame_keyword.pack(fill="x", padx=15, pady=10)

        entry_keyword = tk.Entry(
            frame_keyword,
            textvariable=self.keyword,
            bg="#2b2b2b",
            fg="#ffffff",
            insertbackground="white"
        )
        entry_keyword.pack(side="left", fill="x", expand=True, padx=10, pady=10)

        btn_find = tk.Button(
            frame_keyword,
            text="Find",
            command=self.start_find,
            bg="#00aa88",
            fg="black",
            width=10
        )
        btn_find.pack(side="right", padx=10)

        # ===== TIẾN TRÌNH =====
        frame_progress = tk.Frame(self.root, bg="#1e1e1e")
        frame_progress.pack(fill="x", padx=15, pady=10)

        self.progress = ttk.Progressbar(
            frame_progress,
            orient="horizontal",
            length=500,
            mode="determinate"
        )
        self.progress.pack(pady=5)

        self.status_label = tk.Label(
            frame_progress,
            text="Sẵn sàng.",
            bg="#1e1e1e",
            fg="#aaaaaa"
        )
        self.status_label.pack()

        # ===== MỞ THƯ MỤC =====
        self.btn_open_folder = tk.Button(
            self.root,
            text="Mở thư mục chứa kết quả",
            command=self.open_output_folder,
            bg="#444444",
            fg="white",
            state="disabled"
        )
        self.btn_open_folder.pack(pady=10)

    # ==========================
    # CHỨC NĂNG
    # ==========================

    def browse_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Text files", "*.txt")]
        )
        if file_path:
            self.input_file.set(file_path)

    def start_find(self):
        if not self.input_file.get() or not self.keyword.get():
            messagebox.showwarning("Thiếu thông tin", "Vui lòng chọn file và nhập từ khóa.")
            return

        self.progress["value"] = 0
        self.status_label.config(text="Đang xử lý...")
        self.btn_open_folder.config(state="disabled")

        thread = threading.Thread(target=self.find_keyword)
        thread.start()

    def find_keyword(self):
        input_path = self.input_file.get()
        keyword = self.keyword.get().lower()
        output_path = os.path.join(os.getcwd(), "output.txt")

        try:
            # Đếm số dòng để tính tiến trình
            with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
                total_lines = sum(1 for _ in f)

            matched_lines = 0
            processed = 0

            with open(input_path, "r", encoding="utf-8", errors="ignore") as infile, \
                 open(output_path, "w", encoding="utf-8") as outfile:

                for line in infile:
                    processed += 1
                    if keyword in line.lower():
                        outfile.write(line)
                        matched_lines += 1

                    progress_value = (processed / total_lines) * 100
                    self.progress["value"] = progress_value
                    self.root.update_idletasks()

            self.status_label.config(
                text=f"Hoàn tất! Đã tạo file output.txt ({matched_lines} dòng)."
            )
            self.btn_open_folder.config(state="normal")
            messagebox.showinfo("Thành công", "Đã tạo file output.txt thành công.")

        except Exception as e:
            messagebox.showerror("Lỗi", str(e))
            self.status_label.config(text="Có lỗi xảy ra.")

    def open_output_folder(self):
        folder = os.getcwd()
        if sys.platform == "win32":
            os.startfile(folder)
        elif sys.platform == "darwin":
            os.system(f"open '{folder}'")
        else:
            os.system(f"xdg-open '{folder}'")


# ==========================
# CHẠY CHƯƠNG TRÌNH
# ==========================

if __name__ == "__main__":
    root = tk.Tk()
    app = MrHopThanosApp(root)
    root.mainloop()