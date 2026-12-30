# ***# PYTHON NOTES – BITWISE, MEMBERSHIP AND IDENTITY OPERATORS***



==================================================

## ***1. BITWISE OPERATORS***

==================================================



DEFINITION:

\- Bitwise operators perform operations on integer values at the binary (bit) level.

\- They work on individual bits (0 and 1).

\- Python converts integers into binary representation internally to perform these operations.

\- Bitwise operators return integer results.



BINARY NUMBER SYSTEM:

\- Binary numbers contain only two digits: 0 and 1.

\- Each digit is called a bit.



Example:

a = 10

b = 5



print(bin(a))

print(bin(b))



Output:

0b1010

0b101



Here:

10 = 1010

5  = 0101 (when aligned to 4 bits)



TYPES OF BITWISE OPERATORS:



There are 6 main bitwise operators in Python.



1\. \&  - Bitwise AND

2\. |  - Bitwise OR

3\. ^  - Bitwise XOR

4\. \~  - Bitwise NOT

5\. << - Left Shift

6\. >> - Right Shift





1\. BITWISE AND (\&):



DEFINITION:

\- Returns 1 only when both bits are 1.

\- Returns 0 in all other cases.



TRUTH TABLE:



A   B   A \& B

0   0     0

0   1     0

1   0     0

1   1     1



EXAMPLE:



a = 10

b = 5



print(a \& b)



BINARY CALCULATION:



&#x20; 1010

\& 0101

\------

&#x20; 0000



OUTPUT:

0





2\. BITWISE OR (|):



DEFINITION:

\- Returns 1 if at least one bit is 1.

\- Returns 0 only when both bits are 0.



TRUTH TABLE:



A   B   A | B

0   0     0

0   1     1

1   0     1

1   1     1



EXAMPLE:



a = 10

b = 5



print(a | b)



BINARY CALCULATION:



&#x20; 1010

| 0101

\------

&#x20; 1111



OUTPUT:

15





3\. BITWISE XOR (^):



DEFINITION:

\- XOR stands for Exclusive OR.

\- Returns 1 when both bits are different.

\- Returns 0 when both bits are the same.



TRUTH TABLE:



A   B   A ^ B

0   0     0

0   1     1

1   0     1

1   1     0



EXAMPLE:



a = 10

b = 5



print(a ^ b)



BINARY CALCULATION:



&#x20; 1010

^ 0101

\------

&#x20; 1111



OUTPUT:

15





4\. BITWISE NOT (\~):



DEFINITION:

\- Inverts the bits of an integer.

\- Changes 1 into 0 and 0 into 1.

\- In Python, the result is calculated using the formula:



FORMULA:

\~x = -(x + 1)



EXAMPLE:



a = 10

print(\~a)



CALCULATION:

\~10 = -(10 + 1)

&#x20;   = -11



OUTPUT:

\-11





5\. LEFT SHIFT (<<):



DEFINITION:

\- Shifts the bits towards the left.

\- Adds zeros on the right side.

\- Each left shift by one position multiplies a positive integer by 2.



EXAMPLE:



a = 10



print(a << 1)

print(a << 2)



BINARY CALCULATION:



10 = 1010



1010 << 1 = 10100 = 20

1010 << 2 = 101000 = 40



OUTPUT:

20

40





6\. RIGHT SHIFT (>>):



DEFINITION:

\- Shifts the bits towards the right.

\- Removes the bits from the right side.

\- For positive integers, each right shift by one position divides the number by 2 and rounds down.



EXAMPLE:



a = 10



print(a >> 1)

print(a >> 2)



BINARY CALCULATION:



10 = 1010



1010 >> 1 = 0101 = 5

1010 >> 2 = 0010 = 2



OUTPUT:

5

2





BITWISE OPERATORS SUMMARY:



Operator    Name          Example       Output

\&           AND           10 \& 5          0

|           OR            10 | 5         15

^           XOR           10 ^ 5         15

\~           NOT           \~10           -11

<<          Left Shift    10 << 1        20

>>          Right Shift   10 >> 1         5





IMPORTANT POINTS:

\- Bitwise operators work on integer values.

\- They operate on binary bits.

\- AND returns 1 when both bits are 1.

\- OR returns 1 when at least one bit is 1.

\- XOR returns 1 when bits are different.

\- NOT inverts the bits.

\- Left shift moves bits towards the left.

\- Right shift moves bits towards the right.





==================================================

## ***2. MEMBERSHIP OPERATORS***

==================================================



DEFINITION:

\- Membership operators are used to check whether an element is present in a sequence or collection.

\- They return Boolean values: True or False.

\- They are commonly used with strings, lists, tuples, sets and dictionaries.



TYPES OF MEMBERSHIP OPERATORS:



There are 2 membership operators in Python.



1\. in

2\. not in





1\. IN OPERATOR:



DEFINITION:

\- Checks whether an element is present in a sequence or collection.

\- Returns True if the element is found.

\- Returns False if the element is not found.



SYNTAX:

element in collection



EXAMPLE 1: LIST



a = \[10, 20, 30, 40]



print(20 in a)

print(50 in a)



OUTPUT:

True

False



EXAMPLE 2: STRING



a = "Python"



print('P' in a)

print('z' in a)

print('th' in a)



OUTPUT:

True

False

True



IMPORTANT:

\- String membership is case-sensitive.

\- 'P' and 'p' are different characters.

\- It can also check whether a substring exists in a string.



EXAMPLE 3: TUPLE



a = (10, 20, 30)



print(10 in a)

print(50 in a)



OUTPUT:

True

False





2\. NOT IN OPERATOR:



DEFINITION:

\- Checks whether an element is absent from a sequence or collection.

\- Returns True if the element is not found.

\- Returns False if the element is found.



SYNTAX:

element not in collection



EXAMPLE:



a = \[10, 20, 30, 40]



print(50 not in a)

print(20 not in a)



OUTPUT:

True

False





MEMBERSHIP OPERATORS WITH DICTIONARY:



IMPORTANT CONCEPT:

\- By default, membership operators check dictionary keys, not values.

\- To check values, use the values() method.



EXAMPLE:



student = {

&#x20;   "name": "Arun",

&#x20;   "age": 22,

&#x20;   "marks": 90

}



print("name" in student)

print("Arun" in student)

print("Arun" in student.values())



OUTPUT:

True

False

True



EXPLANATION:

"name" is present as a key.

"Arun" is not a key.

"Arun" is present as a value.



MEMBERSHIP OPERATORS SUMMARY:



Operator     Description

in           Checks whether an element exists.

not in       Checks whether an element does not exist.



IMPORTANT POINTS:

\- Membership operators return True or False.

\- They are used with strings, lists, tuples, sets and dictionaries.

\- Dictionary membership checks keys by default.

\- Use values() to check dictionary values.

\- String membership is case-sensitive.





==================================================

## ***3. IDENTITY OPERATORS***

==================================================



DEFINITION:

\- Identity operators are used to check whether two variables refer to the same object in memory.

\- They return Boolean values: True or False.

\- They check object identity, not just equality of values.



TYPES OF IDENTITY OPERATORS:



There are 2 identity operators in Python.



1\. is

2\. is not





1\. IS OPERATOR:



DEFINITION:

\- Checks whether two variables refer to the same object.

\- Returns True if both variables refer to the same object.

\- Otherwise returns False.



SYNTAX:

variable1 is variable2



EXAMPLE:



a = \[10, 20, 30]

b = a



print(a is b)



OUTPUT:

True



EXPLANATION:

\- Both a and b refer to the same list object.

\- Therefore, the result is True.





2\. IS NOT OPERATOR:



DEFINITION:

\- Checks whether two variables refer to different objects.

\- Returns True if both variables refer to different objects.

\- Otherwise returns False.



SYNTAX:

variable1 is not variable2



EXAMPLE:



a = \[10, 20, 30]

b = \[10, 20, 30]



print(a is not b)



OUTPUT:

True



EXPLANATION:

\- Both lists contain the same values.

\- But they are two separate list objects.

\- Therefore, the result is True.





IMPORTANT DIFFERENCE BETWEEN == AND is:



==  : Equality operator

is  : Identity operator



EQUALITY OPERATOR (==):

\- Checks whether two objects have equal values.

\- It does not check whether they are the same object.



IDENTITY OPERATOR (is):

\- Checks whether two variables refer to the same object.

\- It does not simply compare their values.



EXAMPLE:



a = \[10, 20, 30]

b = \[10, 20, 30]



print(a == b)

print(a is b)



OUTPUT:

True

False



EXPLANATION:

a == b gives True because both lists contain the same values.



a is b gives False because both lists are separate objects.





ANOTHER EXAMPLE:



a = \[10, 20, 30]

b = a



print(a == b)

print(a is b)



OUTPUT:

True

True



EXPLANATION:

Both variables refer to the same list object.





IDENTITY OPERATOR WITH NONE:



IMPORTANT:

\- None represents the absence of a value.

\- The recommended way to check None is using the is operator.



EXAMPLE:



a = None



print(a is None)



OUTPUT:

True



EXAMPLE WITH IF CONDITION:



a = None



if a is None:

&#x20;   print("No value")



OUTPUT:

No value





IMPORTANT POINTS:

\- Identity operators check object identity.

\- is checks whether two variables refer to the same object.

\- is not checks whether two variables refer to different objects.

\- == checks values, whereas is checks object identity.

\- Two objects can have the same values but different identities.

\- Use is None to check whether a variable contains None.





==================================================

4\. DIFFERENCE BETWEEN BITWISE, MEMBERSHIP

&#x20;  AND IDENTITY OPERATORS

==================================================



BITWISE OPERATORS:

\- Used for binary-level operations.

\- Work mainly with integers.

\- Main symbols: \&, |, ^, \~, <<, >>



MEMBERSHIP OPERATORS:

\- Used to check whether an element exists in a collection.

\- Return True or False.

\- Main operators: in, not in



IDENTITY OPERATORS:

\- Used to check whether two variables refer to the same object.

\- Return True or False.

\- Main operators: is, is not





==================================================

5\. IMPORTANT PYTHON INTERVIEW QUESTIONS

==================================================



1\. What are bitwise operators in Python?

2\. How many bitwise operators are available in Python?

3\. nnnnnnnnnnnnnn=]

6\. What is the output of \~10?

7\. What is left shift?

8\. What is right shift?

9\. What are membership operators?

10\. What is the difference between in and not in?

11\. How do membership operators work with dictionaries?

12\. What are identity operators?

13\. What is the difference between is and is not?

14\. What is the difference between == and is?

15\. Can two variables have the same value but different identities?

16\. How do you check whether a variable is None?

17\. What is the difference between membership and identity operators?





==================================================

6\. PRACTICE PROGRAMS

==================================================



PROGRAM 1: BITWISE OPERATORS



a = 12

b = 6



print(a \& b)

print(a | b)

print(a ^ b)

print(\~a)

print(a << 1)

print(a >> 1)





PROGRAM 2: MEMBERSHIP OPERATORS



a = \[10, 20, 30, 40, 50]



print(30 in a)

print(60 in a)

print(10 not in a)

print(50 not in a)





PROGRAM 3: IDENTITY OPERATORS



a = \[1, 2, 3]

b = \[1, 2, 3]

c = a



print(a == b)

print(a is b)

print(a is c)

print(a is not b)





PROGRAM 4: MEMBERSHIP WITH DICTIONARY



student = {

&#x20;   "name": "Arun",

&#x20;   "age": 22,

&#x20;   "marks": 90

}



print("name" in student)

print(22 in student)

print(22 in student.values())





==================================================

7\. QUICK REVISION

==================================================



BITWISE:

\&   = AND

|   = OR

^   = XOR

\~   = NOT

<<  = LEFT SHIFT

>>  = RIGHT SHIFT



MEMBERSHIP:

in      = Element is present

not in  = Element is absent



IDENTITY:

is      = Same object

is not  = Different objects



MOST IMPORTANT DIFFERENCES:



1\. \& vs and

&#x20;  \&  = Bitwise AND

&#x20;  and = Logical AND



2\. | vs or

&#x20;  |  = Bitwise OR

&#x20;  or = Logical OR



3\. == vs is

&#x20;  == = Compares values

&#x20;  is = Compares object identity



4\. in vs is

&#x20;  in = Checks element membership

&#x20;  is = Checks object identity



END OF NOTES

