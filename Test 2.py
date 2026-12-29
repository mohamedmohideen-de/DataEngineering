# STEP 1: Python defines the main function.
# The function body does not execute yet.
def valid_palindrome(a):

    # STEP 4: Python defines the nested helper function.
    # Its body does not execute yet.
    def check_palindrome(left, right):

        # STEP 11: Helper loop checks left < right.
        while left < right:

            # STEP 12: Compare characters in the helper.
            if a[left] != a[right]:

                # STEP 13: If mismatch, return False.
                # NOT executed for our successful first helper call.
                return False

            # STEP 14: Move helper's left pointer.
            left += 1

            # STEP 15: Move helper's right pointer.
            right -= 1

        # STEP 16: Helper loop finishes.
        # All characters matched, so return True.
        return True

    # STEP 5: Initialize main left pointer.
    left = 0

    # STEP 6: Initialize main right pointer.
    right = len(a) - 1

    # STEP 7: Start the main while loop.
    while left < right:

        # STEP 8: Compare characters at both pointers.
        if a[left] != a[right]:

            # STEP 9: Mismatch found.
            # Return the result of the two helper checks.

            return (
                check_palindrome(left + 1, right)  # STEP 10: First helper call
                or
                check_palindrome(left, right - 1)  # SKIPPED: First call returned True
            )

        # SKIPPED after mismatch: Move left pointer.
        left += 1

        # SKIPPED after mismatch: Move right pointer.
        right -= 1

    # SKIPPED after mismatch: This is reached only if
    # the original string had no mismatch.
    return True


# STEP 2: Python calls the main function.
# a = "maedem"
print(valid_palindrome("maedem"))

# STEP 17: Main function returns True to print().
# STEP 18: print() displays True.