import tkinter as tk


def create_window():
    # Main window
    window = tk.Tk()
    window.title("SkillMatch")
    window.geometry("1200x750")
    window.minsize(900, 600)
    window.resizable(True, True)
    window.configure(bg="#0D1117")

    # Header
    header_frame = tk.Frame(window, bg="#0D1117")
    header_frame.pack(fill="x")

    title_label = tk.Label(
        header_frame,
        text="SkillMatch",
        font=("Segoe UI", 28, "bold"),
        fg="#58A6FF",
        bg="#0D1117",
    )
    title_label.pack(pady=(20, 5))

    subtitle_label = tk.Label(
        header_frame,
        text="Find opportunities that match your skills",
        font=("Segoe UI", 14),
        fg="#8B949E",
        bg="#0D1117",
    )
    subtitle_label.pack()

    # Skills panel
    skills_frame = tk.Frame(
        window,
        bg="#161B22",
        padx=20,
        pady=20,
    )
    skills_frame.pack(padx=40, pady=25, fill="x")

    skills_label = tk.Label(
        skills_frame,
        text="Select your skills",
        font=("Segoe UI", 18, "bold"),
        fg="#F0F6FC",
        bg="#161B22",
    )
    skills_label.pack(anchor="w")

    # Skills container
    checkbox_frame = tk.Frame(
        skills_frame,
        bg="#161B22",
    )
    checkbox_frame.pack(pady=(15, 0), fill="x")

    # Skill variables
    python_var = tk.BooleanVar(master=window, value=False)
    csharp_var = tk.BooleanVar(master=window, value=False)
    sql_var = tk.BooleanVar(master=window, value=False)

    # Event handlers
    def on_skill_toggle():
        selected_skills = set()
        if python_var.get():
            selected_skills.add("Python")
        if csharp_var.get():
            selected_skills.add("C#")
        if sql_var.get():
            selected_skills.add("SQL")
        print(selected_skills)

    # Python checkbox
    python_checkbox = tk.Checkbutton(
        checkbox_frame,
        text="Python",
        variable=python_var,
        font=("Segoe UI", 12),
        fg="#F0F6FC",
        bg="#161B22",
        activebackground="#161B22",
        activeforeground="#58A6FF",
        selectcolor="#0D1117",
        command=on_skill_toggle,
    )
    python_checkbox.pack(side="left", padx=(0, 20))

    # C# checkbox
    csharp_checkbox = tk.Checkbutton(
        checkbox_frame,
        text="C#",
        variable=csharp_var,
        font=("Segoe UI", 12),
        fg="#F0F6FC",
        bg="#161B22",
        activebackground="#161B22",
        activeforeground="#58A6FF",
        selectcolor="#0D1117",
        command=on_skill_toggle,
    )
    csharp_checkbox.pack(side="left", padx=(0, 20))

    # SQL checkbox
    sql_checkbox = tk.Checkbutton(
        checkbox_frame,
        text="SQL",
        variable=sql_var,
        font=("Segoe UI", 12),
        fg="#F0F6FC",
        bg="#161B22",
        activebackground="#161B22",
        activeforeground="#58A6FF",
        selectcolor="#0D1117",
        command=on_skill_toggle,
    )
    sql_checkbox.pack(side="left")

    return window
