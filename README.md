# Duplicate Character Counter

**Creator:** Marialda Cabral

A robust, interactive Python command-line application that analyzes user input to find and count duplicated characters. 

The application sorts the results alphabetically and provides the user with the option to count all characters (including symbols and spaces) or strictly alphabet letters.

## Features

* **Interactive Prompts:** Runs continuously in a `while` loop, allowing the user to check multiple strings without restarting the program.
* **Alphabetical Sorting:** All results are automatically sorted alphabetically for easy reading.
* **Letter-Only Mode:** Includes a custom function that uses ASCII values (`ord()`) to isolate and count only standard English letters (A-Z, a-z), ignoring spaces and punctuation.
* **Smart Output Formatting:** Neatly aligns the output and clearly identifies spaces instead of printing an empty void.
* **Graceful Error Handling:** Includes a `try...except` block to catch `KeyboardInterrupt` (Ctrl+C / Ctrl+D), preventing ugly traceback errors if the user forcefully exits the program.

## How It Works

In the context of this application, a "duplicate" is defined mathematically as any character with a frequency of 2 or greater. This means that triplicated, quadruplicated, and beyond are all successfully captured and displayed.

The core logic utilizes Python dictionaries and the `.get()` method to efficiently tally character occurrences in a single pass.

## Usage

1. Run the script in your terminal or Python IDE (like IDLE):
   ```bash
   python3 duplicate_counter.py

## How to Use 

* The program will first ask if you want to count only letters. Type `yes` or `no`.<br />
* Type any string of text you want to analyze.<br />
* The program will output a list of characters that appear more than once, along with their exact count.<br />
* Type `quit` at any prompt to exit the application safely.<br />

## Example Output

Give me an input, and I will check for duplicates and beyond...

Do you want to count only letters? (yes, no, or quit): no

Type anything you want (remember, quit exits): hello world

*** R E S U L T S ***<br />
'l'    : 3<br />
'o'    : 2

## Requirements

Python 3.x <br />
No external libraries or modules are required. The script uses only built-in Python logic.
