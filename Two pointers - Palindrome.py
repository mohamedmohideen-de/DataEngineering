def valid_palindrome(a):

    def check_palindrome(left,right):
        while left < right:
            if a[left] != a[right]:
                return False
            left += 1
            right -= 1
        return True

    left = 0
    right = len(a)-1

    while left < right:
        if a[left] != a[right]:
            return (check_palindrome(left+1,right) or check_palindrome(left,right-1))
        left += 1
        right -= 1

    return True

print(valid_palindrome('madam'))
print(valid_palindrome('madame'))
print(valid_palindrome('emadam'))
print(valid_palindrome('margdam'))
print(valid_palindrome("race&car"))



