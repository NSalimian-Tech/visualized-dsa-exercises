
def search_pair(arr, target_sum):
    left = 0
    right = len(arr) - 1
    
    while(left < right):
        current_sum = arr[left] + arr[right]
        if current_sum == target_sum:
            return [left, right]    

        if target_sum > current_sum:
            left += 1 
        else:
            right -= 1 
            
    return [-1, -1]

my_numbers = [1, 2, 3, 4, 6]
my_target = 6
result = search_pair(my_numbers, my_target)

print("--- Two Pointers Result ---")
print(f"Input Array: {my_numbers}")
print(f"Target Sum: {my_target}")
print(f"Indices found: {result}")