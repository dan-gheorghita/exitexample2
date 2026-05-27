# exitExample.py

**Program Description:**

This Python script is a simple text-based input loop that continuously prompts the user for input until they type the word "exit". The program is designed to record the user's input and display a confirmation message after each input.

**Key Features:**

1. **Infinite Loop**: The program runs indefinitely until the user types "exit".
2. **User Input**: The user is prompted to type a message, which is stored in the `response` variable.
3. **Exit Condition**: If the user types "exit", the program exits using `sys.exit()`.
4. **Confirmation Message**: After each input, a message is printed to confirm that the user's input was recorded.

**Code Snippet Explanation:**

The code can be broken down into four main sections:

1. **Importing the sys Module**: The `sys` module is imported for system-specific parameters and functions.
2. **Infinite Loop**: A `while True` loop is created to