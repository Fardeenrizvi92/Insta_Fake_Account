print("=== INSTAGRAM FAKE ACCOUNT DETECTOR ===\n")

username = input("Enter Instagram username: ")
posts = int(input("Number of posts: "))
followers = int(input("Followers: "))
following = int(input("Following: "))
bio = input("Bio text: ")

fake_score = 0

# ---- Rule 1: Username check ----
if any(char.isdigit() for char in username) and len(username) > 12:
    fake_score += 2

keywords = ["official", "real", "cute", "love", "princess", "king"]
if any(k in username.lower() for k in keywords):
    fake_score += 1

# ---- Rule 2: Posts check ----
if posts == 0:
    fake_score += 3
elif posts < 3:
    fake_score += 1

# ---- Rule 3: Followers check ----
if followers == 0:
    fake_score += 3
elif followers < 50:
    fake_score += 1

# ---- Rule 4: Followers/Following ratio ----
if following > (followers + 200):
    fake_score += 2

# ---- Rule 5: Bio check ----
if bio.strip() == "":
    fake_score += 2
elif len(bio) < 10:
    fake_score += 1

spam_words = ["dm", "single", "talk", "follow me", "snap", "link"]
if any(w in bio.lower() for w in spam_words):
    fake_score += 1

# ---- Final Score ----
print("\nFake Score:", fake_score)

if fake_score >= 7:
    print("🔴 RESULT: Highly FAKE Account")
elif fake_score >= 4:
    print("🟠 RESULT: Suspicious Account (50-50)")
else:
    print("🟢 RESULT: Looks REAL")