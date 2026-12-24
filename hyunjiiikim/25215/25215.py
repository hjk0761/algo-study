import sys
input = sys.stdin.readline

goal = input().strip()

off = 0
on = 1

for i in goal:
    if i.islower():
        goal_off = min(off + 1, on + 2)
        goal_on = min(off + 2, on + 2)
    else:
        goal_off = min(off + 2, on + 2)
        goal_on = min(off + 2, on + 1)
    #for문 끝나기 전에 off, on 갱신해줘야 for문을 나와도 처음 값이 아닌 계산한 값이 저장됨
    off, on = goal_off, goal_on

print(min(off, on))

#목표 i가 소문자일 때
#- i를 입력한 후 다이아 off가 목표(goal_off) >> min(off + 1, on + 2)
#    현재 다이아가 off일 때 목표 i가 소문자이므로 텍스트 입력 버튼 1번, off 유지
#    현재 다이아가 on일 때 목표 i가 소문자이므로 텍스트 입력 버튼 1번, on -> off 변경 1번
#- i를 입력한 후 다이아 on이 목표(goal_on) >> min(off + 2, on + 2)
#    현재 다이아가 off일 때 목표 i가 소문자이므로 텍스트 입력 버튼 1번, off->on 변경 1번
#    현재 다이아가 on일 때 목표 i가 소문자이므로 텍스트 입력 버튼 1번, 별 버튼 1번
    
#목표 i가 대문자일 때
#- i를 입력한 후 다이아 off가 목표(goal_off) >> min(off + 2, on + 2)
#    현재 다이아가 off일 때 목표 i가 대문자이므로 텍스트 입력 버튼 1번, 별 버튼 1번
#    현재 다이아가 on일 때 목표 i가 대문자이므로 텍스트 입력 버튼 1번, on->off 변경 1번
#- i를 입력한 후 다이아 on이 목표(goal_on) >> min(off + 2, on + 1)
#    현재 다이아가 off일 때 목표 i가 대문자이므로 off->on 변경 1번, 텍스트 입력 버튼 1번
#    현재 다이아가 on일 때 목표 i가 대문자이므로 텍스트 입력 버튼 1번