users = {"bob" :"1234",
         "alice": "1111"
         
         
         }

user_id = input("사용자: ")
if user_id not in users:
    print("사용자가 없습니다")

else :
    user_passwd = input("비번: ")
    if users[user_id] == user_passwd:
        print("로그인 성공")
    else:
        print("비번이 틀렸습니다.")
        
 