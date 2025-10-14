'''
1: Take user’s full name and print initials
2: Reverse a string using slicing
3. Username Generator
4. Word Counter
5. Password Strength Checker
6. Palindrome Checker
7. Text Censor App
'''
#............1.............
full_name=input("Enter your name: ")
name=full_name.split()
initial="".join([n[0].upper() for n in name])
print(f"Your initails is {initial}")
#...........2....................
text = "UmairSarwar"
reversed_text = text[::-1]
print(reversed_text)

#............3.....................
first = input("Enter your first name: ")
last = input("Enter your last name: ")
username = (first[0] + last).lower()
print("Your username is:", username)

#...........4.......................
sentence = input("Enter a sentence: ")
words = sentence.split()
print("Total words:", len(words))
#...........5.....................
password = input("Enter your password: ")

if (any(c.isupper() for c in password) and
    any(c.islower() for c in password) and
    any(c.isdigit() for c in password) and
    len(password) >= 8):
    print("Strong password 💪")
else:
    print("Weak password ⚠️")
#............6..................
word = input("Enter a word: ")
if word.lower() == word[::-1].lower():
    print("It's a palindrome!")
else:
    print("Not a palindrome.")
#..........7.................
text = input("Enter a sentence: ")
bad_word = input("Enter a word to censor: ")
cleaned = text.replace(bad_word, "***")
print("Censored text:", cleaned)
