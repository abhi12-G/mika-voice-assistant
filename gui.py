import queue
import threading
import tkinter as tk

from assistant import Mika

events = queue.Queue()

def worker():
    try:
        mika = Mika()
        listen, speak = mika.listener.listen, mika.speaker.speak

        def gui_listen():
            events.put(("status", "सुन रही हूँ..." if mika.wake.awake else "😴 'Mika' बोलो"))
            text = listen()
            if text:
                events.put(("log", "You: " + text))
            return text

        def gui_speak(text):
            events.put(("status", "बोल रही हूँ..."))
            events.put(("log", "Mika: " + text))
            speak(text)

        mika.listener.listen, mika.speaker.speak = gui_listen, gui_speak
        mika.run()
        events.put(("quit", ""))
    except Exception as e:
        events.put(("log", f"Error: {e}"))

def update():
    while not events.empty():
        kind, text = events.get()
        if kind == "quit":
            root.destroy()
            return
        if kind == "status":
            status.config(text=text)
        else:
            chat.insert(tk.END, text + "\n\n")
            chat.see(tk.END)
    root.after(100, update)

root = tk.Tk()
root.title("Mika")
root.geometry("420x520")
root.configure(bg="#111827")

status = tk.Label(root, text="Starting...", font=("Segoe UI", 16, "bold"),
                  bg="#111827", fg="#f472b6")
status.pack(pady=12)

chat = tk.Text(root, wrap="word", font=("Nirmala UI", 11),
               bg="#1f2937", fg="white", bd=0, padx=10, pady=10)
chat.pack(fill="both", expand=True, padx=12, pady=(0, 12))

threading.Thread(target=worker, daemon=True).start()
update()
root.mainloop()