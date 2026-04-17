import re

k = input("Enter a key: ").lower().replace("j", "i")
t = input("Enter the message: ").lower().replace("j", "i")

m = "".join(dict.fromkeys(k + "abcdefghiklmnopqrstuvwxyz"))

i = 0
while i < len(t) - 1:
    if t[i] == t[i+1]:
        t = t[:i+1] + 'x' + t[i+1:]
    i += 2
if len(t) % 2 != 0:
    t += "x"

def play(s, d):
    r = ""
    for i in range(0, len(s), 2):
        r1, c1 = divmod(m.index(s[i]), 5)
        r2, c2 = divmod(m.index(s[i+1]), 5)
        if r1 == r2:
            r += m[r1*5 + (c1+d)%5] + m[r2*5 + (c2+d)%5]
        elif c1 == c2:
            r += m[((r1+d)%5)*5 + c1] + m[((r2+d)%5)*5 + c2]
        else:
            r += m[r1*5 + c2] + m[r2*5 + c1]
    return r

enc = play(t, 1)
print("Processed Text:   ", t)
print("Encrypted message:", enc)
print("Decrypted message:", play(enc, -1))