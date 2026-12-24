import sys
input = sys.stdin.readline

n, p = map(int, input().split())
w, l, g = map(int, input().split())
score = 0

name_spell = set()
for i in range(p):
    name, spell = map(str, input().split())
    name_spell.add((name, spell))
    
for i in range(n):
    player = input().strip()
    
    if (player, "W") in name_spell:
        score += w
    else:
        score -= l
    
    if score < 0:
        score = 0
        
    if score >= g:
        break

if score >= g:
    print("I AM NOT IRONMAN!!")
else:
    print("I AM IRONMAN!!")