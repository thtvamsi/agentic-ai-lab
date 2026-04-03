import re

# Step 1: Extract numbers
def extract_numbers(text):
    return list(map(int, re.findall(r'\d+', text)))

# Step 2: Calculate average
def calculate_average(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)

# Step 3: Generate summary
def summarize_result(avg):
    return f"The average is {avg}. This is a moderate value."

# MAIN AGENT
user_input = input("Enter command: ")

# Step-by-step execution
print("\n--- Agent Planning ---")

# Step 1
numbers = extract_numbers(user_input)
print("Step 1: Extracted Numbers:", numbers)

# Step 2
avg = calculate_average(numbers)
print("Step 2: Calculated Average:", avg)

# Step 3
summary = summarize_result(avg)
print("Step 3: Summary:", summary)

print("\nFinal Output:", summary)