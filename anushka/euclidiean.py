# -----------------------------------------
# 1. Basic Euclidean Algorithm
# -----------------------------------------

def normal_euclidean(r1, r2):
    print("q \t r1 \t r2 \t r\n")
    a, b = r1, r2

    while r2 != 0:
        q = r1 // r2
        r = r1 % r2
        print(f"{q}\t {r1}\t {r2}\t {r}")
        r1, r2 = r2, r

    print(f"\t {r1}\t {r2}\n")
    print(f"GCD of {a} and {b} is {r1}")
    

# -----------------------------------------
# 2. Extended Euclidean Algorithm
# -----------------------------------------

def extended_euclidean(a, b):
    print("q \t r1 \t r2 \t r \t s1 \t s2 \t s \t t1 \t t2 \t t\n")

    r1, r2 = a, b
    s1, s2 = 1, 0
    t1, t2 = 0, 1

    while r2 != 0:
        q = r1 // r2
        r = r1 % r2

        s = s1 - q * s2
        t = t1 - q * t2

        print(f"{q}\t {r1}\t {r2}\t {r}\t {s1}\t {s2}\t {s}\t {t1}\t {t2}\t {t}")

        r1, r2 = r2, r
        s1, s2 = s2, s
        t1, t2 = t2, t

    print(f"\t {r1}\t {r2}\t \t {s1}\t {s2}\t \t {t1}\t {t2}")
    print(f"GCD of {a} and {b} is {r1}")
    print(f"s value = {s1}")
    print(f"t value = {t1}")


# -----------------------------------------
# 3. Multiplicative Inverse (a inverse mod m)
# -----------------------------------------
# Compute inverse of 'a mod m' using Extended Euclid
# Here r1 = m, r2 = a (DO NOT SWAP!)

def mi_euclidean(a, m):
    print("q \tr1 \tr2 \tr \tt1 \tt2 \tt\n")

    r1, r2 = m, a
    t1, t2 = 0, 1

    while r2 != 0:
        q = r1 // r2
        r = r1 % r2

        t = t1 - q * t2

        print(f"{q}\t{r1}\t{r2}\t{r}\t{t1}\t{t2}\t{t}")

        r1, r2 = r2, r
        t1, t2 = t2, t

    print(f"\t{r1}\t{r2}\t\t{t1}\t{t2}\n")

    if r1 != 1:
        print(f"No multiplicative inverse exists because gcd ≠ 1.")
        return

    inverse = t1 % m
    print(f"Multiplicative inverse of {a} mod {m} is {inverse}")
    

# -----------------------------------------
# Menu
# -----------------------------------------

ch = 1
while ch != 4:
    print("\nMenu")
    print("1. Basic Euclidean algorithm")
    print("2. Extended Euclidean algorithm")
    print("3. Multiplicative inverse using Euclidean algorithm")
    print("4. Exit")

    ch = int(input("Enter your choice (1-4): "))

    if ch == 1:
        a = int(input("Enter First Number: "))
        b = int(input("Enter Second Number: "))
        normal_euclidean(a, b)

    elif ch == 2:
        a = int(input("Enter First Number: "))
        b = int(input("Enter Second Number: "))
        extended_euclidean(a, b)

    elif ch == 3:
        a = int(input("Enter a (number): "))
        m = int(input("Enter modulus m: "))
        mi_euclidean(a, m)

    elif ch == 4:
        print("Exiting...")
