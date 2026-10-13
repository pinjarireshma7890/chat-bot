
import datetime
import random
import tkinter as tk
from tkinter import scrolledtext


def chatbot_response(message):
    message = message.lower().strip()

    if message in ["hi", "hello", "hey"]:
        return random.choice([
            "Hi! How can I help you?",
            "Hello! Nice to meet you!",
            "Hey! What would you like to know?"
        ])

    elif "your name" in message or "who are you" in message:
        return "I am AI Chatbot, built using Python!"

    elif "how are you" in message:
        return "I am doing well! How are you?"

    elif "time" in message:
        return datetime.datetime.now().strftime(
            "Current time: %I:%M %p"
        )

    elif "date" in message or "today" in message:
        return datetime.datetime.now().strftime(
            "Today's date: %d-%m-%Y"
        )

    elif "python" in message:
        return "Python is a beginner-friendly programming language."

    elif "help" in message:
        return (
            "You can ask me about my name, time, date, "
            "Python, or say hello!"
        )

    elif "thank" in message:
        return "You're welcome! Happy to help."

    elif message in ["bye", "exit", "quit"]:
        return "Goodbye! Thanks for chatting!"

    else:
        return (
            "Sorry, I don't know the answer yet. "
            "Try asking about Python, time, or date."
        )


def send_message(event=None):
    message = entry.get().strip()

    if not message:
        return

    chat_area.config(state=tk.NORMAL)
    chat_area.insert(tk.END, "You: " + message + "\n")

    response = chatbot_response(message)
    chat_area.insert(tk.END, "AI: " + response + "\n\n")

    chat_area.config(state=tk.DISABLED)
    chat_area.see(tk.END)
    entry.delete(0, tk.END)

    if message.lower() in ["bye", "exit", "quit"]:
        root.after(1200, root.destroy)


root = tk.Tk()
root.title("AI Chatbot")
root.geometry("500x600")
root.configure(bg="#172033")

title = tk.Label(
    root,
    text="AI CHATBOT",
    font=("Arial", 20, "bold"),
    bg="#172033",
    fg="#64d8ff",
    pady=15
)
title.pack()

chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Arial", 12),
    bg="#f4f7fb",
    fg="#172033",
    padx=10,
    pady=10
)
chat_area.pack(
    padx=15, pady=10, fill=tk.BOTH, expand=True
)

chat_area.insert(
    tk.END,
    "AI: Hello! Welcome to AI Chatbot.\n"
    "AI: Type 'help' to get started.\n\n"
)
chat_area.config(state=tk.DISABLED)

bottom = tk.Frame(root, bg="#172033")
bottom.pack(fill=tk.X, padx=15, pady=15)

entry = tk.Entry(bottom, font=("Arial", 12))
entry.pack(
    side=tk.LEFT, fill=tk.X, expand=True,
    ipady=9, padx=(0, 8)
)
entry.bind("<Return>", send_message)

send_button = tk.Button(
    bottom,
    text="SEND",
    font=("Arial", 11, "bold"),
    bg="#64d8ff",
    fg="#172033",
    command=send_message,
    padx=15,
    pady=8
)
send_button.pack(side=tk.RIGHT)

entry.focus()
root.mainloop()
