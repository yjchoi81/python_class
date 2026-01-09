animals = [
    """
    (\\_/)
    ( o_o)
     />
     """
     ,
    """
    ^(oo)^
    (_____)
    """
    ,
    """
    /\\_/\\
    ( o_o )
     |   |
    """
]

user_input =  int(input("숫자를 입력하세요(0, 1, 2 중 하나만): "))

if user_input == 0:
    print(animals[0])
    
elif user_input == 1:
    print(animals[1])
    
elif user_input == 2:
    print(animals[2])
    
else :
    print("Invalid Value")
    
print(f"ami")    