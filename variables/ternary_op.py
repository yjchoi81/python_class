age = int(input("Age: "))

if age >= 19:
    status = "Adult"
else:
    status = "Minor"
    
status = "Adult" if age >=19 else "Minor" 
print(status)   

num = int(input("숫자를 입력하세요: "))

even = "짝수" if num % 2 == 0 else "홀수"
print(even)