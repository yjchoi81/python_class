def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

def print_module_name():
    print(f"Hi My Module name is {__name__}")
    
# 함수 호출
print_module_name()

if __name__ == "__main__":
    print(add(1,3))
    print(sub(1,3))
    print(mul(1,3))
    print(div(1,3))
