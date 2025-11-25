def mi(a, m):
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


def crt(A,B,op):
    k=3
    m=[111,113,115]
    
    M=1
    for i in m:
        M*=i
    
    M_arr=[M//m[i] for i in range(k)]
    M_rev=[mi(M_arr[i],m[i]) for i in range(k)]
    
    a=[A%m[i] for i in range(k)]
    b=[B%m[i] for i in range(k)]
    
    c=[]
    if(op=="+"):
        c=[(a[i]+b[i])%m[i] for i in range(k)]
    elif(op=="-"):
        c=[(a[i]-b[i])%m[i] for i in range(k)]
    elif(op=="*"):
        c=[(a[i]*b[i])%m[i] for i in range(k)]
    elif(op=="/"):
        for i in range(k):
            inv=mi(b[i],m[i])
            if inv==-1:
                return None
            else:
                c.append((a[i]*inv)%m[i])
    
    x=0
    for i in range(k):
        x+=c[i]*M_arr[i]*M_rev[i]
    
    return x%M