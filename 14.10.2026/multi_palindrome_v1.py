#Write a program to find the palindrome notation from the multiply of
#two 4-digit numbers.

#A palindromic number (numeric palindrome) is a number that
#remains the same when its digits are reversed.
#For example, 16461 is “symmetric.”
#The term palindromic comes from palindrome, which refers to a word
#(such as rotor or racecar) whose spelling does not change when its
#letters are reversed. The first 30 (decimal) palindromic numbers
#are: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 22, 33, 44, 55,
#66, 77, 88, 99, 101, 111, 121, 131, 141, 151, 161, 171, 181, 191, 202, …

#output 99000099

   
n = 0
for a in range(9999, 100, -1):
    for b in range(a, 100, -1):
        x = a * b
        if x > n:
            s = str(a * b)
            if s == s[::-1]:
                n = a * b
print(n)
