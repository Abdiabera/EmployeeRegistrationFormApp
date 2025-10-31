from sympy import elliptic_f

def bfs_arr( target):
    arr = {1,3,4,5,5,6,7,78,8,8,9,9}
    "we have to define our search bound"
    left,right = 0, len(arr)-1
    while left <= right:
        "we calculating the middle index"
        mid  = left + (right - left) // 2
        " if the middle is target, return its index"
        if arr[mid] == target:
            return mid
        "iff target is greater than middle index search to the half the right"
        elif arr[mid] < target:
        left = mid + 1
    "iff target is greater than middle index search to the half the right"
    else:
     right = mid - 1
     "return 1 if target is not found "
     return -1
    "now we gonna run to see the result"

    result = bfs_arr(arr, target)
    if result != -1 :
        print(f"alternative found at {target}")
    else:
        print("not found")

















