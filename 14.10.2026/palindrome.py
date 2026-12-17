#s[::] #full copy 'abcdefg'
#s[::-1] #reverse 'gfedcba'
#s[::2] # every second chcracter 'aceg'
#s[1::2] every two strating form index 1'bdf'


#if its a palindrome

def is_palindrome(number):
    number_str=str(number)

    if number_str == number_str[::-1]:
        return True
    else:
        return False

number= int(input('enter a number'))

if is_palindrome(number):
    print("the number is palindrome")
else:
           print("the number is not palindrome") 
    
