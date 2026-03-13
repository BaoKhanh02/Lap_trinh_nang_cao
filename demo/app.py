import tkinter as tk
from tkinter import ttk, messagebox
import math

# =====================================
# ĐỆ QUY SINH PHÂN PHỐI
# x1 + x2 + ... + xn = total
# =====================================
def generate_distribution(total, n, index=0, current=None):

    if current is None:
        current = []

    if index == n - 1:
        yield current + [total - sum(current)]
        return

    for i in range(total - sum(current) + 1):
        yield from generate_distribution(
            total,
            n,
            index + 1,
            current + [i]
        )

# =====================================
# HOÁN VỊ LẶP
# =====================================
def permutation_count(dist):

    total = sum(dist)
    result = math.factorial(total)

    for x in dist:
        result //= math.factorial(x)

    return result

# =====================================
# TÍNH B → A NGẪU NHIÊN (WORST CASE)
# =====================================
def min_marbles_needed_random(initial, move, k):

    n = len(initial)

    # Trường hợp xấu nhất khi A -> B
    remove = []
    remain = move

    for a in initial:
        r = min(a, remain)
        remove.append(r)
        remain -= r

    # Số bi còn lại trong A
    A = []
    B = []

    for i in range(n):
        A.append(initial[i] - remove[i])
        B.append(initial[i] + remove[i])

    total_B = sum(B)

    need_move = 0

    for i in range(n):

        need = max(0, k - A[i])

        if need > 0:

            # worst case: lấy hết bi khác trước
            candidate = (total_B - B[i]) + need

            need_move = max(need_move, candidate)

    return need_move

# =====================================
# GIAO DIỆN
# =====================================
class MarbleApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Phân tích bài toán n loại bi")
        self.root.geometry("900x650")

        self.create_ui()

    # =================================
    def create_ui(self):

        title = tk.Label(
            self.root,
            text="PHÂN TÍCH BÀI TOÁN N LOẠI BI",
            font=("Segoe UI",20,"bold")
        )
        title.pack(pady=15)

        frame = tk.Frame(self.root)
        frame.pack()

        labels = [
            "Số loại bi (n):",
            "Số viên mỗi loại ban đầu:",
            "Số viên chuyển A → B (m):",
            "Tối thiểu mỗi loại cần có (k):"
        ]

        self.entries = []

        for i,text in enumerate(labels):

            tk.Label(frame,text=text,font=("Segoe UI",11))\
                .grid(row=i,column=0,pady=8,padx=10)

            entry = tk.Entry(frame,width=15)
            entry.grid(row=i,column=1)

            self.entries.append(entry)

        tk.Button(
            self.root,
            text="TÍNH TOÁN",
            command=self.calculate,
            font=("Segoe UI",12,"bold"),
            bg="#4CAF50",
            fg="white"
        ).pack(pady=10)

        columns = ["Loại "+str(i+1) for i in range(10)]
        columns.append("Hoán vị")

        self.tree = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings",
            height=15
        )

        for col in columns:
            self.tree.heading(col,text=col)
            self.tree.column(col,width=80,anchor="center")

        self.tree.pack(pady=10)

        self.result = tk.Label(
            self.root,
            font=("Segoe UI",12,"bold")
        )
        self.result.pack(pady=10)

    # =================================
    def calculate(self):

        try:

            n = int(self.entries[0].get())
            a = int(self.entries[1].get())
            m = int(self.entries[2].get())
            k = int(self.entries[3].get())

            initial = [a]*n

            for row in self.tree.get_children():
                self.tree.delete(row)

            total_perm = 0
            total_comb = 0

            for dist in generate_distribution(m,n):

                if all(dist[i] <= initial[i] for i in range(n)):

                    perm = permutation_count(dist)

                    total_perm += perm
                    total_comb += 1

                    row = dist + [""]*(10-len(dist))
                    row.append(perm)

                    self.tree.insert("", "end", values=row)

            need = min_marbles_needed_random(initial,m,k)

            self.result.config(
                text=f"Cần chuyển tối thiểu B → A: {need}   |   "
                     f"Tổng tổ hợp: {total_comb}   |   "
                     f"Tổng hoán vị: {total_perm}"
            )

        except:
            messagebox.showerror("Lỗi","Dữ liệu không hợp lệ!")

# =====================================
# CHẠY CHƯƠNG TRÌNH
# =====================================
root = tk.Tk()
app = MarbleApp(root)
root.mainloop()