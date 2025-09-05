import re
import hashlib
import requests

# ---------- Password Strength Check ----------
def check_strength(password):
    strength = 0
    remarks = []

    if len(password) >= 8:
        strength += 1
    else:
        remarks.append("Password too short (<8 chars)")

    if re.search("[a-z]", password):
        strength += 1
    else:
        remarks.append("No lowercase letters")

    if re.search("[A-Z]", password):
        strength += 1
    else:
        remarks.append("No uppercase letters")

    if re.search("[0-9]", password):
        strength += 1
    else:
        remarks.append("No numbers")

    if re.search("[@#$%^&*!?]", password):
        strength += 1
    else:
        remarks.append("No special characters")

    return strength, remarks

# ---------- Breach Check using API ----------
def check_breach(password):
    sha1_pass = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    first5, tail = sha1_pass[:5], sha1_pass[5:]

    url = f"https://api.pwnedpasswords.com/range/{first5}"
    response = requests.get(url)

    if response.status_code != 200:
        return "Error checking breach"

    hashes = (line.split(":") for line in response.text.splitlines())
    for h, count in hashes:
        if h == tail:
            return f"⚠️ Found in breaches {count} times!"
    return "✅ Not found in any known breach"

# ---------- Run ----------
if __name__ == "__main__":
    password = input("Enter a password to check: ")

    print("\n[*] Checking password strength...")
    strength, remarks = check_strength(password)
    print(f"Strength Score: {strength}/5")
    if remarks:
        print("Weaknesses:", ", ".join(remarks))
    else:
        print("Looks strong!")

    print("\n[*] Checking data breach status...")
    result = check_breach(password)
    print(result)
