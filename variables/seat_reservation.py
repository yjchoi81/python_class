#quize - 좌석예약 시스템
#4*3 인 좌석으로 극장을 만든다. 
# 사용자로 부터 row와 /col 을 입력 받는다. 
# 이미 좌석된 자리라면 "이미 예약된 좌석입니다. "
# 아니면 row/col  예약됨 으로 표시"[x]"하고 
# 예약 되었습니다. 출력
# 'q'를 입력받을 때까지 좌석예약
# 매번 예약 성공/실패 마다 좌석 현황을 표시 


row = 4
col = 3
reserved_seat = [["[ ]"for _ in range(col)] for _ in range(row)]
while True:
    seat = input("좌석의 행과 열을 입력하세요(row/col): ")
    if seat == 'q':
        break
    try: 
        user_seat = seat.split('/') 
        user_row = int(user_seat[0]) 
        user_col = int(user_seat[1] ) 
        
        if reserved_seat[user_row][user_col] == '[x]':
            print("이미 예약된 자석입니다") 
        else:
            reserved_seat[user_row][user_col] = '[x]'
            print("예약 되었습니다.")
            
    except ValueError:
        print("Invalid Value")
        continue

    for r in range(row)  :
        for c in range(col):
            print(reserved_seat[r][c], end = "")
        print()