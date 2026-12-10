## Five Predictions vs. Actual Results
*(Using `completed_minutes = 45` and `target_minutes = 60`)*

| # | Expression | Predicted Result | Actual Result | Match? |
| :--- | :--- | :--- | :--- | :--- |
| **1** | `completed_minutes >= target_minutes` | `False` | `False` | Yes |
| **2** | `completed_minutes < target_minutes` | `True` | `True` | Yes |
| **3** | `completed_minutes == target_minutes` | `False` | `False` | Yes |
| **4** | `completed_minutes > target_minutes` | `False` | `False` | Yes |
| **5** | `target_minutes - completed_minutes` | `15` | `15` | Yes |
