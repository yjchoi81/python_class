items = ['apple', 'banana', 'milk', 'bread', 'egg', 'cheese']
choice = []
while True :
    
    user_needs = input("0 - apple, 1 - banana, 2 - milk, 3 - bread, 4 - egg, 5 - chees: ") 
    if user_needs == "q":
       break 
    try: 
        choice.append(items[int(user_needs)])
    except IndexError:
        pass

    
print(choice)