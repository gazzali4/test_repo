x = "cat".lower()
y = "aCt".lower()
if sorted(x) == sorted(y):
    print("anagram")
else:
    print("not anagram")

