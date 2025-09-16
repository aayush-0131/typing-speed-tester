import time
import random

def typing_test():
    """Main function to run the typing speed test."""
    
    sentences = [
        "The quick brown fox jumps over the lazy dog.",
        "Programming is the art of telling a computer what to do.",
        "Never underestimate the bandwidth of a station wagon full of tapes.",
        "The journey of a thousand miles begins with a single step.",
        "To be or not to be, that is the question."
    ]

    # --- NEW: Main loop to allow playing again ---
    while True:
        target_sentence = random.choice(sentences)
        
        print("\n--- Typing Speed Test ---")
        print("Type the following sentence. The timer starts after your first key press.")
        print(f"\n{target_sentence}\n") # Removed the confusing quotes
        
        input("Press Enter to start...")
        
        start_time = time.time()
        user_input = input("Start typing now: ")
        end_time = time.time()
        
        elapsed_time = end_time - start_time
        
        # Calculate WPM
        words_typed = len(user_input) / 5
        # Avoid division by zero if elapsed_time is 0
        wpm = (words_typed / elapsed_time) * 60 if elapsed_time > 0 else 0
        
        # Calculate Accuracy
        correct_chars = 0
        for i, char in enumerate(target_sentence):
            try:
                if user_input[i] == char:
                    correct_chars += 1
            except IndexError:
                break
        
        accuracy = (correct_chars / len(target_sentence)) * 100
        
        print("\n--- Results ---")
        print(f"Time elapsed: {elapsed_time:.2f} seconds")
        print(f"Your WPM: {wpm:.2f}")
        print(f"Accuracy: {accuracy:.2f}%")
        print("---------------")

        # --- NEW: Ask to play again ---
        again = input("Do you want to play again? (yes/no): ").lower()
        if again != 'yes':
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    typing_test()