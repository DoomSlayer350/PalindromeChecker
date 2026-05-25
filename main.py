def check_palindrome(word):
    
    filtered = word.lower()
    letters = list(filtered)
    max = (len(word) - 1)//2
    counter = 0

    while counter <= max:
        upper = len(word) - (1+counter)
        print(upper)
        if (letters[counter] != letters[upper]):
            return False
        counter += 1

    return True
    print(letters)

print(check_palindrome("Racecar"))