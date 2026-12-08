## Completion Evidence (Five Actions & Their Inputs)

| Action | Description | Required Inputs |
| :--- | :--- | :--- |
| **1. Set Daily Budget** | Records the user's name and maximum spending limit for the day. | `user_name`, `daily_budget` |
| **2. Log Expense** | Adds a single purchase with its category and cost. | `item_name`, `amount_spent` |
| **3. Calculate Total Spent** | Adds up the cost of all logged expenses for the day. | `expenses_list` (list of amounts spent) |
| **4. Check Remaining Balance** | Subtracts total spent from the daily budget to check if overspending occurred. | `daily_budget`, `total_spent` |
| **5. Display Spending Summary** | Shows total spent, remaining balance, and a budget warning if over limit. | `user_name`, `total_spent`, `remaining_balance` |
