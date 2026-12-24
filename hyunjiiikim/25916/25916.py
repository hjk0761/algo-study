import sys
input = sys.stdin.readline

n, m = map(int, input().split())
a = list(map(int, input().split()))

sum = 0
start = 0
#모든 경우가 a[i] > m를 만족하면 sum_list가 빈칸으로 종료됨. 이를 방지하기 위해 0으로 채워줌
sum_list = [0]
max_int = 0 

for i in range(n):
    if a[i] > m:
        sum = 0
        #start를 i 바로 다음 칸으로 이동
        start = i + 1
        continue
    else:
        sum += a[i]
    
    #if문 대신 while 쓰는 이유는 a[start]를 sum에서 빼도 여전히 sum > m일 수 있기 때문에 계속 반복해줘야 함    
    while sum > m and start <= i:
        sum -= a[start]
        #start에서 딱 한 칸 뒤로 이동
        start += 1
        
    if max_int < sum:
        max_int = sum
        sum_list.append(max_int)
        

print(max(sum_list))