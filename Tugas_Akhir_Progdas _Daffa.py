import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# Class Task (OOP)
class Task:
    def __init__(self, title, deadline, difficulty):
        self.__title = title
        self.__deadline = deadline
        self.__difficulty = difficulty

    # Getter & Setter
    def get_title(self):
        return self.__title
    
    def get_deadline(self):
        return self.__deadline
    
    def get_difficulty(self):
        return self.__difficulty

    def set_title(self, title):
        self.__title = title

    def set_deadline(self, deadline):
        self.__deadline = deadline

    def set_difficulty(self, difficulty):
        self.__difficulty = difficulty

    # Polymorphism: cara tampil beda
    def display(self):
        return f"{self.__title} | Deadline: {self.__deadline} | Difficulty: {self.__difficulty}"

# GUI
class TaskOrganizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Organizer Tugas")
        # Atur warna latar utama
        self.root.configure(bg="#0047AB")
        self.tasks = []

        # Input form
        tk.Label(root, text="Judul Tugas", bg="#0047AB", fg="white").pack()
        self.entry_title = tk.Entry(root)
        self.entry_title.pack()

        # Deadline: pisah menjadi hari, bulan, dan jam
        tk.Label(root, text="Deadline - Tanggal (DD)", bg="#0047AB", fg="white").pack()
        self.entry_day = tk.Entry(root, width=5)
        self.entry_day.pack()

        tk.Label(root, text="Bulan (1-12)", bg="#0047AB", fg="white").pack()
        self.month_var = tk.StringVar(value=str(datetime.now().month))
        month_options = [str(i) for i in range(1, 13)]
        self.option_month = tk.OptionMenu(root, self.month_var, *month_options)
        # Sesuaikan warna tampilan OptionMenu agar menyatu dengan latar
        try:
            self.option_month.config(bg="#0047AB", fg="white", activebackground="#0047AB")
        except Exception:
            pass
        self.option_month.pack()

        tk.Label(root, text="Jam (HH:MM)", bg="#0047AB", fg="white").pack()
        self.entry_time = tk.Entry(root)
        self.entry_time.pack()

        tk.Label(root, text="Tingkat Kesulitan", bg="#0047AB", fg="white").pack()
        # Dropdown untuk tingkat kesulitan
        self.difficulty_var = tk.StringVar(value="Sedang")
        options = ["Mudah", "Sedang", "Sulit"]
        self.option_difficulty = tk.OptionMenu(root, self.difficulty_var, *options)
        try:
            self.option_difficulty.config(bg="#0047AB", fg="white", activebackground="#0047AB")
        except Exception:
            pass
        self.option_difficulty.pack()

        # Tombol
        tk.Button(root, text="Tambah Tugas", command=self.add_task).pack(pady=5)
        tk.Button(root, text="Cek Deadline", command=self.check_deadline).pack(pady=5)
        tk.Button(root, text="Edit Tugas", command=self.edit_task).pack(pady=5)
        tk.Button(root, text="Hapus Tugas", command=self.delete_task).pack(pady=5)

        # Tentukan lebar/tinggi area hasil supaya konsisten
        self.result_width = 70
        # Gunakan satu variabel tinggi untuk menyamakan panjang kedua kotak
        self.result_area_height = 12

        # Frame untuk area hasil agar lebar keduanya konsisten
        self.results_frame = tk.Frame(root, bg="#0047AB")
        self.results_frame.pack(pady=10)

        # Gunakan font dan border yang sama supaya ukuran visual identik
        common_font = ("Arial", 10)
        common_bd = 1
        common_relief = "solid"

        # Listbox buat nampilin tugas (lebih besar) - ubah background hasil
        self.listbox = tk.Listbox(self.results_frame, width=self.result_width, height=self.result_area_height, bg="#87CEEB", fg="black", font=common_font, bd=common_bd, relief=common_relief)
        self.listbox.pack(side=tk.TOP, fill=tk.X)

        # Area teks untuk menampilkan deadline terdekat dan info lain
        tk.Label(self.results_frame, text="Info Deadline Terdekat", bg="#0047AB", fg="white").pack()
        self.text_info = tk.Text(self.results_frame, width=self.result_width, height=self.result_area_height, bg="#87CEEB", fg="black", font=common_font, bd=common_bd, relief=common_relief, wrap='none')
        self.text_info.pack(side=tk.TOP, fill=tk.X)

    def add_task(self):
        title = self.entry_title.get()
        day = self.entry_day.get().strip()
        month = self.month_var.get().strip()
        time_str = self.entry_time.get().strip()
        difficulty = self.difficulty_var.get()

        deadline = f"{day} {month} {time_str}"

        if not title or not deadline or not difficulty:
            messagebox.showwarning("Warning", "Semua field harus diisi!")
            return

        task = Task(title, deadline, difficulty)
        self.tasks.append(task)
        self.listbox.insert(tk.END, task.display())

    def check_deadline(self):
        # Temukan deadline terdekat dari daftar tugas dan tampilkan di area teks
        now = datetime.now()
        nearest = None
        nearest_task = None
        for task in self.tasks:
            try:
                s = task.get_deadline().strip()
                parts = s.split()
                if len(parts) != 3:
                    raise ValueError
                day = int(parts[0])
                month = int(parts[1])
                time_part = parts[2]
                t = datetime.strptime(time_part, "%H:%M")
                hour = t.hour
                minute = t.minute

                # Coba tahun ini, jika sudah lewat, gunakan tahun berikutnya
                try:
                    candidate = datetime(now.year, month, day, hour, minute)
                except ValueError:
                    # tanggal tidak valid (mis. 31 Februari)
                    raise ValueError
                if candidate < now:
                    candidate = datetime(now.year + 1, month, day, hour, minute)

                delta = candidate - now
                if nearest is None or delta < nearest:
                    nearest = delta
                    nearest_task = (task, candidate)
            except ValueError:
                # lewati tugas yang formatnya salah
                continue

        self.text_info.delete("1.0", tk.END)
        if nearest_task is None:
            self.text_info.insert(tk.END, "Tidak ada deadline yang valid atau format salah pada semua tugas.\n")
            return

        task, dt = nearest_task
        info = (f"Tugas terdekat: {task.get_title()}\n"
                f"Deadline: {dt.strftime('%d-%m-%Y %H:%M')}\n"
                f"Sisa waktu: {str(nearest).split('.')[0]}\n"
                f"Kesulitan: {task.get_difficulty()}\n")
        self.text_info.insert(tk.END, info)

    def edit_task(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Pilih tugas yang ingin diedit!")
            return
        
        index = selected[0]
        task = self.tasks[index]
        
        # Buat window dialog untuk edit
        edit_window = tk.Toplevel(self.root)
        edit_window.title("Edit Tugas")
        edit_window.configure(bg="#0047AB")
        
        # Parse deadline yang ada untuk ditampilkan di form
        current_deadline = task.get_deadline().strip()
        parts = current_deadline.split()
        
        # Label dan entry untuk judul
        tk.Label(edit_window, text="Judul Tugas", bg="#0047AB", fg="white").pack()
        entry_title = tk.Entry(edit_window)
        entry_title.insert(0, task.get_title())
        entry_title.pack()
        
        # Deadline - Tanggal
        tk.Label(edit_window, text="Deadline - Tanggal (DD)", bg="#0047AB", fg="white").pack()
        entry_day = tk.Entry(edit_window, width=5)
        entry_day.insert(0, parts[0] if len(parts) > 0 else "")
        entry_day.pack()
        
        # Bulan
        tk.Label(edit_window, text="Bulan (1-12)", bg="#0047AB", fg="white").pack()
        month_var = tk.StringVar(value=parts[1] if len(parts) > 1 else "1")
        month_options = [str(i) for i in range(1, 13)]
        option_month = tk.OptionMenu(edit_window, month_var, *month_options)
        try:
            option_month.config(bg="#0047AB", fg="white", activebackground="#0047AB")
        except Exception:
            pass
        option_month.pack()
        
        # Jam
        tk.Label(edit_window, text="Jam (HH:MM)", bg="#0047AB", fg="white").pack()
        entry_time = tk.Entry(edit_window)
        entry_time.insert(0, parts[2] if len(parts) > 2 else "")
        entry_time.pack()
        
        # Tingkat Kesulitan
        tk.Label(edit_window, text="Tingkat Kesulitan", bg="#0047AB", fg="white").pack()
        difficulty_var = tk.StringVar(value=task.get_difficulty())
        options = ["Mudah", "Sedang", "Sulit"]
        option_difficulty = tk.OptionMenu(edit_window, difficulty_var, *options)
        try:
            option_difficulty.config(bg="#0047AB", fg="white", activebackground="#0047AB")
        except Exception:
            pass
        option_difficulty.pack()
        
        # Tombol Simpan
        def save_changes():
            new_title = entry_title.get()
            new_day = entry_day.get().strip()
            new_month = month_var.get().strip()
            new_time = entry_time.get().strip()
            new_difficulty = difficulty_var.get()
            new_deadline = f"{new_day} {new_month} {new_time}"
            
            if not new_title or not new_deadline or not new_difficulty:
                messagebox.showwarning("Warning", "Semua field harus diisi!")
                return
            
            task.set_title(new_title)
            task.set_deadline(new_deadline)
            task.set_difficulty(new_difficulty)
            
            # Update listbox
            self.listbox.delete(index)
            self.listbox.insert(index, task.display())
            
            messagebox.showinfo("Success", "Tugas berhasil diedit!")
            edit_window.destroy()
        
        tk.Button(edit_window, text="Simpan", command=save_changes).pack(pady=10)

    def delete_task(self):
        selected = self.listbox.curselection()
        if selected:
            index = selected[0]
            self.listbox.delete(index)
            del self.tasks[index]

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskOrganizer(root)
    root.mainloop()