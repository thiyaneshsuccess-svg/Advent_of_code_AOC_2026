raw_input=input()
# Convert multiline input into a list
ids = list(map(int, raw_input.split()))

# Count frequencies using a dictionary
frequency = {}

for num in ids:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

# Sort IDs by frequency (highest first)
sorted_ids = sorted(frequency, key=lambda x: frequency[x], reverse=True)

# Get the three most common IDs
top_three = sorted_ids[:3]

# Multiply the IDs
answer = 1

for num in top_three:
    answer *= num

print("Total IDs:", len(ids))
print("Top three IDs:", top_three)
print("Frequencies:", [frequency[num] for num in top_three])
print("Final answer:", answer)
