import sys
input = sys.stdin.readline

n = int(input())
a = list(map(int, input().split()))

#Aj - Ai가 최댓값이려면 Ai가 지금까지의 수 중 가장 작은 값이어야 함.
#그러므로 Ai는 현재 맨 처음의 숫자를 기준으로 비교해서 값을 바꿔나가야 함
min_int = a[0]
max_diff = 0
b = []

for i in range(n):
    if min_int > a[i]:
        min_int = a[i]
    
    diff = a[i] - min_int
    if max_diff < diff:
        max_diff = diff
    
    b.append(max_diff)

for i in range(len(a)):
    print(b[i], end=' ') 