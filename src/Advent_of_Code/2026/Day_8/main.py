seed = "krtmwjgn"
start = 1268 + 100000000000000
length = 16

password = seed
i = 1

while len(password) < start + length:
    password += ''.join(reversed(password[i - 1:2 * i - 1]))
    i += 1

print(password[start-1:start + length - 1])