import tkinter as tk
from datetime import datetime

# Save history
def save_data(news, result):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    file = open("history.txt", "a", encoding="utf-8")
    file.write(f"Time: {now}\n")
    file.write(f"News: {news}\n")
    file.write(f"Result: {result}\n")
    file.write("-------------------------\n")
    file.close()


# Check news
def check_news():
    news = entry.get().lower()

    strong_words = ["click here", "100% free", "earn money fast", "guaranteed"]
    medium_words = ["shocking", "miracle", "urgent", "breaking"]

    score = 0

    for word in strong_words:
        if word in news:
            score += 2

    for word in medium_words:
        if word in news:
            score += 1

    if score == 0:
        result = "REAL NEWS"
        color = "green"

    elif score <= 2:
        result = "LOW FAKE RISK"
        color = "orange"

    elif score <= 4:
        result = "MEDIUM FAKE RISK"
        color = "orange"

    else:
        result = "HIGH FAKE NEWS"
        color = "red"

    result_label.config(text=result, fg=color)
    save_data(news, result)


# Reset
def reset():
    entry.delete(0, tk.END)
    result_label.config(text="")


# View history
def view_history():
    try:
        file = open("history.txt", "r", encoding="utf-8")
        data = file.read()
        file.close()

        history_window = tk.Toplevel(window)
        history_window.title("History")
        history_window.geometry("420x320")

        text_box = tk.Text(history_window, wrap="word")
        text_box.insert(tk.END, data)
        text_box.pack(expand=True, fill="both")

    except:
        result_label.config(text="No History Found", fg="red")


# Clear history
def clear_history():
    file = open("history.txt", "w", encoding="utf-8")
    file.write("")
    file.close()
    result_label.config(text="History Cleared", fg="blue")


# About section
def about():
    about_window = tk.Toplevel(window)
    about_window.title("About")
    about_window.geometry("350x250")

    text = """
📰 Fake News Detector App

✔ Detects fake news using keywords
✔ Smart scoring system
✔ Saves history with time
✔ Built using Python Tkinter

👨‍💻 Project Type:
Mini Software Project

⚙ Future Upgrade:
Can be improved using Machine Learning
"""

    label = tk.Label(about_window, text=text, justify="left")
    label.pack(padx=10, pady=10)


# GUI Window
window = tk.Tk()
window.title("Fake News Detector")
window.geometry("420x460")

title = tk.Label(window, text="📰 Fake News Detector", font=("Arial", 18, "bold"))
title.pack(pady=10)

entry = tk.Entry(window, width=45, font=("Arial", 12))
entry.pack(pady=10)

tk.Button(window, text="Check News", command=check_news, width=20).pack(pady=5)
tk.Button(window, text="Reset", command=reset, width=20).pack(pady=5)
tk.Button(window, text="View History", command=view_history, width=20).pack(pady=5)
tk.Button(window, text="Clear History", command=clear_history, width=20).pack(pady=5)
tk.Button(window, text="About", command=about, width=20).pack(pady=5)

result_label = tk.Label(window, text="", font=("Arial", 14))
result_label.pack(pady=20)

window.mainloop()
