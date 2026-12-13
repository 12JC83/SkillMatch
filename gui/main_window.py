import tkinter as tk


def create_window():
    # Main window
    window = tk.Tk()
    window.title("SkillMatch")
    window.geometry("1200x750")
    window.minsize(900, 600)
    window.resizable(True, True)
    window.configure(bg="#0D1117")

    create_header(window)
    create_skills_panel(window)

    return window


def create_header(parent):
    # Header container
    header_frame = tk.Frame(parent, bg="#0D1117")
    header_frame.pack(fill="x")

    # Application title
    title_label = tk.Label(
        header_frame,
        text="SkillMatch",
        font=("Segoe UI", 28, "bold"),
        fg="#58A6FF",
        bg="#0D1117",
    )
    title_label.pack(pady=(20, 5))

    # Application subtitle
    subtitle_label = tk.Label(
        header_frame,
        text="Find opportunities that match your skills",
        font=("Segoe UI", 14),
        fg="#8B949E",
        bg="#0D1117",
    )
    subtitle_label.pack()


def create_checkboxes(parent, skills):
    skill_vars = {}

    for skill in skills:
        skill_var = tk.BooleanVar(master=parent, value=False)
        skill_vars[skill] = skill_var

        skill_checkbox = tk.Checkbutton(
            parent,
            text=skill,
            font=("Segoe UI", 12),
            fg="#F0F6FC",
            bg="#161B22",
            activebackground="#161B22",
            activeforeground="#58A6FF",
            selectcolor="#0D1117",
            variable=skill_var,
            relief="flat",
        )
        skill_checkbox.pack(side="left", padx=(0, 20))

    return skill_vars


def get_selected_skills(skill_vars):
    selected_skills = set()

    for skill, skill_var in skill_vars.items():
        if skill_var.get():
            selected_skills.add(skill)

    return selected_skills


def create_skills_panel(parent):
    # Skills panel
    skills_frame = tk.Frame(
        parent,
        bg="#161B22",
        padx=20,
        pady=20,
    )
    skills_frame.pack(padx=40, pady=25, fill="x")

    # Skills title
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

    # Available skills
    skills = [
        "Python",
        "C#",
        "SQL",
        "Git",
        "Docker",
        "Linux",
        "Django",
    ]

    skill_vars = create_checkboxes(checkbox_frame, skills)

    # Search button handler
    def on_search_click():
        selected_skills = get_selected_skills(skill_vars)

        if not selected_skills:
            status_label.configure(
                text="Please select at least one skill.",
                fg="#F85149",
            )
        else:
            result = ", ".join(sorted(selected_skills))

            status_label.configure(
                text=f"Searching jobs for: {result}",
                fg="#3FB950",
            )

    # Search button
    search_button = tk.Button(
        skills_frame,
        text="Search Jobs",
        font=("Segoe UI", 12, "bold"),
        fg="#FFFFFF",
        bg="#238636",
        activebackground="#2EA043",
        activeforeground="#FFFFFF",
        cursor="hand2",
        relief="flat",
        padx=20,
        pady=8,
        command=on_search_click,
    )
    search_button.pack(anchor="w", pady=(20, 0))

    # Search status
    status_label = tk.Label(
        skills_frame,
        text="",
        font=("Segoe UI", 11),
        bg="#161B22",
    )
    status_label.pack(anchor="w", pady=(15, 0))
