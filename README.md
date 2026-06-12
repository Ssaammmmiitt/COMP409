# Compiler Design Lab

## Student Information
- **Name:** Sammit Poudyal
- **Roll Number:** 50
- Computer Engineering (CE), Year IV, Semester I

## Repository Overview
This repository contains the source code for the Compiler Design laboratory experiments. Each lab folder contains a Python script that implements a specific compiler design concept. The implementations rely on basic programming constructs and do not use external or built-in libraries for the core logic.

## File Structure

- **`Lab1/lab1.py`**  
  Implements a lexical analyzer (token generator). It reads a source code text file, extracts lexemes, and classifies them into tokens such as keywords, identifiers, numbers, operators, and delimiters. The logic uses basic string operations and character-by-character parsing.

- **`Lab2/lab2.py`**  
  Implements a manual regular expression validator. It checks whether a given input string is a valid programming identifier (starts with a letter or underscore, followed by letters, digits, or underscores). This is done by manually evaluating character rules instead of using Python's built-in `re` module.

- **`Lab3/lab3.py`**  
  Implements an algorithm to remove immediate left recursion from a context-free grammar. It takes a set of production rules, separates recursive and non-recursive productions, and applies the standard mathematical transformation to make the grammar suitable for top-down parsing.

## How to Run

Ensure you have Python 3 installed on your system. Navigate to the root directory of this repository and run the desired script from the terminal or command prompt:

```bash
python Lab1/lab1.py
python Lab2/lab2.py
python Lab3/lab3.py
```
