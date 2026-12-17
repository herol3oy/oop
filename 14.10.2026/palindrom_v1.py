#s[::] #full copy 'abcdefg'
#s[::-1] #reverse 'gfedcba'
#s[::2] #every second character 'aceg'
#s[1::2]# every two starting from index 1 'bdf'

import sys
def next_palindrome(num):
    numstr= str(num)
    for i in range(num+1,sys.maxsize):
        if str(i) == str(i)[::-1]:
            return i

print(ext_palindrome(99))
print(ext_palindrome(101))

