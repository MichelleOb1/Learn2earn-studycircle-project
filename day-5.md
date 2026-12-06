## Completion Evidence: Reusable Expense Record

### Reusable Record Design
* **Record Name:** `ExpenseRecord`
* **Essential Fields:**
  * `expense_id` (unique ID for the transaction)
  * `category` (e.g., Food, Transport, Data)
  * `amount` (cost in Naira)
  * `date` (date of purchase)
* **Ignored Details (Not Needed for Totals):** Payment method (cash vs. transfer), store name, or time of day.

### Two Example Records

| Field | Example Record 1 (Transport) | Example Record 2 (Food) |
| :--- | :--- | :--- |
| **`expense_id`** | `EXP-001` | `EXP-002` |
| **`category`** | `Transport` | `Food` |
| **`amount`** | `800` | `1500` |
| **`date`** | `2026-12-06` | `2026-12-06` |
