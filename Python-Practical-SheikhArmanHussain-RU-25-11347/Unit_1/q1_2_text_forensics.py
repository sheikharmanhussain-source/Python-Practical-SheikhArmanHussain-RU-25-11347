import re

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()
sentences = [s for s in re.split(r'[.!?]+', paragraph) if s.strip()]

upper = sum(1 for c in paragraph if c.isupper())
lower = sum(1 for c in paragraph if c.islower())
digits = sum(1 for c in paragraph if c.isdigit())
spaces = sum(1 for c in paragraph if c.isspace())
special = len(paragraph) - (upper + lower + digits + spaces)

clean_words = [w.strip(".,!?;:\"'()").lower() for w in words]
palindromes = [w for w in clean_words if len(w) > 1 and w == w[::-1]]
reversed_words = [w[::-1] for w in words]

masked = re.sub(r'([A-Za-z0-9._%+-])([A-Za-z0-9._%+-]*)(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})', r'\1***\3', paragraph)
masked = re.sub(r'\b(\d{2})\d{6}(\d{2})\b', r'\1******\2', masked)

print("\n--- Text Forensics Report ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print(f"Characters -> Upper: {upper}, Lower: {lower}, Digits: {digits}, Special: {special}, Spaces: {spaces}")
print("Palindrome words:", palindromes)
print("Reversed words:", " ".join(reversed_words))
print("Masked preview:", masked)

rules = {
    "Length >= 10": len(password) >= 10,
    "Mixed case": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Contains digit": any(c.isdigit() for c in password),
    "Contains symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "No spaces": not any(c.isspace() for c in password),
}

score = sum(rules.values())
print("\n--- Password Audit ---")
for rule, passed in rules.items():
    print(f"{rule}: {'PASS' if passed else 'FAIL'}")
print(f"Strength Score: {score}/5")
