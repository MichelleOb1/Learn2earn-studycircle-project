## Three Tested Values & Results
*(Using `fixed_fare = 300`)*

| Test Case | Input (`passengers`) | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Normal Case** | `4` | `Total fare for 4 passenger(s): 1200` | `Total fare for 4 passenger(s): 1200` | Pass |
| **Invalid Case (Zero)** | `0` | `Passenger count must be positive` | `Passenger count must be positive` | Pass |
| **Edge Case (One)** | `1` | `Total fare for 1 passenger(s): 300` | `Total fare for 1 passenger(s): 300` | Pass |
