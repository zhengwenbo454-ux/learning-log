"""1. 区分：可迭代对象 vs 迭代器；iter ()、next () 作用；StopIteration 什么时候抛出；
2. 实现一个生成器函数 `gen_num(n)`，yield 1~n；
3. 写生成器表达式，等价于 `[x*2 for x in range(5)]`；
4. 用 yield from 改写：循环遍历另一个生成器并 yield 里面的值；
5. 说明生成器内存优势，以及为什么一个生成器只能遍历一次"""
lst = [1, 2, 3]
it = iter(lst)
print(next(it))  # 1
print(next(it))  # 2 
print(next(it))  # 3