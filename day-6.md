## Completion Evidence: Daily Savings Totaler

### 1. Five-Step Algorithm
1. **START** and set `total_savings = 0`.
2. Look at the list of daily savings one item at a time.
3. **IF** the item is a valid number AND is greater than `0`, add it to `total_savings`.
4. **ELSE** (if the item is negative, `0`, or text), ignore it and move to the next item.
5. After checking all three items, **DISPLAY** `total_savings` and **END**.

### 2. Three Predictions (Test Examples)

| Case Type | Input List | Predicted Output | Why? |
| :--- | :--- | :--- | :--- |
| **Normal Case** | `[500, 1000, 500]` | `2000` | All three amounts are positive numbers, so `500 + 1000 + 500 = 2000`. |
| **Empty Case** | `[]` | `0` | No savings were recorded, so the piggy bank stays at its starting value of `0`. |
| **Invalid-Input Case** | `[1000, -300, "free"]` | `1000` | `1000` is added, while `-300` (negative) and `"free"` (text) are ignored by the rule. |

### 3. Short Explanation of Design
I started `total_savings` at `0` so an empty list safely returns `0` without crashing. By setting a strict rule to skip negative numbers and text, only valid positive amounts are added to the final total
