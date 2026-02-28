from parkmate_2 import entry, note_exit, ensure_csv_exists_1, ensure_csv_exists_2
import customtkinter as ctk
from data_parkmate_2 import load_data

# ---------------- CSV checks ----------------
ensure_csv_exists_1()
ensure_csv_exists_2()

# ---------------- Appearance ----------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
ctk.set_widget_scaling(1.75) 
# ---------------- Main window ----------------
app = ctk.CTk()
app.title("Parkmate Parking Management System")
app.geometry("1200x700")


# ---------------- Main Heading ----------------
main_heading = ctk.CTkLabel(
    app,
    text="Parkmate Parking Management System",
    font=("Segoe UI", 28, "bold")
)
main_heading.pack(pady=20)

# ---------------- Frames ----------------
side_menu = ctk.CTkFrame(app, width=200, corner_radius=15)
side_menu.pack(side="left", fill="y", padx=10, pady=10)

main_content = ctk.CTkFrame(app, corner_radius=15, fg_color="#1f1f1f")
main_content.pack(side="right", fill="both", expand=True, padx=10, pady=10)

# ---------------- Clear Content ----------------
def clear_main_content():
    for widget in main_content.winfo_children():
        widget.destroy()

# ---------------- View Switch Functions ----------------
def show_entry_view():
    clear_main_content()
    build_entry_view()

def show_exit_view():
    clear_main_content()
    build_exit_view()

def show_stats_view():
    clear_main_content()
    build_stats_view()

# ---------------- Side Menu Buttons ----------------
ctk.CTkButton(side_menu, text="Vehicle Entry", font=("Segoe UI", 16, "normal"),
              command=show_entry_view).pack(pady=20)
ctk.CTkButton(side_menu, text="Vehicle Exit", font=("Segoe UI", 16, "normal"),
              command=show_exit_view).pack(pady=20)
ctk.CTkButton(side_menu, text="Stats", font=("Segoe UI", 16, "normal"),
              command=show_stats_view).pack(pady=20)

# ---------------- ENTRY VIEW ----------------
def build_entry_view():
    ctk.CTkLabel(main_content, text="Vehicle Entry", font=("Segoe UI", 24, "bold")).pack(pady=20)
    
    ctk.CTkLabel(main_content, text="Choose Entry Type:", font=("Segoe UI", 16, "normal")).pack()
    entry_choice = ctk.CTkOptionMenu(main_content, values=["Staff", "Customer", "Guest"])
    entry_choice.pack(pady=5)
    entry_choice.set("Customer")

    ctk.CTkLabel(main_content, text="Number Plate:", font=("Segoe UI", 16, "normal")).pack()
    entry_plate = ctk.CTkEntry(main_content, width=250, placeholder_text="KA 19 XXXX")
    entry_plate.pack(pady=5)

    ctk.CTkLabel(main_content, text="Name:", font=("Segoe UI", 16, "normal")).pack()
    entry_name = ctk.CTkEntry(main_content, width=250, placeholder_text="Name")
    entry_name.pack(pady=5)

    status_label = ctk.CTkLabel(main_content, text="", font=("Segoe UI", 14, "normal"))
    status_label.pack(pady=10)

    def submit_entry():
        choice = entry_choice.get()
        plate = entry_plate.get()
        name = entry_name.get()
        _, msg = entry(choice, plate, name)
        status_label.configure(text=msg)
        # Auto-clear after 1.5 seconds
        status_label.after(1500, lambda: status_label.configure(text=""))
        entry_plate.delete(0, ctk.END)
        entry_name.delete(0, ctk.END)
        entry_choice.set("Staff")

    ctk.CTkButton(main_content, text="Submit", font=("Segoe UI", 16, "normal"),
                  command=submit_entry).pack(pady=10)

# ---------------- EXIT VIEW ----------------
def build_exit_view():
    ctk.CTkLabel(main_content, text="Vehicle Exit", font=("Segoe UI", 24, "bold")).pack(pady=20)
    
    ctk.CTkLabel(main_content, text="Number Plate:", font=("Segoe UI", 16, "normal")).pack()
    exit_plate = ctk.CTkEntry(main_content, width=250, placeholder_text="KA 19 XXXX")
    exit_plate.pack(pady=5)

    status_label = ctk.CTkLabel(main_content, text="", font=("Segoe UI", 14, "normal"))
    status_label.pack(pady=10)

    def submit_exit():
        msg = note_exit(exit_plate.get())
        status_label.configure(text=msg)
        # Auto-clear after 1.5 seconds
        status_label.after(1500, lambda: status_label.configure(text=""))
        exit_plate.delete(0, ctk.END)

    ctk.CTkButton(main_content, text="Submit", font=("Segoe UI", 16, "normal"),
                  command=submit_exit).pack(pady=10)

# ---------------- STATS VIEW ----------------
def build_stats_view():
    stats = load_data()
    ctk.CTkLabel(main_content, text="Parking Stats", font=("Segoe UI", 24, "bold")).pack(pady=20)

    for key in ["Total", "Daily", "Weekly", "Monthly"]:
        ctk.CTkLabel(main_content, text=f"{key}: {stats[key]}", font=("Segoe UI", 16, "normal")).pack(pady=5)

    ctk.CTkLabel(main_content, text="---- Count by Type (All Time) ----", font=("Segoe UI", 16, "normal")).pack(pady=10)
    for t, c in stats["Count by Type"].items():
        ctk.CTkLabel(main_content, text=f"{t}: {c}", font=("Segoe UI", 14, "normal")).pack()

    ctk.CTkLabel(main_content, text="---- Count by Type (Today) ----", font=("Segoe UI", 16, "normal")).pack(pady=10)
    for t, c in stats["Count by Type Today"].items():
        ctk.CTkLabel(main_content, text=f"{t}: {c}", font=("Segoe UI", 14, "normal")).pack()

# ---------------- Default view ----------------
show_entry_view()
app.mainloop()
