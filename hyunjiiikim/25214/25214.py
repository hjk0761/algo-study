import sys
input = sys.stdin.readline

n = int(input())
a = list(map(int, input().split()))

max_int = 0
b = []

#n번까지 반복
for i in range(n):
    #인덱스 0번부터 i번까지(a[x]가 됨), x를 기준으로 앞, 뒤로 나누는 것
    for x in range(i + 1):
        #인덱스 x번부터 i번까지(a[y]가 됨)
        for y in range(x, i + 1):
                diff = a[y] - a[x]
                if max_int < diff:
                    max_int = diff
    b.append(max_int)

for i in range(len(a)):
    print(b[i], end=' ')