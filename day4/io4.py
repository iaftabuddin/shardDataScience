# # Converts space-separated inputs to integers
# numbers = map(int, input("Enter numbers: ").split()))

A , B , C = map(int, input("Enter number of games won, drawn and lost (space-separated): ").split())

total_points = (A * 3) + (B * 1) + (C * 0)
print(total_points)

