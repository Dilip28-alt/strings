Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#string methods
#len()
a="python"
len(a)
6
b="python course"
len(b)
13
c=" "
len(c)
1
d=""
len(d)
0

#count
a="twinkle twinkle little star"
count(a)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count('twinkle')
2
a.count('k')
2
a.count("t')
        
SyntaxError: unterminated string literal (detected at line 1)
a.count(" ")
        
3
a.count("")
        
28
a.count(a)
        
1
a.count(b)
...         
0
>>> a.count(e)
...         
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    a.count(e)
NameError: name 'e' is not defined
>>> 
>>> #find a string
...         
>>> a="python"
...         
>>> a.find("o")
...         
4
>>> b="hello"
...         
>>> b.find("l")
...         
2
>>> b[2:4]
...         
'll'
>>> a.find("python")
...         
0
>>> a.find("p")
...         
0
