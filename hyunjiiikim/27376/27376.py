import sys
input = sys.stdin.readline

n, k = map(int, input().split())
light = []
for i in range(k):
    x, t, s = list(map(int, input().split()))
    light.append((x, t, s))

#수직선이니까 좌표 순서대로 오름차순 정렬
light.sort(key=lambda item:item[0])
    
cur_time = 0
cur_place = 0
wait_time = 0
states = ["green", "red"]

#배열에서 x, t, s 꺼내주기
for x, t, s in light:
    #현재 시간, 위치를 첫 신호등 있는 곳까지 이동
    cur_time += x - cur_place
    cur_place = x
    
    #만약 s보다 현재 시간이 작으면 현재 시간을 s로 이동해서 신호등 빨->초로 동작하도록
    if cur_time < s:
        cur_time = s
    
    #t초마다 신호등 인덱스가 바뀜
    switch = (cur_time - s) // t
    index = switch % 2
    
    #신호등이 빨간불일 때 얼마나 빨간불이었고, 남은 대기 시간은 얼마인지 계산
    if states[index] == "red":
        pass_time = (cur_time - s) % t
        wait_time = t - pass_time
        cur_time += wait_time

#마지막 신호등에서 길의 끝까지 남은 거리 더해주기            
cur_time += n - cur_place

print(cur_time)