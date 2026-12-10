# Day 11: String Cleaning and F-Strings

## Working Script (`clean_report.py`)
```python
raw_name = "  Michelle  "
cleaned_name = raw_name.strip().lower()
topic = "Python Strings"
minutes = 45

report = f"Hello, {cleaned_name}! You completed {minutes} minutes on {topic}."
print(report)
```

## Sample Input & Formatted Output
* **Sample Input:** `"  Michelle  "`
* **Formatted Output:** `Hello, michelle! You completed 45 minutes on Python Strings.`
