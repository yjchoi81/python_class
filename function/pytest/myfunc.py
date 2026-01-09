def iseven(num):
    if num%2 == 0:
        return True
    else:
        return False

def average(value):
    value_list = []
    value_list.append(value)
    total = sum(value_list)
    num = len(value_list)
    result = total/num
    return f"{result:.2f}"
    
