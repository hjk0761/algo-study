import sys
input = sys.stdin.readline

n, k = map(int, input().split())
a = list(map(int, input().split()))

#원순열이라 인덱스에 %n 해줘야 함
#시작위치 0에서 k개의 파이를 먹을 때 각 k의 a의 합
cur_sum = 0
for i in range(k):
    cur_sum += a[i % n]
    
#cur_sum에서 시작위치 i를 1부터 n-1까지 1씩 증가시킬 때 맨 앞 파이의 a값을 빼고, 맨 뒤 파이의 a값을 추가    
adj = [cur_sum]

for i in range(1, n):
    out_index = (i - 1) % n
    in_index = (i + k - 1) % n
    cur_sum = cur_sum - a[out_index] + a[in_index]
    adj.append(cur_sum)

print(max(adj))

#이중for문(브루트포스)으로 O(N^2) 시간이 걸리는 문제를 슬라이딩 윈도우로 O(N) 시간으로 단축
#문자열이나 배열에서 연속된 요소들을 확인하고, 특정 조건을 만족하는 부분집합을 찾는 데 사용됨(구간 합)
#최대/최소값 탐색이나 부분 배열/문자열의 합, 곱 계산에 사용