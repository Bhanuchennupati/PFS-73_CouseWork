Python 3.10.5 (tags/v3.10.5:f377153, Jun  6 2022, 16:14:13) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#type converstion
#int into all data types
int a=10
SyntaxError: invalid syntax
a=10
a
10
int(a)
10
complex(a)
(10+0j)
str(a)
'10'
list(a)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    list(a)
TypeError: 'int' object is not iterable
tuple(a)
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    tuple(a)
TypeError: 'int' object is not iterable
set(a)
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    set(a)
TypeError: 'int' object is not iterable
bool(a)
True
float(a)
10.0
#float into all data types
b=10.0
b
10.0
int(b)
10
complex(b)
(10+0j)
str(b)
'10.0'
list(b)
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    list(b)
TypeError: 'float' object is not iterable
tuple(b)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    tuple(b)
TypeError: 'float' object is not iterable
set(b)
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    set(b)
TypeError: 'float' object is not iterable
dict(b)
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    dict(b)
TypeError: 'float' object is not iterable
bool(b)
True
#complex into all datatypes
c=10+oj
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    c=10+oj
NameError: name 'oj' is not defined
c=10+0j
c
(10+0j)
int(c)
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    int(c)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
float(c)
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    float(c)
TypeError: float() argument must be a string or a real number, not 'complex'
set(c)
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    set(c)
TypeError: 'complex' object is not iterable
list(c)
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    list(c)
TypeError: 'complex' object is not iterable
str(c)
'(10+0j)'
dict(c)
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    dict(c)
TypeError: 'complex' object is not iterable
tuple(c)
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    tuple(c)
TypeError: 'complex' object is not iterable
bool(c)
True
#string into all datatypes
d='123'
e='codegnan'
int(d)
123
float(d)
123.0
complex(d)
(123+0j)
str(d)
'123'
list(d)
['1', '2', '3']
set(d)
{'2', '1', '3'}
tuple(d)
('1', '2', '3')
dict(d)
Traceback (most recent call last):
  File "<pyshell#46>", line 1, in <module>
    dict(d)
ValueError: dictionary update sequence element #0 has length 1; 2 is required
bool(d)
True
int(e)
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    int(e)
ValueError: invalid literal for int() with base 10: 'codegnan'
float(e)
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    float(e)
ValueError: could not convert string to float: 'codegnan'
complex(e)
Traceback (most recent call last):
  File "<pyshell#50>", line 1, in <module>
    complex(e)
ValueError: complex() arg is a malformed string
str(e)
'codegnan'
list(e)
['c', 'o', 'd', 'e', 'g', 'n', 'a', 'n']
tuple(e)
('c', 'o', 'd', 'e', 'g', 'n', 'a', 'n')
set(e)
{'g', 'a', 'e', 'n', 'c', 'o', 'd'}
dict(e)
Traceback (most recent call last):
  File "<pyshell#55>", line 1, in <module>
    dict(e)
ValueError: dictionary update sequence element #0 has length 1; 2 is required
bool(e)
True
#list into all datatypes
f=[1,2,3,4,5]
g=[a,b,c,d]
int(f)
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    int(f)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'
int(g)
Traceback (most recent call last):
  File "<pyshell#61>", line 1, in <module>
    int(g)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'
float(f)
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    float(f)
TypeError: float() argument must be a string or a real number, not 'list'
float(g)
Traceback (most recent call last):
  File "<pyshell#63>", line 1, in <module>
    float(g)
TypeError: float() argument must be a string or a real number, not 'list'
complex(f)
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    complex(f)
TypeError: complex() first argument must be a string or a number, not 'list'
complex(g)
Traceback (most recent call last):
  File "<pyshell#65>", line 1, in <module>
    complex(g)
TypeError: complex() first argument must be a string or a number, not 'list'
str(f)
'[1, 2, 3, 4, 5]'
str(g)
"[10, 10.0, (10+0j), '123']"
"[10, 10.0, (10+0j), '123']"
"[10, 10.0, (10+0j), '123']"
tuple(f)
(1, 2, 3, 4, 5)
tuple(g)
(10, 10.0, (10+0j), '123')
set(f)
{1, 2, 3, 4, 5}
set(g)
{'123', 10}
dict(f)
Traceback (most recent call last):
  File "<pyshell#73>", line 1, in <module>
    dict(f)
TypeError: cannot convert dictionary update sequence element #0 to a sequence
bool(e)
True
#tuple into  all datatypes
h=(10,20,30)
int(h)
Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    int(h)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'tuple'
float(h)
Traceback (most recent call last):
  File "<pyshell#78>", line 1, in <module>
    float(h)
TypeError: float() argument must be a string or a real number, not 'tuple'
complex(h)
Traceback (most recent call last):
  File "<pyshell#79>", line 1, in <module>
    complex(h)
TypeError: complex() first argument must be a string or a number, not 'tuple'
list(h)
[10, 20, 30]
set(h)
{10, 20, 30}
dict(h)
Traceback (most recent call last):
  File "<pyshell#82>", line 1, in <module>
    dict(h)
TypeError: cannot convert dictionary update sequence element #0 to a sequence
str(h)
'(10, 20, 30)'
bool(h)
True
i={1,2,4}
int(i)
Traceback (most recent call last):
  File "<pyshell#86>", line 1, in <module>
    int(i)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'set'
float(i)
Traceback (most recent call last):
  File "<pyshell#87>", line 1, in <module>
    float(i)
TypeError: float() argument must be a string or a real number, not 'set'
complex(i)
Traceback (most recent call last):
  File "<pyshell#88>", line 1, in <module>
    complex(i)
TypeError: complex() first argument must be a string or a number, not 'set'
list(i)
[1, 2, 4]
tuple(i)
(1, 2, 4)
dict(i)
Traceback (most recent call last):
  File "<pyshell#91>", line 1, in <module>
    dict(i)
TypeError: cannot convert dictionary update sequence element #0 to a sequence
bool(i)
True
#dictionary
j={"a":1,"b":2,"c":3}
int(j)
Traceback (most recent call last):
  File "<pyshell#95>", line 1, in <module>
    int(j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'dict'
complex(j)
Traceback (most recent call last):
  File "<pyshell#96>", line 1, in <module>
    complex(j)
TypeError: complex() first argument must be a string or a number, not 'dict'
float(j)
Traceback (most recent call last):
  File "<pyshell#97>", line 1, in <module>
    float(j)
TypeError: float() argument must be a string or a real number, not 'dict'
list(j)
['a', 'b', 'c']
set(j)
{'a', 'b', 'c'}
tuple(j)
('a', 'b', 'c')
bool(j)
True
#boolean into all datatypes
k=1
l= bool(1)
int(l)
1
float(l)
1.0
complex(l)
(1+0j)
se