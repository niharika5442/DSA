user_input = input("Enter array elements : ")
arr = list(map(int, user_input.split()))
n = len(arr)

print( arr)

for i in range(n // 2):
    arr[i], arr[n - 1 - i] = arr[n - 1 - i], arr[i]

print( arr)
