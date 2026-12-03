# Learn2earn-studycircle-project

# Day 2: Transport-Fare Calculator Logic

## 1. Practise (Inputs, Output, and Rules)
* **Inputs:** 
  1. `fare_per_person` (the cost of one ticket, e.g., 500)
  2. `passengers` (the number of people traveling, e.g., 3)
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

# Day 3: Pseudocode & Tracing

## 1. Practise (Pseudocode & Hand Trace)

### Pseudocode
```text
START
  READ study_minutes
  READ target_minutes

  IF study_minutes >= target_minutes THEN
    DISPLAY "Target met! Great job."
  ELSE
    DISPLAY "Keep practising to reach your goal."
  ENDIF
END
```

### Hand Trace (2 Examples)
* **Example 1 (Goal Not Met):**
  * **Inputs:** `study_minutes = 35`, `target_minutes = 60`
  * **Check:** Is `35 >= 60`? **False.**
  * **Output:** `Keep practising to reach your goal.`

* **Example 2 (Goal Met Exactly):**
  * **Inputs:** `study_minutes = 60`, `target_minutes = 60`
  * **Check:** Is `60 >= 60`? **True.**
  * **Output:** `Target met! Great job.`

---

## 2. Knowledge Check
1. **Why should the comparison use `>=` instead of `>`?**
   * Using `>` (greater than) would fail when a learner studies the exact target amount (e.g., 60 out of 60 minutes), unfairly telling them they missed their goal. Using `>=` (greater than or equal to) ensures hitting the exact target counts as a success.
2. **Can you describe the entire algorithm without mentioning Python?**
   * Yes. An algorithm is just the logical steps to solve a problem, so it can be written in plain English or pseudocode and later translated into any programming language (like Python, JavaScript, or C++).
 
