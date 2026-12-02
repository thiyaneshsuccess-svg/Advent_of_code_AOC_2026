raw_data=input()
# Convert raw text into integers
ids = [int(x) for x in raw_data.split()]

# Count frequencies
frequency = {}

for num in ids:
    frequency[num] = frequency.get(num, 0) + 1

# Sort by frequency
sorted_ids = sorted(frequency.items(), key=lambda x: (x[1], x[0]))

# Find three least common IDs
least_three = sorted_ids[:3]

# Multiply them
result = 1

for num, count in least_three:
    print(f"ID: {num} | Frequency: {count}")
    result *= num

print("\nFinal Answer:", result)
