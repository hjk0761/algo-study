import sys
input = sys.stdin.readline

n, m = map(int, input().split())
A = [list(input().strip()) for _ in range(n)]
B = [list(input().strip()) for _ in range(n)]

#구역 번호 표기할 2차원 배열
group = [[0] * m for _ in range(n)]

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

#구역 번호 기준
index = 1

def dfs(x, y, index):
    group[x][y] = index
        
    for i in range(4):
        nx = x + dx[i]
        ny = y + dy[i]
        
        if nx < 0 or ny < 0 or nx >= n or ny >= m:
            continue
        if A[nx][ny] == A[x][y] and group[nx][ny] == 0:
            dfs(nx, ny, index)
             
for i in range(n):
    for j in range(m):
        if group[i][j] == 0:
            dfs(i, j, index)
            index += 1
            
#A의 그룹 번호별로 B에서 색상이 하나씩 존재하는지 확인
#{group_num: B의 color} 딕셔너리, 해당 그룹 번호에 어떤 색을 가져야 하는지 저장하는 딕셔너리
color_B = {}
possible = True

for i in range(n):
    for j in range(m):
        group_num = group[i][j]
        color = B[i][j]
        
        #만약 해당 그룹 번호가 딕셔너리에 존재하지 않는다면, 새로 정보를 저장함(이 그룹 번호엔 이 색을 가진다)
        if group_num not in color_B:
            color_B[group_num] = color
        #만약 해당 그룹 번호가 딕셔너리에 존재하는데 색상이 맞지 않는다면 NO 출력
        elif color_B[group_num] != color:
            possible = False
            break

if possible == False:
    print("NO")
else:
    print("YES")

