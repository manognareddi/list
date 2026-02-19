Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a=4
b=5
print(a*b)
20
c=a*b
print("the product is {}".format(c))
the product is 20
print("the product is {c}")
the product is {c}
print("the product is {}".format(a*b))
the product is 20
print(f"the product is {a*b}")
the product is 20
print(f"the product is {c}")
the product is 20
#list[]
a=[3,4.5,"python",6+9j,True,False]
print(a)
[3, 4.5, 'python', (6+9j), True, False]
type(a)
<class 'list'>
b=6
type(b)
<class 'int'>
c=[6]
type(c)
<class 'list'>
a=["pytho","java","c"]
a.append("c++")
a
['pytho', 'java', 'c', 'c++']
a.append("ml","al")
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    a.append("ml","al")
TypeError: list.append() takes exactly one argument (2 given)
a.append(["ml","al"])
a
['pytho', 'java', 'c', 'c++', ['ml', 'al']]
#extend()
a.extend("html","css")
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    a.extend("html","css")
TypeError: list.extend() takes exactly one argument (2 given)
a.extend(["html","css"])
a
['pytho', 'java', 'c', 'c++', ['ml', 'al'], 'html', 'css']
#inset()
a=["apple","banana","berry"]
ainset(1,"kiwi")
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    ainset(1,"kiwi")
NameError: name 'ainset' is not defined
a.inset(1,"kiwi")
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    a.inset(1,"kiwi")
AttributeError: 'list' object has no attribute 'inset'. Did you mean: 'insert'?
#insert()
a=["apple","banana","ore"]
a
['apple', 'banana', 'ore']
a.insert(1,"kiwi")
a
['apple', 'kiwi', 'banana', 'ore']
a=["black","red","white","pink"]
a.index("white")
2
a.copy()
['black', 'red', 'white', 'pink']
b=a.copy()
b
['black', 'red', 'white', 'pink']
a
['black', 'red', 'white', 'pink']
a=["briyani","icecream","chocolate"]
a.sort()
a
['briyani', 'chocolate', 'icecream']
b=[6,3,6,9,1,5,8,6,4,10,45,23,50,]
b.sort()
b
[1, 3, 4, 5, 6, 6, 6, 8, 9, 10, 23, 45, 50]
a=["manogna","sravani","nagamani"]
a.sort()
a
['manogna', 'nagamani', 'sravani']
b=[-4,-12,-5,-8,-45,-23,-1,-3]
b.sort()
b
[-45, -23, -12, -8, -5, -4, -3, -1]
a=["python","java","c","c++"]
a.reverse()
a
['c++', 'c', 'java', 'python']
#pop
#pop()
a=["html","css","js"]
a.pop()
'js'
a
['html', 'css']
a
['html', 'css']
a.pop()
'css'
a.
SyntaxError: invalid syntax
a.pop()
'html'
a
[]
a.pop(1)
Traceback (most recent call last):
  File "<pyshell#69>", line 1, in <module>
    a.pop(1)
IndexError: pop from empty list
a["html","css","js"]
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    a["html","css","js"]
TypeError: list indices must be integers or slices, not tuple
KeyboardInterrupt
a=["java","html"]
a.pop(1)
'html'
a=["html","css"]
a.remove()
Traceback (most recent call last):
  File "<pyshell#74>", line 1, in <module>
    a.remove()
TypeError: list.remove() takes exactly one argument (0 given)
>>> a.remove("html")
>>> a
['css']
>>> #len()
>>> a="code"
>>> len(a)
4
>>> b=["code"]
>>> len(b)
1
>>> #count()
>>> a=["sun","moon","star","sky"]
>>> a.count("moon")
1
>>> a=["sun","sun"]
>>> a.count("sun")
2
>>> a=["1","34"]
>>> a.count("34")
1
>>> a=["water","drink"]
>>> a.clear()
>>> a
[]
>>> b=[]
>>> b.append("end")
>>> a
[]
>>> b
['end']
>>> 
