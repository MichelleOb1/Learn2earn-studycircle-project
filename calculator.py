fare = 300
passengers = int(input("Enter the number of passengers: "))
if passengers <= 0:
	print("Passenger count must be positive")
else:
	total_fare = fare * passengers
	print(f"Total fare for {passengers} passenger(s): {total_fare}")