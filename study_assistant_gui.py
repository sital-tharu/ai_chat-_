#!/usr/bin/env python3
"""
Study Assistant AI - GUI Version
A clean, working tkinter-based GUI for the Study Assistant AI application
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
import time
from study_assistant import StudyAssistant
import queue

class StudyAssistantGUI:
    """Clean GUI version of the Study Assistant AI."""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🎓 Study Assistant AI")
        self.root.geometry("1000x700")
        self.root.minsize(800, 600)
        self.root.configure(bg='#f0f2f5')
        
        # Initialize the study assistant
        try:
            self.assistant = StudyAssistant(gui_mode=True)
            self.setup_gui()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to initialize Study Assistant: {e}")
            self.root.destroy()
            return
        
        # Start the GUI
        self.root.mainloop()
    
    def setup_gui(self):
        """Setup the GUI components."""
        # Main container
        main_frame = tk.Frame(self.root, bg='white', relief='raised', bd=1)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Header
        self.create_header(main_frame)
        
        # Content area
        content_frame = tk.Frame(main_frame, bg='white')
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Chat area
        self.create_chat_area(content_frame)
        
        # Sidebar
        self.create_sidebar(content_frame)
        
        # Status bar
        self.create_status_bar()
        
        # Load initial data
        self.refresh_notes()
        
        # Welcome message
        self.add_to_chat("🤖 Study Assistant AI", "system")
        self.add_to_chat("Welcome! I'm your AI study companion. Ask me anything!", "assistant")
    
    def create_header(self, parent):
        """Create the header section."""
        header_frame = tk.Frame(parent, bg='#2c3e50', height=60)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        header_frame.pack_propagate(False)
        
        # Title
        title_label = tk.Label(header_frame, text="🎓 Study Assistant AI", 
                              font=('Arial', 16, 'bold'), 
                              fg='white', bg='#2c3e50')
        title_label.pack(side=tk.LEFT, padx=20, pady=15)
        
        # Right side controls
        right_frame = tk.Frame(header_frame, bg='#2c3e50')
        right_frame.pack(side=tk.RIGHT, padx=20, pady=10)
        
        # Model selection
        tk.Label(right_frame, text="Model:", font=('Arial', 10, 'bold'), 
                fg='white', bg='#2c3e50').pack(side=tk.LEFT, padx=(0, 5))
        
        self.model_var = tk.StringVar(value=self.assistant.model_name)
        self.model_combo = ttk.Combobox(right_frame, textvariable=self.model_var, 
                                       width=12, state="readonly", font=('Arial', 9))
        self.model_combo.pack(side=tk.LEFT, padx=(0, 15))
        self.load_available_models()
        
        # Action buttons
        tk.Button(right_frame, text="💾 Save", command=self.save_session, 
                 bg='#27ae60', fg='white', font=('Arial', 9, 'bold'),
                 relief='flat', padx=10).pack(side=tk.LEFT, padx=2)
        tk.Button(right_frame, text="📊 Stats", command=self.show_stats, 
                 bg='#3498db', fg='white', font=('Arial', 9, 'bold'),
                 relief='flat', padx=10).pack(side=tk.LEFT, padx=2)
        tk.Button(right_frame, text="❓ Help", command=self.show_help, 
                 bg='#95a5a6', fg='white', font=('Arial', 9, 'bold'),
                 relief='flat', padx=10).pack(side=tk.LEFT, padx=2)
    
    def create_chat_area(self, parent):
        """Create the chat area."""
        # Chat container
        chat_container = tk.Frame(parent, bg='white')
        chat_container.pack(fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Chat header
        chat_header = tk.Frame(chat_container, bg='#ecf0f1', height=35)
        chat_header.pack(fill=tk.X, pady=(0, 5))
        chat_header.pack_propagate(False)
        
        tk.Label(chat_header, text="💬 Conversation", font=('Arial', 11, 'bold'), 
                fg='#2c3e50', bg='#ecf0f1').pack(side=tk.LEFT, padx=10, pady=8)
        
        tk.Button(chat_header, text="🗑️ Clear", command=self.clear_chat, 
                 bg='#e74c3c', fg='white', font=('Arial', 9, 'bold'),
                 relief='flat', padx=8).pack(side=tk.RIGHT, padx=10, pady=5)
        
        # Chat display
        chat_frame = tk.Frame(chat_container, bg='white', relief='sunken', bd=1)
        chat_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 5))
        
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame, wrap=tk.WORD, height=15, width=60,
            font=('Arial', 10), bg='white',
            selectbackground='#3498db', selectforeground='white',
            insertbackground='#2c3e50', relief='flat', bd=0
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Configure text tags
        self.chat_display.tag_configure("user", foreground='#2c3e50', 
                                       font=('Arial', 10, 'bold'), background='#e3f2fd')
        self.chat_display.tag_configure("assistant", foreground='#2c3e50', 
                                       font=('Arial', 10), background='#f5f5f5')
        self.chat_display.tag_configure("system", foreground='#7f8c8d', 
                                       font=('Arial', 9, 'italic'))
        self.chat_display.tag_configure("typing", foreground='#3498db', 
                                       font=('Arial', 10, 'italic'))
        
        # Input area
        input_frame = tk.Frame(chat_container, bg='white')
        input_frame.pack(fill=tk.X, pady=(0, 5))
        
        # Input field
        self.input_entry = tk.Entry(input_frame, font=('Arial', 11), relief='solid', bd=1,
                                   bg='white', fg='#2c3e50')
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10), pady=5)
        self.input_entry.bind('<Return>', self.send_message)
        
        # Send button
        self.send_button = tk.Button(input_frame, text="🚀 Send", command=self.send_message,
                                    bg='#27ae60', fg='white', font=('Arial', 10, 'bold'),
                                    relief='flat', padx=15, pady=5)
        self.send_button.pack(side=tk.RIGHT)
        
        # Placeholder text
        self.placeholder_text = "Ask me anything about your studies... (Press Enter to send)"
        self.input_entry.insert(0, self.placeholder_text)
        self.input_entry.configure(fg='#95a5a6')
        self.input_entry.bind('<FocusIn>', self.on_focus_in)
        self.input_entry.bind('<FocusOut>', self.on_focus_out)
    
    def create_sidebar(self, parent):
        """Create the sidebar."""
        sidebar = tk.Frame(parent, bg='#ecf0f1', width=250, relief='raised', bd=1)
        sidebar.pack(side=tk.RIGHT, fill=tk.BOTH, expand=False, padx=(10, 0))
        sidebar.pack_propagate(False)
        
        # Notes section
        notes_frame = tk.LabelFrame(sidebar, text="📚 Study Notes", font=('Arial', 10, 'bold'),
                                   fg='#2c3e50', bg='#ecf0f1', relief='flat')
        notes_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Notes display
        self.notes_display = scrolledtext.ScrolledText(
            notes_frame, wrap=tk.WORD, height=10, width=22,
            font=('Arial', 9), bg='white',
            selectbackground='#3498db', selectforeground='white'
        )
        self.notes_display.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Add note section
        add_note_frame = tk.Frame(notes_frame, bg='#ecf0f1')
        add_note_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Topic selection
        topic_frame = tk.Frame(add_note_frame, bg='#ecf0f1')
        topic_frame.pack(fill=tk.X, pady=(0, 5))
        
        tk.Label(topic_frame, text="Topic:", font=('Arial', 9, 'bold'), 
                fg='#2c3e50', bg='#ecf0f1').pack(side=tk.LEFT)
        
        self.note_topic_var = tk.StringVar(value="General")
        self.note_topic_combo = ttk.Combobox(topic_frame, textvariable=self.note_topic_var, 
                                            width=8, font=('Arial', 9))
        self.note_topic_combo.pack(side=tk.LEFT, padx=(5, 0))
        
        # Note input
        self.note_entry = tk.Entry(add_note_frame, font=('Arial', 9), relief='solid', bd=1,
                                  bg='white', fg='#2c3e50')
        self.note_entry.pack(fill=tk.X, pady=(0, 5))
        self.note_entry.bind('<Return>', self.add_note)
        
        # Add note button
        tk.Button(add_note_frame, text="➕ Add Note", command=self.add_note,
                 bg='#3498db', fg='white', font=('Arial', 9, 'bold'),
                 relief='flat', padx=5).pack(fill=tk.X, pady=2)
        
        # Tools section
        tools_frame = tk.LabelFrame(sidebar, text="🛠️ Tools", font=('Arial', 10, 'bold'),
                                   fg='#2c3e50', bg='#ecf0f1', relief='flat')
        tools_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Tool buttons
        tk.Button(tools_frame, text="📄 Export Notes", command=self.export_notes,
                 bg='#95a5a6', fg='white', font=('Arial', 9, 'bold'),
                 relief='flat', padx=5).pack(fill=tk.X, pady=2)
        tk.Button(tools_frame, text="🎯 Quick Questions", command=self.show_quick_questions,
                 bg='#95a5a6', fg='white', font=('Arial', 9, 'bold'),
                 relief='flat', padx=5).pack(fill=tk.X, pady=2)
    
    def create_status_bar(self):
        """Create the status bar."""
        self.status_frame = tk.Frame(self.root, bg='#2c3e50', height=25)
        self.status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        self.status_frame.pack_propagate(False)
        
        self.status_var = tk.StringVar(value="Ready")
        self.status_label = tk.Label(self.status_frame, textvariable=self.status_var,
                                    font=('Arial', 9), fg='white', bg='#2c3e50')
        self.status_label.pack(side=tk.LEFT, padx=10, pady=3)
        
        # Typing indicator
        self.typing_var = tk.StringVar(value="")
        self.typing_label = tk.Label(self.status_frame, textvariable=self.typing_var,
                                    font=('Arial', 9), fg='#27ae60', bg='#2c3e50')
        self.typing_label.pack(side=tk.RIGHT, padx=10, pady=3)
    
    def load_available_models(self):
        """Load available Ollama models."""
        try:
            import ollama
            models = ollama.list()
            available_models = [model['model'] for model in models['models']]
            self.model_combo['values'] = available_models
            if available_models and self.assistant.model_name not in available_models:
                self.assistant.model_name = available_models[0]
                self.model_var.set(self.assistant.model_name)
        except Exception as e:
            messagebox.showerror("Error", f"Could not load models: {e}")
    
    def on_focus_in(self, event):
        """Handle focus in on input field."""
        if self.input_entry.get() == self.placeholder_text:
            self.input_entry.delete(0, tk.END)
            self.input_entry.configure(fg='#2c3e50')
    
    def on_focus_out(self, event):
        """Handle focus out on input field."""
        if not self.input_entry.get():
            self.input_entry.insert(0, self.placeholder_text)
            self.input_entry.configure(fg='#95a5a6')
    
    def send_message(self, event=None):
        """Send user message and get AI response with typing indicator."""
        user_input = self.input_entry.get().strip()
        if not user_input or user_input == self.placeholder_text:
            return
        
        # Add user message to chat
        self.add_to_chat(user_input, "user")
        self.input_entry.delete(0, tk.END)
        self.input_entry.insert(0, self.placeholder_text)
        self.input_entry.configure(fg='#95a5a6')
        
        # Show typing indicator
        self.show_typing_indicator()
        
        # Create a queue for communication
        self.response_queue = queue.Queue()
        
        # Process in a separate thread
        thread = threading.Thread(target=self.process_query_thread, args=(user_input,))
        thread.daemon = True
        thread.start()
        
        # Start processing the queue
        self.process_queue()
    
    def show_typing_indicator(self):
        """Show typing indicator in chat."""
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.insert(tk.END, "🤖 Assistant is typing...\n", ("typing", "typing_indicator"))
        self.chat_display.see(tk.END)
        self.chat_display.config(state=tk.DISABLED)
        
        # Update status
        self.status_var.set("🤔 Thinking...")
        self.typing_var.set("💭 AI is thinking...")
        self.send_button.config(state="disabled")
    
    def hide_typing_indicator(self):
        """Hide typing indicator."""
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.tag_delete("typing_indicator")
        self.chat_display.config(state=tk.DISABLED)
    
    def process_query_thread(self, user_input):
        """Process query in a separate thread and stream results."""
        try:
            # Get response stream from assistant
            for chunk in self.assistant.process_query_stream(user_input):
                self.response_queue.put(chunk)
        except Exception as e:
            self.response_queue.put(f"Error: {e}")
        finally:
            # Signal that the stream is complete
            self.response_queue.put(None)

    def process_queue(self):
        """Process the response queue to update the GUI."""
        try:
            chunk = self.response_queue.get_nowait()
            if chunk is None:
                # End of stream
                self.reset_ui_state()
                self.refresh_notes()
                # Add a newline after the response
                self.chat_display.config(state=tk.NORMAL)
                self.chat_display.insert(tk.END, "\n\n")
                self.chat_display.config(state=tk.DISABLED)
                return

            # First chunk, hide the "typing..." message
            if self.typing_var.get():
                self.hide_typing_indicator()
                self.add_to_chat("", "assistant_stream_start")
                self.typing_var.set("") # Clear the typing var

            self.update_chat_stream(chunk)

            # Schedule the next check
            self.root.after(50, self.process_queue)

        except queue.Empty:
            # If the queue is empty, check again later
            self.root.after(50, self.process_queue)

    def update_chat_stream(self, chunk):
        """Update the chat display with a new chunk of text."""
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.insert(tk.END, chunk)
        self.chat_display.see(tk.END)
        self.chat_display.config(state=tk.DISABLED)
    
    def reset_ui_state(self):
        """Reset UI state after processing."""
        self.status_var.set("Ready")
        self.typing_var.set("")
        self.send_button.config(state="normal")
    
    def add_to_chat(self, message, sender):
        """Add message to chat display."""
        self.chat_display.config(state=tk.NORMAL)
        
        # Add timestamp
        timestamp = time.strftime("%H:%M:%S")
        self.chat_display.insert(tk.END, f"[{timestamp}] ", "system")
        
        if sender == "user":
            self.chat_display.insert(tk.END, f"👤 You: {message}\n\n", "user")
        elif sender == "assistant":
            self.chat_display.insert(tk.END, f"🤖 Assistant: {message}\n\n", "assistant")
        elif sender == "assistant_stream_start":
            self.chat_display.insert(tk.END, "🤖 Assistant: ", "assistant")
        else:
            self.chat_display.insert(tk.END, f"{message}\n\n", "system")
        
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def clear_chat(self):
        """Clear conversation history."""
        if messagebox.askyesno("Clear Chat", "Are you sure you want to start a new conversation?"):
            self.assistant.clear_context()
            self.chat_display.config(state=tk.NORMAL)
            self.chat_display.delete(1.0, tk.END)
            self.chat_display.config(state=tk.DISABLED)
            self.add_to_chat("🆕 New conversation started! Ask me anything.", "system")
    
    def save_session(self):
        """Save current session."""
        try:
            self.assistant.save_session()
            self.status_var.set("💾 Session saved successfully!")
            messagebox.showinfo("Success", "Session saved successfully!")
        except Exception as e:
            self.show_error(f"Error saving session: {e}")
    
    def show_notes(self):
        """Show study notes in a separate window."""
        notes_window = tk.Toplevel(self.root)
        notes_window.title("📚 Study Notes")
        notes_window.geometry("600x400")
        notes_window.configure(bg='white')
        
        notes_text = scrolledtext.ScrolledText(notes_window, wrap=tk.WORD, font=('Arial', 10))
        notes_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        notes = self.assistant.get_notes()
        if notes:
            for i, note in enumerate(notes, 1):
                timestamp = note['timestamp'][:19]
                notes_text.insert(tk.END, f"{i}. [{note['topic']}] - {timestamp}\n")
                notes_text.insert(tk.END, f"   {note['content']}\n\n")
        else:
            notes_text.insert(tk.END, "No study notes found.")
        
        notes_text.config(state=tk.DISABLED)
    
    def show_stats(self):
        """Show session statistics."""
        stats = self.assistant.get_session_stats()
        summary = self.assistant.generate_study_summary()
        
        stats_window = tk.Toplevel(self.root)
        stats_window.title("📊 Session Statistics")
        stats_window.geometry("500x400")
        stats_window.configure(bg='white')
        
        stats_text = scrolledtext.ScrolledText(stats_window, wrap=tk.WORD, font=('Arial', 11))
        stats_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        stats_text.insert(tk.END, summary)
        stats_text.config(state=tk.DISABLED)
    
    def add_note(self, event=None):
        """Add a study note."""
        note_content = self.note_entry.get().strip()
        if not note_content:
            return
        
        topic = self.note_topic_var.get()
        self.assistant.add_note(note_content, topic)
        self.note_entry.delete(0, tk.END)
        self.refresh_notes()
        self.status_var.set("📝 Note added successfully!")
    
    def refresh_notes(self):
        """Refresh the notes display."""
        self.notes_display.config(state=tk.NORMAL)
        self.notes_display.delete(1.0, tk.END)
        
        notes = self.assistant.get_notes()
        if notes:
            for note in notes[-6:]:
                timestamp = note['timestamp'][:16]
                self.notes_display.insert(tk.END, f"📌 [{note['topic']}] {timestamp}\n")
                self.notes_display.insert(tk.END, f"{note['content'][:30]}...\n\n")
        else:
            self.notes_display.insert(tk.END, "No notes yet.\nAdd notes using the input below.")
        
        self.notes_display.config(state=tk.DISABLED)
    
    def show_help(self):
        """Show help window."""
        help_window = tk.Toplevel(self.root)
        help_window.title("❓ Help - Study Assistant AI")
        help_window.geometry("600x500")
        help_window.configure(bg='white')
        
        help_text = scrolledtext.ScrolledText(help_window, wrap=tk.WORD, font=('Arial', 10))
        help_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        help_content = """
🎓 Study Assistant AI - Help Guide

FEATURES:
• Ask any study question
• Add notes with topics
• Track your progress
• Export your notes
• Real-time typing indicators

HOW TO USE:
1. Type your question in the input field
2. Press Enter or click Send
3. Watch the typing indicator while AI thinks
4. Read the response
5. Add notes for important concepts

TIPS:
• Be specific in your questions
• Use follow-up questions
• Add notes for important concepts
• Save your session regularly

The AI will show typing indicators while thinking!
        """
        
        help_text.insert(tk.END, help_content)
        help_text.config(state=tk.DISABLED)
    
    def show_quick_questions(self):
        """Show quick question templates."""
        questions = [
            "Explain this concept in simple terms",
            "Give me an example of this",
            "What are the key points to remember?",
            "How does this work?",
            "What's the difference between X and Y?",
            "Can you create a quiz about this topic?",
            "What are the common mistakes to avoid?",
            "How can I practice this concept?"
        ]
        
        popup = tk.Toplevel(self.root)
        popup.title("🎯 Quick Questions")
        popup.geometry("400x300")
        popup.configure(bg='white')
        
        tk.Label(popup, text="Click a question to use it:", 
                font=('Arial', 12, 'bold'), bg='white').pack(pady=10)
        
        for i, question in enumerate(questions):
            btn = tk.Button(popup, text=f"{i+1}. {question}", 
                           command=lambda q=question: self.use_quick_question(q, popup),
                           font=('Arial', 9), bg='#ecf0f1', relief='flat',
                           anchor='w', justify='left')
            btn.pack(fill=tk.X, padx=10, pady=2)
    
    def use_quick_question(self, question, popup):
        """Use a quick question."""
        self.input_entry.delete(0, tk.END)
        self.input_entry.insert(0, question)
        self.input_entry.configure(fg='#2c3e50')
        popup.destroy()
        self.input_entry.focus_set()
    
    def export_notes(self):
        """Export notes to a file."""
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
            if filename:
                notes = self.assistant.get_notes()
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write("Study Assistant AI - Exported Notes\n")
                    f.write("=" * 40 + "\n\n")
                    for i, note in enumerate(notes, 1):
                        f.write(f"{i}. [{note['topic']}] - {note['timestamp']}\n")
                        f.write(f"   {note['content']}\n\n")
                messagebox.showinfo("Success", f"Notes exported to {filename}")
        except Exception as e:
            self.show_error(f"Error exporting notes: {e}")
    
    def show_error(self, message):
        """Show error message."""
        messagebox.showerror("Error", message)
        self.status_var.set("❌ Error occurred")


def main():
    """Main function to start the GUI application."""
    try:
        app = StudyAssistantGUI()
    except Exception as e:
        print(f"Failed to start GUI application: {e}")
        print("Falling back to command-line interface...")
        from study_assistant import main as cli_main
        cli_main()


if __name__ == "__main__":
    main()
