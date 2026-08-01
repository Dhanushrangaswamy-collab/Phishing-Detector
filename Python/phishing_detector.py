url = input("Enter the URL:")
risk = 0
print(url)
if url.startswith("https://"):
    print("The URL is safe")
else:
    print("The URL is not safe")
if len(url) > 30:
    print("URL is very very Long")
else:
    print("URL length is normal")
if "@" in url:
    print("'@' found")
    risk += 1
else:
    print("No '@' found")
if url.count("-") >=3:
    print("Too many hyphens")
    risk += 1
else:
    print("Hyphens looks normal")
if "login" in url or "verify" in url or "secure" in url or "update" in url:
    print("Suspicious words found")
    risk += 1
else:
    print("No Suspicious words found")
if any(char.isdigit() for char in url):
    print("Number detected")
    risk += 1
else:
    print("No number found")
print("------------------------")
print("Risk Score:", risk, "/6")
if risk >= 4:
    print("High Risk Website")
elif risk >= 2:
    print("Medium Risk Website")
else:
    print("Low Risk Website")
