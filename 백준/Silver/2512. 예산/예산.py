n = int(input())
request = list(map(int, input().split(" ")))
limit = int(input())

if sum(request) <= limit:
    print(max(request))
else:
    left = 1
    answer = 0
    right = max(request)
    
    while left <= right:
        mid = (left + right) // 2
        _sum = sum(min(r, mid) for r in request)
        
        if _sum > limit:
            right = mid - 1
        else:
            answer = mid
            left = mid + 1
            
    print(answer)
 