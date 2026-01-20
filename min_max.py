# user_input = input("Enter array elements ")
# arr = list(map(int, user_input.split()))

# min_element = min(arr)
# max_element = max(arr)

# print(f"Array: {arr}")
# print(f"Output: [{min_element}, {max_element}]")
# print(f"Explanation: minimum and maximum elements of array are {min_element} and {max_element}.")

arr = [12, 5, 9, 20, 3]
n=len(arr)

min_val = arr[0]
max_val = arr[0]

for i in range(1, n):
    if arr[i] < min_val:
        min_val = arr[i]
    
    if arr[i] > max_val:
        max_val = arr[i]

print("Minimum =", min_val)
print("Maximum =", max_val)