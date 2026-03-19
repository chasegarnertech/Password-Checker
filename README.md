# Password Checker

A simple Python program that checks whether a password meets basic strength requirements based on the user's input.

## Description

This program asks the user to enter a password, then checks it for several important conditions. It determines whether the password is short, medium, or long, checks if it contains at least one capital letter, and checks if it contains at least one number.

At the end, the program decides whether the password is valid based on the following rules:

- At least 8 characters long
- Contains at least one capital letter
- Contains at least one number

This project was created while learning Python fundamentals and practicing user input, conditional statements, string methods, and Boolean logic.

## How It Works

1. The user enters a password.
2. The program checks the length of the password.
3. The program tells whether the password is:
   - Short
   - Medium
   - Long
4. The program checks for at least one capital letter.
5. The program checks for at least one number.
6. The program performs a final validation check.
7. The result is displayed in the terminal.

## Example

```python
Please Enter your Password Here: 12345678
Length: Medium
Does NOT have capital letter
Has a number
Invalid password
```

## Requirements Checked

The password is considered valid if it meets all of the following:

- At least **8 characters long**
- Contains at least **one capital letter**
- Contains at least **one number**

## Concepts Used

- Python variables  
- `input()` for user interaction  
- `len()` for length checking  
- `if`, `elif`, `else` statements  
- `any()` function  
- String methods:
  - `isupper()`
  - `isdigit()`
- Boolean variables  
- Logical operators (`and`)  
- Console output with `print()`

## File Structure

```bash
Password-Checker/
├── password-checker.py
└── README.md
```

## Future Improvements

- Add special character requirement  
- Improve password strength feedback  
- Prevent common/weak passwords  
- Loop until a valid password is entered  
- Add password strength scoring system  
- Enhance formatting and user experience  

## Author

Chase Garner