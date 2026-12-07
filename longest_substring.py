
def longest_substring(s):
    char_set = set()
    left = 0
    max_length = 0
    longest = ""

    for right in range(len(s)):

        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1

        char_set.add(s[right])

        current_length = right - left + 1

        if current_length > max_length:
            max_length = current_length
            longest = s[left:right + 1]

    return max_length, longest


# Taking input from the user
s = input("Enter a string: ")

length, substring = longest_substring(s)

print("Longest substring:", substring)
print("Length:", length)
