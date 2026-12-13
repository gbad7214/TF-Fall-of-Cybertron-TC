import os
import tkinter as tk
from tkinter import filedialog, messagebox

DEFAULT_CHARSET = r"D:\DFU\TFOC_繁中專案\03_翻譯與打包工具區\pack_work\udk_charset_utf16_singleline.txt"


def read_text_smart(path):
    for enc in ("utf-16", "utf-8-sig", "utf-8", "cp950", "gbk"):
        try:
            with open(path, "r", encoding=enc) as f:
                return f.read()
        except (UnicodeDecodeError, UnicodeError):
            continue
    raise ValueError(f"無法辨識檔案編碼：{path}")


def collect_text(target_path):
    if os.path.isfile(target_path):
        return read_text_smart(target_path), 1
    if os.path.isdir(target_path):
        texts = []
        count = 0
        for root, _, files in os.walk(target_path):
            for name in files:
                if name.lower().endswith((".txt", ".int")):
                    texts.append(read_text_smart(os.path.join(root, name)))
                    count += 1
        return "".join(texts), count
    raise FileNotFoundError("找不到指定的檔案或資料夾。")


class CharsetCheckerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("TFOC 字集防呆比對工具")
        self.root.geometry("660x460")
        self.root.resizable(True, True)

        # 1. 基準字集檔路徑
        tk.Label(root, text="基準字集檔路徑 (udk_charset)：", anchor="w").pack(fill="x", padx=12, pady=(12, 2))
        frame_charset = tk.Frame(root)
        frame_charset.pack(fill="x", padx=12)
        self.charset_var = tk.StringVar(value=DEFAULT_CHARSET)
        tk.Entry(frame_charset, textvariable=self.charset_var).pack(side="left", fill="x", expand=True, ipady=3)
        tk.Button(frame_charset, text="瀏覽...", width=10, command=self.browse_charset).pack(side="left", padx=(6, 0))

        # 2. 新文本路徑
        tk.Label(root, text="新文本路徑（貼上 .txt / .int 檔案路徑，或整個資料夾路徑）：", anchor="w").pack(fill="x", padx=12, pady=(10, 2))
        frame_target = tk.Frame(root)
        frame_target.pack(fill="x", padx=12)
        self.target_var = tk.StringVar()
        tk.Entry(frame_target, textvariable=self.target_var).pack(side="left", fill="x", expand=True, ipady=3)
        tk.Button(frame_target, text="選檔案...", width=9, command=self.browse_file).pack(side="left", padx=(6, 0))
        tk.Button(frame_target, text="選資料夾...", width=9, command=self.browse_folder).pack(side="left", padx=(4, 0))

        # 3. 操作按鈕列
        frame_btn = tk.Frame(root)
        frame_btn.pack(fill="x", padx=12, pady=12)
        tk.Button(
            frame_btn,
            text="開始比對",
            width=16,
            bg="#2b6cb0",
            fg="white",
            font=("Microsoft JhengHei UI", 10, "bold"),
            command=self.run_check,
        ).pack(side="left", ipady=2)
        tk.Button(frame_btn, text="複製缺字清單", width=14, command=self.copy_missing).pack(side="left", padx=(10, 0), ipady=2)
        tk.Button(frame_btn, text="清空路徑", width=10, command=lambda: self.target_var.set("")).pack(side="right", ipady=2)

        # 4. 結果顯示區
        tk.Label(root, text="比對結果：", anchor="w").pack(fill="x", padx=12, pady=(0, 2))
        self.result_box = tk.Text(root, font=("Microsoft JhengHei UI", 10), wrap="word", height=14)
        self.result_box.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        self.last_missing_str = ""

    def clean_path(self, raw):
        return raw.strip().strip('"').strip("'")

    def browse_charset(self):
        path = filedialog.askopenfilename(title="選擇基準字集檔", filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if path:
            self.charset_var.set(os.path.normpath(path))

    def browse_file(self):
        path = filedialog.askopenfilename(title="選擇要檢查的文本檔", filetypes=[("Text / INT files", "*.txt *.int"), ("All files", "*.*")])
        if path:
            self.target_var.set(os.path.normpath(path))

    def browse_folder(self):
        path = filedialog.askdirectory(title="選擇要整批掃描的資料夾")
        if path:
            self.target_var.set(os.path.normpath(path))

    def copy_missing(self):
        if not self.last_missing_str:
            messagebox.showinfo("提示", "目前沒有缺字可複製。")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(self.last_missing_str)
        messagebox.showinfo("已複製", f"已複製 {len(self.last_missing_str)} 個缺字到剪貼簿。")

    def run_check(self):
        self.result_box.delete("1.0", tk.END)
        self.last_missing_str = ""

        charset_path = self.clean_path(self.charset_var.get())
        target_path = self.clean_path(self.target_var.get())

        if not charset_path or not os.path.isfile(charset_path):
            messagebox.showerror("錯誤", "找不到基準字集檔，請確認路徑是否正確。")
            return
        if not target_path:
            messagebox.showwarning("提示", "請先貼上或選擇要檢查的新文本路徑。")
            return

        try:
            ignore_chars = {"\r", "\n", "\t", "\x00", "\ufeff"}
            charset_text = read_text_smart(charset_path)
            base_chars = set(charset_text) - ignore_chars

            new_text, file_count = collect_text(target_path)
            if file_count == 0:
                messagebox.showwarning("提示", "該資料夾內沒有找到任何 .txt 或 .int 檔案。")
                return

            target_chars = set(new_text) - ignore_chars
            missing_chars = sorted(target_chars - base_chars)

            lines = [
                f"基準字集總數：{len(base_chars)} 字",
                f"掃描檔案數量：{file_count} 個（共含 {len(target_chars)} 個不重複字元）",
                "-" * 50,
            ]

            if not missing_chars:
                lines.append("✅ 檢查通過！所有字元皆在現有字集內，可直接封包，進遊戲不會出現方塊。")
            else:
                self.last_missing_str = "".join(missing_chars)
                lines.append(f"⚠️ 發現 {len(missing_chars)} 個超出字集的新字（直接封包會變方塊）：\n")
                lines.append("【逐字檢視】")
                lines.append(" ".join(missing_chars))
                lines.append("\n【連續字串（可直接複製補進字集）】")
                lines.append(self.last_missing_str)

            self.result_box.insert("1.0", "\n".join(lines))

        except Exception as e:
            messagebox.showerror("執行失敗", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = CharsetCheckerApp(root)
    root.mainloop()