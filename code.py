RULE = 0
def rating():
    if RULE == 0:
        return "Hey...how did you do that?"
    if RULE <= 2:
        return "Very weak password..."
    if RULE == 3:
        return "Moderate password...but getting there."
    if RULE == 4:
        return "Perfect! You can stop here if you'd like."
    if RULE == 5:
        return "Congrats! You made a very strong password! Good job!"

while True:
    PASSWORD = input("Enter password: ").strip()
    if not PASSWORD:
        print("Input cannot be empty!")
        continue
    if len(PASSWORD) > 8:
        RULE += 1
    if any(c.isupper() for c in PASSWORD):
        RULE += 1
    if any(c.islower() for c in PASSWORD):
        RULE += 1
    if any(c.isdigit() for c in PASSWORD):
        RULE += 1
    special_chars = "!@#$%^&*()+_-~"
    if any(c in special_chars for c in PASSWORD):
            RULE += 1
    if PASSWORD:
        break
    if RULE is None:
        print("Uh oh! You broke the code!")
        break
print(f"Your password '{PASSWORD}' is rated {RULE} out of 5. {rating()}")
