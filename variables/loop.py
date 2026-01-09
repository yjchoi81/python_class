l = []
for i in range(0, 10, 2):
    l.append(i)
r = l
r.append(10)
print(l)

#Comprehension
l2 = [i for i in range(0, 10, 2)]
print(l2)



#두개의 for loop을 이용해서 4*3  2차원 배열(행렬)을 만들고 
#1부터 1씩 증가하도록 초기화 하세요
row = 4
col = 3

matrix = []
for r in range(row) : 
    row_list = []
    for c in range(col):
        row_list.append(r * col + c)
    matrix.append(row_list)
            
print(matrix)     

# 2차원 베열의 comprehention version

matrix2 = [[r*col + c for c in range(col)] for r in range(row)]  
print(matrix2)                              
