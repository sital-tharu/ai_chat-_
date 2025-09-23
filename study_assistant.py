#!/usr/bin/env python3
"""
Study Assistant AI - A locally-hosted AI tutoring application using Ollama
Author: AI Assistant
Version: 1.0.0
"""

import ollama
import json
import os
import datetime
import logging
from typing import List, Dict, Optional
import sys

class StudyAssistant:
    """
    Main Study Assistant AI class that handles Ollama integration,
    conversation management, and study features.
    """
    
    def __init__(self, model_name: str = "phi3", gui_mode: bool = False):
        """
        Initialize the Study Assistant with Ollama integration.
        
        Args:
            model_name (str): Name of the Ollama model to use
            gui_mode (bool): Flag to indicate if running in GUI mode
        """
        self.model_name = model_name
        self.gui_mode = gui_mode
        self.conversation_history = []
        self.study_notes = []
        self.session_start_time = datetime.datetime.now()
        self.study_topics = set()
        
        # Setup logging
        self.setup_logging()
        
        # Initialize Ollama connection
        self.initialize_ollama()
        
        # Load saved data
        self.load_saved_data()
        
    def setup_logging(self):
        """Setup logging configuration."""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('study_assistant.log'),
                logging.StreamHandler(sys.stdout)
            ]
        )
        self.logger = logging.getLogger(__name__)
        
    def initialize_ollama(self):
        """Initialize connection to Ollama API."""
        try:
            # Test connection to Ollama
            models = ollama.list()
            available_models = [model['model'] for model in models['models']]
            
            if self.model_name not in available_models:
                self.logger.warning(f"Model '{self.model_name}' not found. Available models: {available_models}")
                if available_models:
                    self.model_name = available_models[0]
                    self.logger.info(f"Using model: {self.model_name}")
                else:
                    raise Exception("No Ollama models available. Please install a model first.")
            
            self.logger.info(f"Successfully connected to Ollama with model: {self.model_name}")
            
        except Exception as e:
            self.logger.error(f"Failed to initialize Ollama: {e}")
            raise Exception(f"Ollama connection failed: {e}")
    
    def process_query(self, user_input: str) -> str:
        """
        Process user query and return AI response.
        
        Args:
            user_input (str): User's question or input
            
        Returns:
            str: Formatted AI response
        """
        try:
            # Add user input to conversation history
            self.conversation_history.append({
                "role": "user",
                "content": user_input,
                "timestamp": datetime.datetime.now().isoformat()
            })
            
            # Prepare context for the model
            context = self.prepare_context()
            
            # Show thinking indicator (only in CLI mode)
            if not self.gui_mode:
                print("🤔 Thinking...", end="", flush=True)
            
            # Send query to Ollama with streaming
            response_stream = ollama.chat(
                model=self.model_name,
                messages=context + [{"role": "user", "content": user_input}],
                stream=True
            )
            
            # Clear thinking indicator (only in CLI mode)
            if not self.gui_mode:
                print("\r" + " " * 20 + "\r", end="", flush=True)
            
            ai_response = ""
            if not self.gui_mode:
                print("\n🤖 Study Assistant Response:\n" + "=" * 50 + "\n")

            for chunk in response_stream:
                chunk_content = chunk['message']['content']
                ai_response += chunk_content
                if not self.gui_mode:
                    print(chunk_content, end="", flush=True)

            # Add AI response to conversation history
            self.conversation_history.append({
                "role": "assistant",
                "content": ai_response,
                "timestamp": datetime.datetime.now().isoformat()
            })
            
            # Extract topics for tracking
            self.extract_topics(user_input)
            
            # Format and enhance response
            # With streaming, the response is already printed. 
            # We can return a summary or just an empty string.
            # For now, let's just return the footer.
            
            if not self.gui_mode:
                return "\n\n" + "=" * 50 + f"\n💡 Tip: Ask follow-up questions or use '/help' for more commands"
            else:
                return ai_response

        except Exception as e:
            # Clear thinking indicator on error
            print("\r" + " " * 20 + "\r", end="", flush=True)
            self.logger.error(f"Error processing query: {e}")
            return f"I apologize, but I encountered an error processing your question: {e}\nPlease try again or check if Ollama is running properly."
    
    def process_query_stream(self, user_input: str):
        """
        Process user query and stream the AI response.
        
        Args:
            user_input (str): User's question or input
            
        Yields:
            str: Chunks of the AI response
        """
        try:
            # Add user input to conversation history
            self.conversation_history.append({
                "role": "user",
                "content": user_input,
                "timestamp": datetime.datetime.now().isoformat()
            })
            
            # Prepare context for the model
            context = self.prepare_context()
            
            # Send query to Ollama with streaming
            response_stream = ollama.chat(
                model=self.model_name,
                messages=context + [{"role": "user", "content": user_input}],
                stream=True
            )
            
            ai_response = ""
            for chunk in response_stream:
                chunk_content = chunk['message']['content']
                ai_response += chunk_content
                yield chunk_content

            # Add full AI response to conversation history
            self.conversation_history.append({
                "role": "assistant",
                "content": ai_response,
                "timestamp": datetime.datetime.now().isoformat()
            })
            
            # Extract topics for tracking
            self.extract_topics(user_input)

        except Exception as e:
            self.logger.error(f"Error processing query stream: {e}")
            yield f"I apologize, but I encountered an error: {e}"

    def prepare_context(self) -> List[Dict]:
        """
        Prepare conversation context for the model.
        
        Returns:
            List[Dict]: Recent conversation history
        """
        # Keep only the last 10 exchanges to manage context window
        recent_history = self.conversation_history[-20:]  # 10 exchanges = 20 messages
        
        return [
            {
                "role": msg["role"],
                "content": msg["content"]
            }
            for msg in recent_history
        ]
    
    def format_response(self, response: str, user_input: str) -> str:
        """
        Format and enhance the AI response for better readability.
        
        Args:
            response (str): Raw AI response
            user_input (str): Original user input
            
        Returns:
            str: Formatted response
        """
        if self.gui_mode:
            return response

        # Add response header
        formatted = f"\n🤖 Study Assistant Response:\n"
        formatted += "=" * 50 + "\n\n"
        
        # Format the response with proper structure
        lines = response.split('\n')
        formatted_lines = []
        
        for line in lines:
            line = line.strip()
            if not line:
                formatted_lines.append("")
                continue
                
            # Format different types of content
            if line.startswith('#') or line.startswith('##') or line.startswith('###'):
                formatted_lines.append(f"\n{line}")
            elif line.startswith('-') or line.startswith('*'):
                formatted_lines.append(f"  {line}")
            elif line.startswith(('1.', '2.', '3.', '4.', '5.')):
                formatted_lines.append(f"  {line}")
            else:
                formatted_lines.append(line)
        
        formatted += '\n'.join(formatted_lines)
        
        # Add footer with helpful suggestions
        formatted += "\n\n" + "=" * 50
        formatted += f"\n💡 Tip: Ask follow-up questions or use '/help' for more commands"
        
        return formatted
    
    def extract_topics(self, user_input: str):
        """Extract study topics from user input for tracking."""
        # Simple topic extraction - can be enhanced
        topics = []
        common_subjects = [
            'math', 'mathematics', 'algebra', 'calculus', 'geometry',
            'science', 'physics', 'chemistry', 'biology', 'chemistry',
            'programming', 'coding', 'python', 'javascript', 'java',
            'history', 'literature', 'english', 'language',
            'psychology', 'philosophy', 'economics'
        ]
        
        user_lower = user_input.lower()
        for subject in common_subjects:
            if subject in user_lower:
                topics.append(subject)
        
        self.study_topics.update(topics)
    
    def save_session(self):
        """Save current session data to files."""
        try:
            # Save conversation history
            with open('conversation_history.json', 'w') as f:
                json.dump(self.conversation_history, f, indent=2)
            
            # Save study notes
            with open('study_notes.json', 'w') as f:
                json.dump(self.study_notes, f, indent=2)
            
            # Save session summary
            session_data = {
                "session_start": self.session_start_time.isoformat(),
                "session_end": datetime.datetime.now().isoformat(),
                "topics_studied": list(self.study_topics),
                "total_queries": len([msg for msg in self.conversation_history if msg["role"] == "user"]),
                "model_used": self.model_name
            }
            
            with open('session_summary.json', 'w') as f:
                json.dump(session_data, f, indent=2)
            
            self.logger.info("Session data saved successfully")
            
        except Exception as e:
            self.logger.error(f"Error saving session: {e}")
    
    def load_saved_data(self):
        """Load previously saved data."""
        try:
            # Load conversation history
            if os.path.exists('conversation_history.json'):
                with open('conversation_history.json', 'r') as f:
                    self.conversation_history = json.load(f)
            
            # Load study notes
            if os.path.exists('study_notes.json'):
                with open('study_notes.json', 'r') as f:
                    self.study_notes = json.load(f)
            
            self.logger.info("Previous data loaded successfully")
            
        except Exception as e:
            self.logger.warning(f"Could not load saved data: {e}")
    
    def add_note(self, note: str, topic: str = "General"):
        """Add a study note."""
        note_entry = {
            "content": note,
            "topic": topic,
            "timestamp": datetime.datetime.now().isoformat()
        }
        self.study_notes.append(note_entry)
        self.logger.info(f"Note added for topic: {topic}")
    
    def get_notes(self, topic: str = None) -> List[Dict]:
        """Retrieve study notes, optionally filtered by topic."""
        if topic:
            return [note for note in self.study_notes if topic.lower() in note["topic"].lower()]
        return self.study_notes
    
    def clear_context(self):
        """Clear conversation context."""
        self.conversation_history = []
        self.logger.info("Conversation context cleared")
    
    def get_session_stats(self) -> Dict:
        """Get current session statistics."""
        user_queries = [msg for msg in self.conversation_history if msg["role"] == "user"]
        session_duration = datetime.datetime.now() - self.session_start_time
        
        return {
            "total_queries": len(user_queries),
            "session_duration": str(session_duration).split('.')[0],  # Remove microseconds
            "topics_studied": list(self.study_topics),
            "notes_count": len(self.study_notes),
            "model_used": self.model_name
        }
    
    def generate_study_summary(self) -> str:
        """Generate a summary of the current study session."""
        stats = self.get_session_stats()
        
        summary = f"\n📚 Study Session Summary\n"
        summary += "=" * 30 + "\n"
        summary += f"Duration: {stats['session_duration']}\n"
        summary += f"Questions Asked: {stats['total_queries']}\n"
        summary += f"Topics Studied: {', '.join(stats['topics_studied']) if stats['topics_studied'] else 'None'}\n"
        summary += f"Notes Created: {stats['notes_count']}\n"
        summary += f"Model Used: {stats['model_used']}\n"
        
        return summary


def main():
    """Main application loop."""
    print("🎓 Welcome to Study Assistant AI!")
    print("Type 'help' for commands, 'quit' to exit.\n")
    
    # Initialize the study assistant
    try:
        assistant = StudyAssistant()
    except Exception as e:
        print(f"❌ Failed to initialize Study Assistant: {e}")
        print("Please ensure Ollama is running and you have a model installed.")
        print("Run: ollama pull llama2")
        return
    
    # Main interaction loop
    while True:
        try:
            user_input = input("\n> ").strip()
            
            if not user_input:
                continue
                
            # Handle special commands
            if user_input.lower() == 'quit' or user_input.lower() == 'exit':
                print("\n📝 Saving session...")
                assistant.save_session()
                print("👋 Thank you for studying! Goodbye!")
                break
                
            elif user_input.lower() == 'help':
                show_help()
                continue
                
            elif user_input.lower() == '/new':
                assistant.clear_context()
                print("🆕 New conversation started!")
                continue
                
            elif user_input.lower() == '/save':
                assistant.save_session()
                print("💾 Session saved successfully!")
                continue
                
            elif user_input.lower() == '/notes':
                show_notes(assistant)
                continue
                
            elif user_input.lower() == '/stats':
                stats = assistant.get_session_stats()
                print(assistant.generate_study_summary())
                continue
                
            elif user_input.lower().startswith('/note '):
                note_content = user_input[6:].strip()
                if note_content:
                    assistant.add_note(note_content)
                    print("📝 Note added successfully!")
                else:
                    print("Please provide note content after '/note '")
                continue
                
            elif user_input.lower().startswith('/model '):
                new_model = user_input[7:].strip()
                try:
                    assistant.model_name = new_model
                    assistant.initialize_ollama()
                    print(f"🔄 Switched to model: {new_model}")
                except Exception as e:
                    print(f"❌ Failed to switch model: {e}")
                continue
            
            # Process regular query
            response = assistant.process_query(user_input)
            print(response)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            assistant.save_session()
            break
        except Exception as e:
            print(f"❌ An error occurred: {e}")
            assistant.logger.error(f"Unexpected error: {e}")


def show_help():
    """Display help information."""
    help_text = """
🆘 Study Assistant AI - Help Commands
=====================================

Basic Commands:
  help          - Show this help message
  quit/exit     - Exit the application
  /new          - Start a new conversation (clear context)
  /save         - Save current session
  /stats        - Show session statistics
  /notes        - View saved study notes
  /note <text>  - Add a study note
  /model <name> - Switch to a different model

Study Tips:
  • Ask specific questions for better answers
  • Use follow-up questions to dive deeper
  • Ask for examples when concepts are unclear
  • Request different explanation levels (beginner/intermediate/advanced)
  • Ask for practice problems or quizzes

Example Questions:
  • "Explain photosynthesis in simple terms"
  • "What is the derivative of x^2?"
  • "Give me an example of a for loop in Python"
  • "How does the water cycle work?"
  • "Can you create a quiz about World War II?"

The AI will remember our conversation context, so you can ask follow-up questions!
"""
    print(help_text)


def show_notes(assistant):
    """Display study notes."""
    notes = assistant.get_notes()
    
    if not notes:
        print("📝 No study notes found. Use '/note <text>' to add notes.")
        return
    
    print("\n📝 Your Study Notes:")
    print("=" * 30)
    
    for i, note in enumerate(notes, 1):
        timestamp = note['timestamp'][:19]  # Remove microseconds
        print(f"\n{i}. [{note['topic']}] - {timestamp}")
        print(f"   {note['content']}")


if __name__ == "__main__":
    main()