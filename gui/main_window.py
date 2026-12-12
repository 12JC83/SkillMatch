import tkinter as tk

def create_window():
    window = tk.Tk()
    window.title("SkillMatch")
    window.geometry("1200x750")
    window.minsize(900, 600)
    window.resizable(True, True)
    window.configure(bg="#0D1117")

    title_label = tk.Label(window, text = "SkillMatch", 
                           font = ("Segoe UI", 28, "bold"), 
                           fg = "#58A6FF", bg = "#0D1117")
    
    subtitle_label = tk.Label(window, text = "Find opportunities that match your skills", 
                              font = ("Segoe UI", 14), 
                              fg = "#8B949E", bg = "#0D1117")
    title_label.pack(pady = (20, 5))
    subtitle_label.pack()
    return window