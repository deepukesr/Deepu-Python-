import re

with open("sample.html", "r") as f:
    html = f.read()

links = re.findall(r'href="(.*?)"', html)

print("Hyperlinks found in the HTML file:")
for link in links:
    print(link)
