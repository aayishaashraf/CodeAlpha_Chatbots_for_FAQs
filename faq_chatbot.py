import tkinter as tk
from tkinter import scrolledtext
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --- 1. Expanded Knowledge Base ---
faq_data = {
    "hello": "Hello! I am the CodeAlpha Support Bot. How can I help you today?",
    "hi": "Hi there! How can I assist you with our services?",
    "how are you": "I'm functioning perfectly and ready to help you with your queries!",
    "what is your name": "I am the CodeAlpha AI Assistant.",
    "how to reset password": "Click 'Forgot Password' on the login screen to receive a reset link via email.",
    "is my data secure": "Yes, we use AES-256 encryption and multi-factor authentication to protect your data.",
    "contact support": "You can reach our team at support@codealpha.com or call our 24/7 hotline.",
    "what is cybersecurity": "Cybersecurity is the practice of protecting systems, networks, and programs from digital attacks."
}

questions = list(faq_data.keys())

class ChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("CodeAlpha AI FAQ Bot")
        self.root.geometry("500x600")
        
        # Chat Window
        self.chat_display = scrolledtext.ScrolledText(root, state='disabled', wrap=tk.WORD, font=("Arial", 11))
        self.chat_display.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Input Field
        self.user_input = tk.Entry(root, font=("Arial", 12))
        self.user_input.pack(padx=10, pady=5, fill=tk.X)
        self.user_input.bind("<Return>", self.process_chat) # Press Enter to send
        
        # Send Button
        self.send_btn = tk.Button(root, text="Send Message", command=self.process_chat, bg="#0078D4", fg="white", font=("Arial", 10, "bold"))
        self.send_btn.pack(pady=10)
        
        self.display_message("Bot: Hello! Ask me anything about our services or security.")

    def display_message(self, message):
        self.chat_display.config(state='normal')
        self.chat_display.insert(tk.END, message + "\n\n")
        self.chat_display.config(state='disabled')
        self.chat_display.yview(tk.END)

    def process_chat(self, event=None):
        query = self.user_input.get().strip().lower()
        if not query:
            return
        
        self.display_message(f"You: {query}")
        self.user_input.delete(0, tk.END)
        
        # --- NLP Logic ---
        temp_list = questions + [query]
        vectorizer = TfidfVectorizer().fit_transform(temp_list)
        vectors = vectorizer.toarray()
        
        # Compare user vector with FAQ vectors
        cosine_sim = cosine_similarity([vectors[-1]], vectors[:-1])
        idx = cosine_sim.argsort()[0][-1]
        score = cosine_sim[0][idx]
        
        # Respond based on confidence
        if score > 0.2: # Lowered threshold slightly for better matching
            response = faq_data[questions[idx]]
        else:
            response = "I'm not quite sure about that. Try asking about security, passwords, or support."
            
        self.display_message(f"Bot: {response}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatbotGUI(root)
    root.mainloop()