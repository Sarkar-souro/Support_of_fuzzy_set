# Support_of_Fuzzy_Set_in_Python

This program demonstrates how Python can be used to implement concepts of **Fuzzy Set Theory**, including **membership functions, support sets, and structured execution flow**.

This program is not just about performing calculations.

-----------------------

## It teaches:

- How fuzzy membership values are computed  
- How mathematical formulas are implemented in code  
- How support of a fuzzy set is derived  
- How structured programming improves readability  
- How real-world uncertainty is modeled using fuzzy logic  

-----------------------

## Why is this important?

Because fuzzy logic is used in:

1. Artificial Intelligence  
2. Machine Learning Systems  
3. Decision-Making Systems  
4. Control Systems (ACs, Washing Machines, etc.)  
5. Real-world uncertainty modeling  

---

# Support (Crisp) of a Fuzzy Set using Python

A simple yet professionally structured Python program demonstrating the fundamentals of **Fuzzy Set Theory** along with clean and modular coding practices.

---

## Project Overview

This project showcases how a **Fuzzy Set** can be represented and processed using Python.

It defines a set of patients and their weights, computes **fuzzy membership values**, and then extracts the **support (crisp set)** based on those values.

It focuses on combining **mathematical concepts with clean code structure**.

---

## Concepts Demonstrated

1. Fuzzy Membership Function  
2. Support of a Fuzzy Set  
3. Universe of Discourse  
4. Dictionary-based Data Representation  
5. Function-based Modular Programming  
6. Structured Execution Flow  

---

## Code Structure

```python
# ---------------------------------------------------------
# Program: Support (Crisp) of a Fuzzy Set
# ---------------------------------------------------------
# This program:
# 1. Defines the universe of discourse (set of patients)
# 2. Assigns weights to each patient
# 3. Computes fuzzy membership values
# 4. Finds the support (crisp set) from fuzzy values
# ---------------------------------------------------------


# ---------------- STEP 1: DEFINING SET ----------------
# Set representing all patients (Universe of Discourse)
patientSet = {"A", "B", "C", "D", "E"}


# ---------------- STEP 2: DEFINING DATA ----------------
# Dictionary mapping each patient to their weight
patientData = {
    "A": 60,
    "B": 80,
    "C": 90,
    "D": 100,
    "E": 110
}


# ---------------- STEP 3: DEFINING FUZZY MEMBERSHIP FUNCTION ----------------
def getFuzzyMembership(data):
    # Creating dictionary for storing fuzzy membership values
    fuzzyValues = {}

    # Looping through each patient in dataset
    for name in data:
        # Getting weight of current patient
        weight = data[name]

        # Applying fuzzy membership formula:
        # μ(x) = (x - 60) / (110 - 60)
        muValue = (weight - 60) / (110 - 60)

        # Rounding value to 2 decimal places
        muValue = round(muValue, 2)

        # Storing result in dictionary
        fuzzyValues[name] = muValue

    # Returning fuzzy membership dictionary
    return fuzzyValues


# ---------------- STEP 4: DEFINING SUPPORT FUNCTION ----------------
def getSupportSet(fuzzyData):
    # Creating list for storing support elements
    supportSet = []

    # Looping through fuzzy membership values
    for name in fuzzyData:
        # Getting membership value
        muValue = fuzzyData[name]

        # Checking condition μ(x) > 0
        if muValue > 0:
            # Adding element to support set
            supportSet.append(name)

    # Returning support set
    return supportSet


# ---------------- STEP 5: MAIN EXECUTION ----------------
def main():
    # Calling function for computing fuzzy membership values
    fuzzyResult = getFuzzyMembership(patientData)

    # Calling function for computing support (crisp set)
    supportResult = getSupportSet(fuzzyResult)

    # ---------------- STEP 6: DISPLAYING OUTPUT ----------------

    # Displaying universe of discourse
    print("Patient Set (Universe):", patientSet)

    # Displaying fuzzy membership values
    print("\nFuzzy Membership Values:")
    for name in fuzzyResult:
        print(f"{name} -> {fuzzyResult[name]}")

    # Displaying support set
    print("\nSupport (Crisp Set of Fuzzy Set):", supportResult)


# Ensuring controlled execution of program
if __name__ == "__main__":
    main()
```

---

## Why This Structure Is Used

### Mathematical Modeling

The program translates a mathematical formula into code:

μ(x) = (x - 60) / (110 - 60)

This helps in understanding how theoretical concepts are implemented practically.

---

### Modular Design

Functions like `getFuzzyMembership()` and `getSupportSet()` break the program into logical parts, improving readability and reusability.

---

### Clean Execution Flow

The `main()` function separates the program logic from execution, improving maintainability.

---

### Safe Entry Point

The condition:

```python
if __name__ == "__main__":
```

ensures the program runs only when executed directly.

---

## Industry Relevance

This pattern is used in:

- AI-based decision systems  
- Data science preprocessing  
- Intelligent control systems  
- Expert systems  
- Robotics and automation  

---

## Skills Highlighted

- Understanding of Fuzzy Logic Concepts  
- Mathematical Implementation in Code  
- Clean Code Practices  
- Function-based Program Design  
- Data Structuring using Dictionaries  

---

## Example Output

```bash
Patient Set (Universe): {'A', 'B', 'C', 'D', 'E'}

Fuzzy Membership Values:
A -> 0.0
B -> 0.4
C -> 0.6
D -> 0.8
E -> 1.0

Support (Crisp Set of Fuzzy Set): ['B', 'C', 'D', 'E']
```

---

## Conclusion

This project demonstrates that mathematical concepts like **fuzzy sets and support** can be implemented using **clean and structured Python code**, forming a strong foundation for advanced topics in AI and data science.

---

## Author

Sourojit Sarkar  
Python Developer |