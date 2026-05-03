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
patientSet: str = {"A", "B", "C", "D", "E"}


# ---------------- STEP 2: DEFINING DATA ----------------
# Dictionary mapping each patient to their weight
patientData: dict[str, int] = {
    "A": 60,
    "B": 80,
    "C": 90,
    "D": 100,
    "E": 110
}


# ---------------- STEP 3: DEFINING FUZZY MEMBERSHIP FUNCTION ----------------
def getFuzzyMembership(data: dict[str, int]):
    # Creating dictionary for storing fuzzy membership values
    fuzzyValues: dict[str, float] = {}

    # Looping through each element in dataset
    for name in data:
        # Getting weight of current patient
        weight: int = data[name]

        # Applying fuzzy membership formula:
        # μ(x) = (x - 60) / (110 - 60)
        muValue: float = (weight - 60) / (110 - 60)

        # Rounding value to 2 decimal places
        muValue: float = round(muValue, 2)

        # Storing result in dictionary
        fuzzyValues[name] = muValue

    # Returning fuzzy membership dictionary
    return fuzzyValues


# ---------------- STEP 4: DEFINING SUPPORT FUNCTION ----------------
def getSupportSet(fuzzyData: dict[str, float]) -> list[str]:
    # Creating list for storing support elements
    supportSet: list[str] = []

    # Looping through fuzzy membership values
    for name in fuzzyData:
        # Getting membership value
        muValue: float = fuzzyData[name]

        # Checking condition μ(x) > 0
        if muValue > 0:
            # Adding element to support set
            supportSet.append(name)

    # Returning support set
    return supportSet


# ---------------- STEP 5: MAIN EXECUTION ----------------

# Calling function for computing fuzzy membership values
fuzzyResult: dict[str, float] = getFuzzyMembership(patientData)

# Calling function for computing support (crisp set)
supportResult: list[str] = getSupportSet(fuzzyResult)


# ---------------- STEP 6: DISPLAYING OUTPUT ----------------

# Displaying universe of discourse
print("Patient Set (Universe):", patientSet)

# Displaying fuzzy membership values
print("\nFuzzy Membership Values:")
for name in fuzzyResult:
    print(f"{name} -> {fuzzyResult[name]}")

# Displaying support set
print("\nSupport (Crisp Set of Fuzzy Set):", supportResult)