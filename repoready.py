import requests

link = input("GitHub repo link: ")

parts = link.strip().rstrip("/").split("/")
repo = parts[-2] + "/" + parts[-1]

response = requests.get("https://api.github.com/repos/" + repo)
info = response.json()

print("Naav:", info.get("name"))
print("Description:", info.get("description"))
print("Language:", info.get("language"))
print("Stars:", info.get("stargazers_count"))
readme = requests.get("https://api.github.com/repos/" + repo + "/readme")

if readme.status_code == 200:
    print("✅ README aahe")
else:
    print("❌ README nahi")
score = 0

if readme.status_code == 200:
    score = score + 50

if info.get("description"):
    score = score + 25

if info.get("license"):
    score = score + 25

print("Score:", score, "/ 100")
print("\nSudharna:")

if readme.status_code != 200:
    print("- README file add kar")

if not info.get("description"):
    print("- Repo la description de")

if not info.get("license"):
    print("- License add kar (MIT License sopa aahe)")

if score == 100:
    print("- Sagla barobar aahe! 🎉")
