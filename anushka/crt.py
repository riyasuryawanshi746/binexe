# -------------------------
# Correct Multiplicative Inverse (Extended Euclid)
# Computes inverse of a mod m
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
        return -1   # inverse doesn't exist

    return t1 % m   # inverse
    


# -------------------------
# Chinese Remainder Theorem
# m = [111, 113, 115] (pairwise coprime)
# -------------------------
def crt(A, B, operation):

    k = 3
    m = [111, 113, 115]

    # Compute M = m1*m2*m3
    M = 1
    for i in m:
        M *= i

    # Mi = M / mi
    M_arr = [M // i for i in m]

    # Compute inverse Mi^-1 mod mi (correct order)
    M_inverse = [mi_euclidean(M_arr[i], m[i]) for i in range(k)]

    # Residues of A and B
    a = [A % m[i] for i in range(k)]
    b = [B % m[i] for i in range(k)]

    # Operation-wise
    c = []
    if operation == "+":
        c = [(a[i] + b[i]) % m[i] for i in range(k)]

    elif operation == "-":
        c = [(a[i] - b[i]) % m[i] for i in range(k)]

    elif operation == "*":
        c = [(a[i] * b[i]) % m[i] for i in range(k)]

    elif operation == "/":
        for i in range(k):
            inv = mi_euclidean(b[i], m[i])   # CORRECT
            if inv == -1:
                return "Division not possible (no inverse)"
            c.append((a[i] * inv) % m[i])

    # Final CRT recombination
    C = 0
    for i in range(k):
        C += c[i] * M_arr[i] * M_inverse[i]

    C %= M
    return C
