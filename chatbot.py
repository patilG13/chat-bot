import tkinter as tk
from tkinter import scrolledtext, ttk
import datetime
import random

class ProfessionalChatbot:
    def __init__(self, root):
        self.root = root
        self.root.title("🤖 Advanced Chatbot")
        self.root.geometry("600x700")
        self.responses = {
            "hello": ["Hi! 👋", "Hello there!", "Hey! How can I help?", "Greetings!"],
            "hi": ["Hello! 😊", "Hi there!", "Hey!", "Hi! Nice to see you!"],
            "how are you": ["I'm great, thanks! 😊", "Doing well!", "All systems operational!", "Fantastic!"],
            "how are you?": ["I'm great, thanks! 😊", "Doing well!", "All good!", "Excellent!"],
            "what is your name": ["I'm ChatBot Pro!", "Call me ChatBot!", "I'm your AI assistant!", "I'm BotX!"],
            "what's your name": ["I'm ChatBot Pro!", "Call me ChatBot!", "I'm your AI assistant!", "I'm BotX!"],
            "bye": ["Goodbye! 👋", "See you later!", "Bye! Have a nice day!", "Take care!"],
            "goodbye": ["Goodbye! 👋", "Farewell!", "See you soon!", "Until next time!"],
            "thank you": ["You're welcome! 😊", "My pleasure!", "Happy to help!", "Anytime!"],
            "thanks": ["You're welcome! 😊", "No problem!", "Glad to help!", "Sure thing!"],
            "help": ["I can: say hello, respond to greetings, tell jokes, show time/date, and chat!"],
            "joke": [
                "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
                "What do you call a bear with no teeth? A gummy bear! 🐻",
                "Why was the computer cold? It left its Windows open! ❄️"
            ],
            "time": lambda: f"⏰ It's {datetime.datetime.now().strftime('%I:%M %p')}",
            "date": lambda: f"📅 Today is {datetime.datetime.now().strftime('%A, %B %d, %Y')}",
            "default": [
                "Interesting! Tell me more.",
                "I see. What else?",
                "Could you rephrase that?",
                "Let's talk about something else!"
            ]
        }
        
        self.setup_ui()
        self.add_message("bot", "Hello! I'm your professional chatbot. Type 'help' to see what I can do!")
    
    def setup_ui(self):
        style = ttk.Style()
        style.theme_use('clam')
       
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        header_frame = ttk.Frame(main_frame)
        header_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(header_frame, text="🤖 Professional Chatbot", 
                 font=('Arial', 16, 'bold')).pack(side=tk.LEFT)
        
        self.status_label = ttk.Label(header_frame, text="● Online", foreground="green")
        self.status_label.pack(side=tk.RIGHT, padx=10)
        self.chat_display = scrolledtext.ScrolledText(
            main_frame,
            wrap=tk.WORD,
            width=60,
            height=25,
            font=('Segoe UI', 11),
            bg='#f8f9fa',
            relief='flat',
            spacing1=5,
            spacing3=5
        )
        self.chat_display.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        self.chat_display.config(state='disabled')

        input_frame = ttk.Frame(main_frame)
        input_frame.grid(row=2, column=0, sticky=(tk.W, tk.E))

        self.input_var = tk.StringVar()
        self.input_entry = ttk.Entry(
            input_frame,
            textvariable=self.input_var,
            font=('Segoe UI', 12)
        )
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.input_entry.bind('<Return>', lambda e: self.send_message())

        send_btn = ttk.Button(
            input_frame,
            text="Send",
            command=self.send_message,
            width=10
        )
        send_btn.pack(side=tk.RIGHT)
        quick_frame = ttk.Frame(main_frame)
        quick_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=10)

        quick_actions = [
            ("👋 Hello", "hello"),
            ("😊 How are you?", "how are you"),
            ("🕒 Time", "time"),
            ("📅 Date", "date"),
            ("😂 Joke", "joke"),
            ("❓ Help", "help"),
            ("👋 Bye", "bye")
        ]
        
        for i, (text, cmd) in enumerate(quick_actions):
            btn = ttk.Button(
                quick_frame,
                text=text,
                command=lambda c=cmd: self.quick_action(c),
                width=12
            )
            btn.grid(row=0, column=i, padx=2)
    
    def get_response(self, user_input):
        """Get chatbot response"""
        user_input = user_input.lower().strip()
        for key in self.responses:
            if key in user_input and key != "default":
                if callable(self.responses[key]):
                    return self.responses[key]()
                return random.choice(self.responses[key])
        for key, responses in self.responses.items():
            if key != "default" and key in user_input:
                if callable(responses):
                    return responses()
                return random.choice(responses)

        return random.choice(self.responses["default"])
    
    def add_message(self, sender, message):
        """Add message to chat display"""
        self.chat_display.config(state='normal')

        timestamp = datetime.datetime.now().strftime("%H:%M")

        if sender == "user":
            prefix = "You"
            color = "#2c3e50"
            alignment = "right"
            bg_color = "#e3f2fd"
        else:
            prefix = "Bot"
            color = "#1565c0"
            alignment = "left"
            bg_color = "#f5f5f5"
        
        self.chat_display.insert(tk.END, f"\n[{timestamp}] {prefix}: {message}\n")

        start_index = self.chat_display.index(tk.END + "-2l")
        end_index = self.chat_display.index(tk.END)

        tag_name = f"msg_{len(self.chat_display.tag_names())}"
        self.chat_display.tag_add(tag_name, start_index, end_index)
        self.chat_display.tag_config(tag_name, 
                                   foreground=color,
                                   spacing1=5,
                                   spacing3=5)

        self.chat_display.see(tk.END)
        self.chat_display.config(state='disabled')
    
    def send_message(self):
        """Send user message and get response"""
        user_input = self.input_var.get().strip()
        
        if not user_input:
            return

        self.add_message("user", user_input)
        self.input_var.set("")
        response = self.get_response(user_input)
        self.add_message("bot", response)
        self.update_status()
    
    def quick_action(self, action):
        """Handle quick action button"""
        self.input_var.set(action)
        self.send_message()
    
    def update_status(self):
        """Update status indicator"""
        current_time = datetime.datetime.now().strftime("%H:%M")
        self.status_label.config(text=f"● Online {current_time}")

def main():
    root = tk.Tk()
    app = ProfessionalChatbot(root)
    root.mainloop()

if __name__ == "__main__":
    main()