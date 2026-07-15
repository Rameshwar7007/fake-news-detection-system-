from PIL import Image, ImageTk
from datetime import datetime
import tkinter as tk
from tkinter import messagebox
from fake_news_detection import predict_news

def check_news():
    news = text.get("1.0", tk.END).strip()

    if news == "":
        messagebox.showwarning("Warning", "Please enter news!")
        return

    result, confidence = predict_news(news)

    # Show result
    if result == "TRUE":
        output.config(
    text=f"✅ TRUE NEWS\nConfidence: {confidence}%",
    fg="green",
    font=("Segoe UI", 20, "bold")
)
    else:
       output.config(
    text=f"❌ FAKE NEWS\nConfidence: {confidence}%",
    fg="red",
    font=("Segoe UI", 20, "bold")
)

    # Add to history list
    history_box.insert(
        0,
        f"{result} | {confidence}% | {datetime.now().strftime('%H:%M:%S')}"
    )

    # Save history to file
    with open("history.txt", "a", encoding="utf-8") as f:
        f.write(
            f"{datetime.now().strftime('%d-%m-%Y %H:%M:%S')} | {result} | {confidence}%\n"
        )

def clear():
    text.delete("1.0", tk.END)
    output.config(text="")
    history_box.delete(0, tk.END)
    text.insert("1.0", "Paste News Here...")



def update_time():
    current = datetime.now().strftime("%d-%m-%Y  %H:%M:%S")
    time_label.config(text="🕒 " + current)
    root.after(1000, update_time)

root = tk.Tk()
root.title("Fake News Detection System")
width = 900
height = 650

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

x = (screen_width // 2) - (width // 2)
y = (screen_height // 2) - (height // 2)

root.geometry(f"{width}x{height}+{x}+{y}")

root.configure(bg="#F4F6F8")
# Logo
img = Image.open("logo.png")
img = img.resize((200,120))
logo = ImageTk.PhotoImage(img)
root.iconphoto(False, logo)

logo_label = tk.Label(root, image=logo)
logo_label.pack(pady=5)



title = tk.Label(
    root,
    text="FAKE NEWS DETECTION SYSTEM",
    font=("Segoe UI", 24, "bold"),
    fg="#003366",
    bg="#F4F6F8"
)
title.pack(pady=10)

text = tk.Text(
    root,
    height=12,
    width=85,
    font=("Segoe UI", 12),
    relief="solid",
    bd=2
)
text.pack(pady=10)
text.insert("1.0", "Paste News Here...")
def clear_placeholder(event):
    if text.get("1.0", tk.END).strip() == "Paste News Here...":
        text.delete("1.0", tk.END)

text.bind("<FocusIn>", clear_placeholder)


button_frame = tk.Frame(root, bg="#F4F6F8")
button_frame.pack(pady=10)

btn = tk.Button(
    button_frame,
    text="🔍 Check News",
    command=check_news,
    bg="#0078D7",
    fg="white",
    font=("Segoe UI", 12, "bold"),
    width=15
)
btn.grid(row=0, column=0, padx=10)

clear_btn = tk.Button(
    button_frame,
    text="🗑 Clear",
    command=clear,
    bg="orange",
    font=("Segoe UI", 12),
    width=10
)
clear_btn.grid(row=0, column=1, padx=10)

exit_btn = tk.Button(
    button_frame,
    text="❌ Exit",
    command=root.destroy,
    bg="red",
    fg="white",
    font=("Segoe UI", 12),
    width=10
)
exit_btn.grid(row=0, column=2, padx=10)
output = tk.Label(
    root,
    text="",
    font=("Segoe UI", 18, "bold"),
    bg="#F4F6F8"
)
output.pack(pady=10)

history_label = tk.Label(
    root,
    text="Recent Predictions",
    font=("Segoe UI", 12, "bold"),
    bg="#F4F6F8"
)
history_label.pack()

history_box = tk.Listbox(
    root,
    width=90,
    height=5,
    font=("Segoe UI",10)
)
history_box.pack(pady=5)

time_label = tk.Label(
    root,
    font=("Segoe UI", 11),
    bg="#F4F6F8",
    fg="blue"
)
time_label.pack(pady=5)

update_time()

root.mainloop()