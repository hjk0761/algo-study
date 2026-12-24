import sys
input = sys.stdin.readline

m, n = map(int, input().split())
arr = list(map(int, input().split()))

start = 1
end = max(arr)
answer = 0

while start <= end:
    count = 0
    mid = (start + end) // 2
    
    for i in range(n):
        count += arr[i] // mid
        
    if count >= m:
        answer = mid
        start = mid + 1
    else:
        end = mid - 1
    
print(answer)