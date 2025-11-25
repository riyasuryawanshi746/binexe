def rail_fence_encrypt(text, key):
    text = text.replace(" ", "").upper()
    rail = [""] * key
    direction = 1
    row = 0

    for char in text:
        rail[row] += char
        
        # change direction
        if row == key - 1:
            direction = -1
        elif row == 0:
            direction = 1
        
        row += direction

    return "".join(rail)


def rail_fence_decrypt(cipher, key):
    cipher = cipher.replace(" ", "").upper()

    # Step 1: Make empty rails
    rail = [["" for _ in range(len(cipher))] for _ in range(key)]
    mark = [["" for _ in range(len(cipher))] for _ in range(key)]

    # Step 2: Mark zig-zag pattern
    direction = 1
    row = 0
    for col in range(len(cipher)):
        mark[row][col] = "*"

        if row == key - 1:
            direction = -1
        elif row == 0:
            direction = 1

        row += direction

    # Step 3: Fill the marked positions with ciphertext
    idx = 0
    for r in range(key):
        for c in range(len(cipher)):
            if mark[r][c] == "*" and idx < len(cipher):
                rail[r][c] = cipher[idx]
                idx += 1

    # Step 4: Read plaintext in zig-zag
    result = ""
    direction = 1
    row = 0

    for col in range(len(cipher)):
        result += rail[row][col]

        if row == key - 1:
            direction = -1
        elif row == 0:
            direction = 1

        row += direction

    return result
