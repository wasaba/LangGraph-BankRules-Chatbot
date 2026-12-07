from RAG_LLM_chain import rag_chain

# GUI libraries components
import tkinter as tk
from tkinter import scrolledtext, ttk


class ChatbotUI:

  def __init__(self, root):
    self.root = root
    self.root.title("Assistant")
    self.root.geometry("450x600")
    self.root.minsize(450, 600)

    self.style = ttk.Style()
    self.style.theme_use("clam")

    self.chat_display = scrolledtext.ScrolledText(
        root, wrap=tk.WORD, state="normal", font=("Calibri", 11), bg="#FFFFFF"
    )
    self.chat_display.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
    self.chat_display.config(state="disabled")
 
    input_frame = tk.Frame(self.root, bg="#FFFFFF")
    input_frame.pack(padx=10, pady=10, fill=tk.X)

    self.message_entry = ttk.Entry(input_frame, font=("Calibri", 12))
    self.message_entry.pack(side=tk.LEFT, fill=tk.X, padx=5, expand=True)
    self.message_entry.bind("<Return>", self.send_message)

    send_button = tk.Button(input_frame, text="Envoyer", command=self.send_message, bg="#4791FF", fg="white", font=("Calibri", 11),  bd = 0)
    send_button.pack(side=tk.LEFT, padx=5, pady=5)

    self.display_message("Assistant", "Bonjour ! Avez-vous une question sur votre livret ?")

  def display_message(self, sender, message):
    self.chat_display.config(state="normal")

    bg_color = anchor_side = text_align = None

    if sender.lower() == "utilisateur":
      bg_color = "#D1E7DD"
      anchor_side = "w"
      text_align = "left"
    else:
      bg_color = "#CFE2FF" 
      anchor_side = "e"
      text_align = "right"

    msg_label = tk.Label(
        self.chat_display,
        text=f"{message}",
        bg=bg_color,
        fg="#212529",
        font=("Calibri", 11),
        padx=10,
        pady=6,
        wraplength=280,
        justify=text_align,
    )
    msg_label.pack(anchor=anchor_side, padx=5, pady=4)
    #self.chat_display.window_create(tk.END, window=frame)
    self.chat_display.insert(tk.END, "\n")

    self.chat_display.config(state="disabled")
    self.chat_display.see(tk.END)

  def send_message(self, event=None):
    user_message = self.message_entry.get().strip()
    if user_message:
      self.display_message("Utilisateur", user_message)
      self.message_entry.delete(0, tk.END)
      response = rag_chain.invoke(user_message)
      self.display_message("Assistant", response)


if __name__ == "__main__":
  root = tk.Tk()
  chatbot_ui = ChatbotUI(root)
  root.mainloop()