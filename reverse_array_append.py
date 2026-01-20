arr = ['1', '4', '3', '2', '6', '5']
n = len(arr)

print(arr)

rev = []
for i in range(n - 1, -1, -1):
    rev.append(arr[i])

print(rev)
