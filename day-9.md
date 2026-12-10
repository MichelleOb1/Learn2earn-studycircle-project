## Observation Note (Valid vs. Invalid Input)
* **Valid-Input Case (`90`):** Entering `90` converted the text input into an integer (`90`), divided it by `60`, and printed `Study duration in hours: 1.5`.
* **Invalid-Input Failure (`ninety`):** Entering `'ninety'` caused the program to stop with a `ValueError: invalid literal for int() with base 10: 'ninety'` because `int()` can only convert numeric characters into a whole number, not English words.
