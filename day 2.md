# Day 2: Transport-Fare Calculator Logic

## 1. Practise (Inputs, Output, and Rules)
* **Inputs:** 
  1. `fare_per_person` (the cost of one ticket)
  2. `passengers` (the number of people traveling)
* **Expected Output:** 
  * `total_fare` (the total amount to be paid)
* **Three Rules:**
  1. **Calculation Rule:** Multiply `fare_per_person` by `passengers` to get `total_fare`.
  2. **Validation Rule (Invalid Passenger Count):** If `passengers` is less than `1` (such as `0` or `-2`), do not calculate a fare; instead, display an error message: *"Invalid passenger count. Please enter at least 1 passenger."*
  3. **Validation Rule (Invalid Fare):** If `fare_per_person` is `0` or negative, display an error message: *"Fare per person must be greater than 0."*

---

## 2. Knowledge Check
1. **For a calculator, what are the inputs and outputs?**
   * **Inputs** are the numbers and mathematical operations the user enters (e.g., `5` and `3`, plus `+`), and the **output** is the final calculated result displayed on screen (`8`).
2. **Why is -2 passengers not a normal input?**
   * In the real world, you cannot have a negative number of people riding a vehicle. Allowing `-2` would produce a negative fare (`-1000`), which makes no sense for a transport business.

---

## 3. Completion Evidence (Input-Output Table)

| Case Type | Input: `fare_per_person` | Input: `passengers` | Expected Output |
| :--- | :--- | :--- | :--- |
| **Normal Case** | 500 | 3 | `1500` |
| **Edge Case (1 person)** | 500 | 1 | `500` |
| **Invalid Case (Negative)** | 500 | -2 | `Invalid passenger count. Please enter at least 1 passenger.` |
