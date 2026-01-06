import tkinter as tk
from chatbot import get_response

def send_message():
    user_input = entry.get()
    if user_input.strip() == "":
        return

    chat_area.insert(tk.END, "You: " + user_input + "\n")
    response = get_response(user_input)
    chat_area.insert(tk.END, "Bot: " + response + "\n\n")

    entry.delete(0, tk.END)

# Main Window
window = tk.Tk()
window.title("AI Chatbot with NLP")
window.geometry("500x600")

# Chat Display Area
chat_area = tk.Text(window, font=("Arial", 12))
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Input Field
entry = tk.Entry(window, font=("Arial", 14))
entry.pack(padx=10, pady=10, fill=tk.X)

# Send Button
send_btn = tk.Button(window, text="Send", font=("Arial", 12), command=send_message)
send_btn.pack(pady=5)

window.mainloop()
