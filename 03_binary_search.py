

def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
            
    return -1


data = [10, 20, 30, 40, 50, 60, 70, 80, 90]
target_value = 70

print(f"Searching for {target_value} in {data}...")
result = binary_search(data, target_value)

if result != -1:
    print(f"Result: Element found at index {result}")
else:
    print("Result: Element not found")