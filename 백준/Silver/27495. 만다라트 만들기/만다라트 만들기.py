map = [[0] * 9 for _ in range(9)]

cnt = 0

fin = ""

for x in range(9):
    tmp = input().split()
    
    if(x%3==0):
        cnt=0
    
    line_num = 0
    if(x<3):
        line_num = 0
    elif(x<6):
        line_num = 3
    else:
        line_num = 6
        
    if(x == 4):
        fin = tmp[4]
        
    if(x % 3 == 1):
        map[line_num][0] = tmp[1]
        map[line_num+1][0] = tmp[4]
        map[line_num+2][0] = tmp[7]
               
        map[line_num][cnt] = tmp[0]
        map[line_num+1][cnt] = tmp[3]
        map[line_num+2][cnt] = tmp[6]
            
        map[line_num][cnt + 4] = tmp[2]
        map[line_num+1][cnt + 4] = tmp[5]
        map[line_num+2][cnt + 4] = tmp[8]
        
    else:
        for i in range(3):
            map[line_num][cnt + i + 1] = tmp[i]
            map[line_num+1][cnt + i + 1] = tmp[3+i]
            map[line_num+2][cnt + i + 1] = tmp[6+i]
            
        cnt+=4

map.sort()
for i in range(9):
    map[i][1:] = sorted(map[i][1:])

idx = 1
for i in range(9):
    if(map[i][0] == fin):
        continue
    print(f'#{idx}. {map[i][0]}')
    for x in range(1,9):
        print(f'#{idx}-{x}. {map[i][x]}')
    idx += 1
