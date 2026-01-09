def count_upto(val):
    num = 1
    while num <= val:
        #Generator 반환
        yield num
        num += 1
        
r = count_upto(10)
print(next(r))
print(next(r))
print(list(r))