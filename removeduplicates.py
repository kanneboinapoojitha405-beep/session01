text = input("Enter string: ")
result = ""

for ch in text:
    found = False

    for x in result:
        if ch == x:
            found = True
            break

    if not found:
        result += ch

print(result)