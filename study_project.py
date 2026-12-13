def check_progress(minutes, target):
	if minutes == 0:
		return "Not started"
	elif minutes >= target:
		return "Completed"
	else:
		return "In progress"

# Three tests reaching every branch (for target = 60):

print("Test 1 (0 mins) :", check_progress(0, 60))   # Branch 1: Not Started

print("Test 2 (30 mins):", check_progress(30, 60))  # Branch 3: In Progress

print("Test 3 (75 mins):", check_progress(75, 60))  # Branch 2: Completed