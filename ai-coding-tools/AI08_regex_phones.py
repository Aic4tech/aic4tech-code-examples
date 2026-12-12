import re
text = "Call 01012345678 or 12345 or 01198765432"
phones = re.findall(r"\b01[0125]\d{8}\b", text)
print(phones)  # ['01012345678', '01198765432']
