```python
# Import the sys module for system-specific parameters and functions
import sys

# Create an infinite loop to continuously prompt the user for input
while True:
    # Print a message to inform the user what they need to type to exit the loop
    print('Type exit to exit.')
    
    # Get the user's input and store it in the response variable
    response = input('>')
    
    # Check if the user's input is 'exit', and if so, exit the program
    if response == 'exit':
        # Use sys.exit() to exit the program
        sys.exit()
    
    # Print a message indicating that the user's input was recorded
    print('You typed ' + response + '.')