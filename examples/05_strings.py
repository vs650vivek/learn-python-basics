"""Lesson 05: Strings."""

word = "Python"
print(word[0], word[-1], len(word))          # P n 6

text = "Hello, World"
print(text[0:5], "|", text[7:], "|", text[-5:], "|", text[::-1])

# masking and splitting dates
phone = "9876543210"
print("******" + phone[-4:])
date = "2026-08-15"
print(date[8:], date[5:7], date[:4])

# case
s = "pYthon PROgramming"
print(s.upper(), "|", s.lower(), "|", s.title())

# strip, find, count, replace
print(f"[{'   Neha Gupta   '.strip()}]")
sentence = "Python is easy and Python is powerful"
print(sentence.find("is"), sentence.count("Python"), sentence.startswith("Py"))
print("98765-43210".replace("-", ""))

# split and join
words = "Python is fun to learn".split()
print(words, len(words))
print("-".join(words))
first, last = "Ravi Kumar".split()
print(first, last)

# checks
print("411001".isdigit(), "abc".isalpha(), "abc123".isalnum())

# count vowels
vowels = 0
for ch in "Programming in Python".lower():
    if ch in "aeiou":
        vowels += 1
print("Vowels:", vowels)

# clean user data
raw_name = "   rAHUL   pATIL  "
raw_email = "  Rahul.Patil@Example.COM "
name = " ".join(raw_name.split()).title()
email = raw_email.strip().lower()
username, domain = email.split("@")
initials = "".join(part[0] for part in name.split())
print(f"Name: {name} | Email: {email} | User: {username} | Domain: {domain} | Initials: {initials}")

# palindrome check
for w in ["madam", "python", "Level"]:
    print(w, "palindrome?", w.lower() == w.lower()[::-1])
