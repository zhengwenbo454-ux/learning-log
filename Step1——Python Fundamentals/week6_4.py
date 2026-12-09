lst = [1, 2, 3]
it = iter(lst)
print(next(it))  # 1
print(next(it))  # 2 
print(next(it))  # 3

 
def gen_numbers(n):
     for i in range(n):
         yield i

g = gen_numbers(3)
for val in g:
    print(val)  # 0, 1, 2