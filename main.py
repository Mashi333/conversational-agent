import sys
from dialog_manager import DialogManager

def main():
    print("Neuro-Symbolic Goal-Driven Restaurant Conversational Agent")
    print("Type 'exit' or 'quit' to stop.")
    
    try:
        import clingo
    except ImportError:
        print("\n[ERROR] The 'clingo' package is not installed.")
        print("Please install it using: pip install clingo")
        sys.exit(1)
        
    dm = DialogManager()
    
    while True:
        try:
            user_input = input("\nYou: ")
            if user_input.lower() in ['exit', 'quit']:
                break
            if not user_input.strip():
                continue
                
            dm.process_input(user_input)
            
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    main()
