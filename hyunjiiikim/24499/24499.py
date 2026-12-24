import sys
input = sys.stdin.readline

n, k = map(int, input().split())
a = list(map(int, input().split()))

adj = []

for i in range(n):
    total = 0
    for j in range(k):
        index = (i + j) % n
        #(i+j)로 시작점 i에서 j칸 옆으로 이동, 원순열이므로 끝을 넘어가면 처음으로 돌려야 함. 총 5개의 파이에서 3개를 먹으려고 할 때 인덱스는 0~4까지만 있음. 시작위치(i)가 3이면 인덱스 3번, 4번, 0번을 먹어야 하므로 (i+j)%n을 해줘야 함. 
        total += a[index]
    adj.append(total)

print(max(adj))