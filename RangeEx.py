print(range(11))  # Output: range(0, 10)
print(type(range(11)))  # Output: <class 'range'>
print(list(range(11)))  # Output: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(range(5, 15))  # Output: range(5, 15)print(type(range(5, 15)))  # Output: <class 'range'>
print(list(range(5, 15)))  # Output: [5, 6, 7, 8, 9, 10, 11, 12, 13, 14]print(range(2, 20, 3))  # Output: range(2,  20, 3)
print(type(range(2, 20, 3)))  # Output: <class 'range'>
print(list(range(2, 20, 3)))  # Output: [2, 5, 8, 11, 14, 17]
print(range(10, 0, -1))  # Output: range(10, 0, -1)
print(type(range(10, 0, -1)))  # Output: <class 'range'>
print(list(range(10, 0, -1)))  # Output: [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]print(range(-5, 6))  # Output: range(-5, 6)
print(type(range(-5, 6)))  # Output: <class 'range'>
print(list(range(-5, 6)))  # Output: [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]
print(range(0))  # Output: range(0, 0)
print(type(range(0)))  # Output: <class 'range'>    
print(list(range(0)))  # Output: []
print(range(1, 1))  # Output: range(1, 1)
print(type(range(1, 1)))  # Output: <class 'range'>
print(list(range(1, 1)))  # Output: []print(range(10, 0))  # Output: range(10, 0)
print(type(range(10, 0)))  # Output: <class 'range'>
print(list(range(10, 0)))  # Output: []
print(range(0, 10, -1))  # Output: range(0, 10, -1)
print(type(range(0, 10, -1)))  # Output: <class 'range'>
print(list(range(0, 10, -1)))  # Output: []print(range(5, 15, -2))  # Output: range(5, 15, -2)
print(type(range(5, 15, -2)))  # Output: <class 'range'>
print(list(range(5, 15, -2)))  # Output: []print(range(-1, -10, -1))  # Output: range(-1, -10, -1)
print(type(range(-1, -10, -1)))  # Output: <class 'range'>
print(list(range(-1, -10, -1)))  # Output: [-1, -2, -3, -4, -5, -6, -7, -8, -9]
print(range(0, 20, 5))  # Output: range(0, 20, 5)
print(type(range(0, 20, 5)))  # Output: <class 'range'>
print(list(range(0, 20, 5)))  # Output: [0, 5, 10, 15]
print(range(20, 0, -5))  # Output: range(20, 0, -5)
print(type(range(20, 0, -5)))  # Output: <class 'range'>
print(list(range(20, 0, -5)))  # Output: [20, 15, 10, 5]
print(range(1, 10, 2))  # Output: range(1, 10, 2)
print(type(range(1, 10, 2)))  # Output: <class 'range'>
print(list(range(1, 10, 2)))  # Output: [1, 3, 5, 7, 9]print(range(10, 1, -2))  # Output: range(10, 1, -2)
print(type(range(10, 1, -2)))  # Output: <class 'range'>
print(list(range(10, 1, -2)))  # Output: [10, 8, 6, 4, 2]print(range(-10, -1, 2))  # Output: range(-10, -1, 2)
print(type(range(-10, -1, 2)))  # Output: <class 'range'>
print(list(range(-10, -1, 2)))  # Output: [-10, -8, -6, -4, -2]print(range(-1, -10, -2))  # Output: range(-1, -10, -2)
print(type(range(-1, -10, -2)))  # Output: <class 'range'>
seq=range(10)
var=range(1,10)
print(seq)
print(var)
print(seq[1])
print(var[1])
var2=range(11,15)
print(var2)
print(var2[2])
print(var2[-1])
print(var2[-2])
print(len(var2))  # Output: 4
print(len(seq))  # Output: 10
print(len(var))  # Output: 9

print(var2.start)  # Output: 11
print(var2.stop)  # Output: 15
print(var2.step)  # Output: 1 
print(seq.start)  # Output: 0
print(seq.stop)  # Output: 10  
print(seq.step)  # Output: 1        
print(var.start)  # Output: 1
print(var.stop)  # Output: 10  
print(var.step)  # Output: 1
print(range(0, 30, 10))  # Output: range(0, 30, 10)
print(list(range(0, 30, 10)))  # Output: [0, 10, 20]
print(range(5, 50, 5))  # Output: range(5, 50, 5)
print(list(range(5, 50, 5)))  # Output: [5, 10, 15, 20, 25, 30, 35, 40, 45]
print(range(100, 0, -20))  # Output: range(100, 0, -20)
print(list(range(100, 0, -20)))  # Output: [100, 80, 60, 40, 20]
print(range(-20, -100, -20))  # Output: range(-20, -100, -20)