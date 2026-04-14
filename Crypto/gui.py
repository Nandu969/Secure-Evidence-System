import tkinter as tk
from tkinter import filedialog
from evidence import store_file, verify_file
from auth import login, register

current_file = None

# ---------- LOGIN ----------
def show_login():
    def do_login():
        if login(username.get(), password.get()):
            login_window.destroy()
            show_dashboard()
        else:
            status_label.config(text="Invalid Login", fg="red")

    def do_register():
        register(username.get(), password.get())
        status_label.config(text="User Registered", fg="#00ffcc")

    login_window = tk.Tk()
    login_window.title("Secure Login")
    login_window.geometry("350x300")
    login_window.configure(bg="#1e1e1e")

    tk.Label(login_window, text="Login", font=("Arial", 18), bg="#1e1e1e", fg="white").pack(pady=10)

    username = tk.Entry(login_window)
    username.pack(pady=5)

    password = tk.Entry(login_window, show="*")
    password.pack(pady=5)

    tk.Button(login_window, text="Login", command=do_login, bg="#00adb5", fg="white").pack(pady=5)
    tk.Button(login_window, text="Register", command=do_register, bg="#393e46", fg="white").pack(pady=5)

    status_label = tk.Label(login_window, text="", bg="#1e1e1e")
    status_label.pack()

    login_window.mainloop()

# ---------- DASHBOARD ----------
def show_dashboard():
    global current_file

    def upload_file():
        global current_file
        filepath = filedialog.askopenfilename()

        if filepath:
            current_file = store_file(filepath)
            status_label.config(text="FILE UPLOADED", fg="#00ffcc")
            update_logs()

    def verify():
        if not current_file:
            status_label.config(text="UPLOAD FILE FIRST", fg="orange")
            return

        result = verify_file(current_file)

        if result:
            status_label.config(text="🟢 SAFE", fg="#00ff00")
        else:
            status_label.config(text="🔴 TAMPERED", fg="red")

        update_logs()

    def update_logs():
        try:
            with open("storage/logs.txt", "r") as f:
                logs = f.read()
        except:
            logs = "No logs yet"

        log_box.delete(1.0, tk.END)
        log_box.insert(tk.END, logs)

    root = tk.Tk()
    root.title("Security Dashboard")
    root.geometry("800x500")
    root.configure(bg="#121212")

    # ---------- SIDEBAR ----------
    sidebar = tk.Frame(root, bg="#1f1f1f", width=200)
    sidebar.pack(side="left", fill="y")

    tk.Label(sidebar, text="Dashboard", fg="white", bg="#1f1f1f", font=("Arial", 14)).pack(pady=20)

    tk.Button(sidebar, text="Upload File", command=upload_file, bg="#00adb5", fg="white", width=15).pack(pady=10)
    tk.Button(sidebar, text="Verify File", command=verify, bg="#393e46", fg="white", width=15).pack(pady=10)

    # ---------- MAIN AREA ----------
    main_area = tk.Frame(root, bg="#121212")
    main_area.pack(side="right", fill="both", expand=True)

    # STATUS CARD
    status_frame = tk.Frame(main_area, bg="#1e1e1e", padx=20, pady=20)
    status_frame.pack(pady=20)

    tk.Label(status_frame, text="System Status", fg="white", bg="#1e1e1e", font=("Arial", 14)).pack()

    status_label = tk.Label(status_frame, text="Waiting...", fg="white", bg="#1e1e1e", font=("Arial", 16))
    status_label.pack(pady=10)

    # LOGS PANEL
    tk.Label(main_area, text="Activity Logs", fg="white", bg="#121212", font=("Arial", 12)).pack()

    log_box = tk.Text(main_area, height=15, width=70, bg="#1e1e1e", fg="#00ffcc")
    log_box.pack(pady=10)

    update_logs()

    root.mainloop()

# START
show_login()