from myfunc import iseven

#홀짝 판별기
def test_iseven():
    assert True == iseven(10)
    assert False == iseven(3)
    
#평균
def test_average():
    l = [1,2,3,4,5]
    total = sum(l)
    num = len(l)
    assert total 
    
#최댓값
def test_min():
    l = [x for x in range(-100,-10)]
    assert max(l) == -11

#최솟값
def test_min():
   l= [i for i in range(-100,-10)]
   assert min() == -100     