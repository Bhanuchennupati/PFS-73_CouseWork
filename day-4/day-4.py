Python 3.10.5 (tags/v3.10.5:f377153, Jun  6 2022, 16:14:13) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#str list tuple set dict
#membership operator:in & not in
s='python programming'
python in s
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    python in s
NameError: name 'python' is not defined
'python' in s
True
'm' in s
True
'z' in s
False
'y' is  not in s
SyntaxError: invalid syntax
'y' not in s
False
l=[1,2,3,4]
1 in l
True
2 in l
True
5 in 1
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    5 in 1
TypeError: argument of type 'int' is not iterable
5 not in l
True
t=(10,20,30,40)
10 in t
True
40 in t
True
50 not in t
True
d={1:10,2:20,3:30}
1 in d
True
10 in d
False
#  In dictionary  only key:value pair only the key is taken
# IDENTITY OPERATOR
l=[1,2,3,4,5]
m=[1,2,3,4,5]
l==m
True
l is m
False
#It's false here because the identity operator checks id not the variable
id(l)
1899147172032
id(n)
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    id(n)
NameError: name 'n' is not defined
id(m)
1899178964032
n=l
n=[1,2,3,4,5]
l is n
False
False
False
l=n
n
[1, 2, 3, 4, 5]
l is n
True
id(l)
1899176562496
id(n)
1899176562496
n.append(10)
n
[1, 2, 3, 4, 5, 10]
#when we make changes in n it also changed in  the l
l
[1, 2, 3, 4, 5, 10]
