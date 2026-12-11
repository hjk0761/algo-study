import sys
input = sys.stdin.readline

n, k = map(int, input().split())

traffic_light = []
for i in range(k):
    x, t, s = map(int, input().split())
    traffic_light.append((x, t, s))
    
#x를 기준으로 오름차순 정렬
traffic_light.sort(key=lambda item: item[0])

#현재 시간과 위치
current_sec = 0
current_place = 0

#요소들을 배열에서 꺼냈으므로 인덱스 형식으로 불러오지 않아도 됨
for x, t, s in traffic_light:
    #신호등이 있는 위치에서 현재 위치를 뺀 값을 현재 시간에 더해줌(현재 위치에서 신호등 위치로 바로 이동)
    current_sec += x - current_place
    current_place = x
    
    if current_sec < s:
        wait = s - current_sec
    else:
        cycle = 2 * t
        rem = (current_sec - s) % cycle
        if rem < t:
            wait = 0
        else:
            wait = cycle - rem
    current_sec += wait

current_sec += n - current_place

print(current_sec)
