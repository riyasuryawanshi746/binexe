# -------------------------
# Multiplicative Inverse (Extended Euclid)
# -------------------------
def mi_euclidean(a, m):
    r1, r2 = m, a
    t1, t2 = 0, 1

    while r2 != 0:
        q = r1 // r2
        r = r1 % r2
        t = t1 - q * t2

        r1, r2 = r2, r
        t1, t2 = t2, t

    if r1 != 1:
        return -1   # Inverse doesn't exist

    return t1 % m   # Return positive inverse


# -------------------------
# Chinese Remainder Theorem for 3 Moduli
# -------------------------
def crt(A, B, operation):

    k = 3
    m = [111, 113, 115]   # pairwise coprime

    # Compute M = m1*m2*m3
    M = 1
    for i in m:
        M *= i

    # Compute Mi = M / mi
    M_arr = [M // i for i in m]

    # Compute Mi inverse mod mi
    M_inverse = [mi_euclidean(M_arr[i], m[i]) for i in range(k)]

    # Residues of A and B
    a = [A % m[i] for i in range(k)]
    b = [B % m[i] for i in range(k)]

    # Perform operation
    c = []

    if operation == "+":
        c = [(a[i] + b[i]) % m[i] for i in range(k)]

    elif operation == "-":
        c = [(a[i] - b[i]) % m[i] for i in range(k)]

    elif operation == "*":
        c = [(a[i] * b[i]) % m[i] for i in range(k)]

    elif operation == "/":
        for i in range(k):
            inv = mi_euclidean(b[i], m[i])
            if inv == -1:
                return "Division not possible — No multiplicative inverse exists."
            c.append((a[i] * inv) % m[i])

    # CRT Recombination
    C = 0
    for i in range(k):
        C += c[i] * M_arr[i] * M_inverse[i]

    return C % M



# -------------------------
# MENU-DRIVEN PROGRAM
# -------------------------
while True:
    print("\n==============================")
    print("   CHINESE REMAINDER MENU")
    print("==============================")
    print("1. A + B  (CRT)")
    print("2. A - B  (CRT)")
    print("3. A * B  (CRT)")
    print("4. A / B  (CRT)")
    print("5. Exit")
    print("==============================")

    choice = int(input("Enter your choice (1-5): "))

    if choice == 5:
        print("Exiting program...")
        break

    A = int(input("Enter value of A: "))
    B = int(input("Enter value of B: "))

    if choice == 1:
        result = crt(A, B, "+")
        print(f"\n(A + B) mod (111*113*115) = {result}")

    elif choice == 2:
        result = crt(A, B, "-")
        print(f"\n(A - B) mod (111*113*115) = {result}")

    elif choice == 3:
        result = crt(A, B, "*")
        print(f"\n(A * B) mod (111*113*115) = {result}")

    elif choice == 4:
        result = crt(A, B, "/")
        print(f"\n(A / B) mod (111*113*115) = {result}")

    else:
        print("Invalid choice! Enter 1–5.")
