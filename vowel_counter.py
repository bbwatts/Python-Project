#check each character in the input string to see if it is a vowel
def count_vowels():
    input_string = input("Enter a string: ")
    vowels = "aeiouAEIOU"
    count = 0
    for char in input_string:
        if char in vowels:
            count += 1
    return count
#print the number of vowels in the input string
print("Number of vowels:", count_vowels())