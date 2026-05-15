Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #replace
>>> a='wait until you succeed"
SyntaxError: unterminated string literal (detected at line 1)
>>> a="wait until you succeed"
>>> a.replace("wait","work")
'work until you succeed'
>>> b="wait wait until you succeed"
>>> b.replace("wait","work")
'work work until you succeed'
>>> print(b)
wait wait until you succeed
>>> b.replace("wait","work",1)
'work wait until you succeed'
>>> 
>>> #strip()
>>> #lstrip(),rstrip()
>>> a="             dilip             "
>>> a.strip()
'dilip'
>>> a.lstrip()
'dilip             '
>>> a.rstrip()
'             dilip'
