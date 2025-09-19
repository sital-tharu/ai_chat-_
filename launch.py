#!/usr/bin/env python3
"""
Study Assistant AI Launcher
Choose between CLI and GUI versions
"""

import sys
import os

def main():
    """Main launcher function."""
    print("🎓 Study Assistant AI Launcher")
    print("=" * 40)
    print("Choose your preferred interface:")
    print("1. Command Line Interface (CLI)")
    print("2. Graphical User Interface (GUI)")
    print("3. Exit")
    
    while True:
        try:
            choice = input("\nEnter your choice (1-3): ").strip()
            
            if choice == "1":
                print("\nStarting CLI version...")
                from study_assistant import main as cli_main
                cli_main()
                break
                
            elif choice == "2":
                print("\nStarting GUI version...")
                try:
                    from study_assistant_gui import main as gui_main
                    gui_main()
                except ImportError as e:
                    print(f"GUI not available: {e}")
                    print("Make sure tkinter is installed.")
                    print("Falling back to CLI...")
                    from study_assistant import main as cli_main
                    cli_main()
                break
                
            elif choice == "3":
                print("Goodbye!")
                sys.exit(0)
                
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")
                
        except KeyboardInterrupt:
            print("\nGoodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"Error: {e}")
            print("Please try again.")

if __name__ == "__main__":
    main()
