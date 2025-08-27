import os
import re

# === 1. Create a text file with full name ===
# The actual path to your file
file_path = "c:/Users/HP/OneDrive/Documents/My Codes/Python with Bincom Academy/Python Assignment 2/fullname.txt"

try:
    with open(file_path, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print(f"Error: The file was not found at {file_path}")

# === 2. Read and extract first, middle, last name using regex ===
# CORRECTED: Use the 'file_path' variable for all file operations
#            The program was failing here because it was looking for "fullname.txt"
#            in the current working directory instead of the full path.
with open(file_path, "r") as file:
    name_line = file.read()

match = re.match(r"(\w+)\s+(\w+)\s+(\w+)", name_line)
if match:
    first_name, middle_name, last_name = match.groups()
    print("First Name:", first_name)
    print("Middle Name:", middle_name)
    print("Last Name:", last_name)
else:
    print("Could not extract full name properly.")

# === 3. Print local file path using os ===
# NOTE: This will print the full path you provided.
print("Local File Path:", os.path.abspath(file_path))

# === 4. Extract baby names from uploaded HTML file using regex ===
# Assuming 'baby2008.html' is in the same directory as 'fullname.txt'
html_file_path = "c:/Users/HP/OneDrive/Documents/My Codes/Python with Bincom Academy/Python Assignment 2/baby2008.html"
with open(html_file_path, "r", encoding="utf-8") as f:
    html = f.read()

# Use regex to extract rows with: <td>Rank</td><td>MaleName</td><td>FemaleName</td>
pattern = r"<tr align=\"right\"><td>\d+</td><td>(\w+)</td><td>(\w+)</td>"
matches = re.findall(pattern, html)

male_names = [m[0] for m in matches]
female_names = [m[1] for m in matches]

# === 5. Selection Sort Function (No built-ins) ===
def selection_sort(arr):
    for i in range(len(arr)):
        min_index = i
        for j in range(i + 1, len(arr)):
            if arr[j].lower() < arr[min_index].lower():
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

sorted_male_names = selection_sort(male_names.copy())
sorted_female_names = selection_sort(female_names.copy())

# === 6. Print first 10 sorted names ===
print("\nFirst 10 Male Names (Alphabetical):")
for name in sorted_male_names[:10]:
    print("-", name)

print("\nFirst 10 Female Names (Alphabetical):")
for name in sorted_female_names[:10]:
    print("-", name)

# === 7. Binary Search Function ===
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid].lower() == target.lower():
            return mid
        elif arr[mid].lower() < target.lower():
            low = mid + 1
        else:
            high = mid - 1
    return -1

# === 8. Example Binary Search ===
print("\nBinary Search Example:")
target_name1 = "Liam"
pos = binary_search(sorted_male_names, target_name1)
if pos != -1:
    print(f"'{target_name1}' found in sorted male names at index {pos}")
else:
    print(f"'{target_name1}' not found in sorted male names")

target_name2 = "Emma"
pos = binary_search(sorted_female_names, target_name2)
if pos != -1:
    print(f"\n'{target_name2}' found in sorted female names at index {pos}")
else:
    print(f"\n'{target_name2}' not found in sorted female names")
