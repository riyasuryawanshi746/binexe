def euclidean_algo(r1,r2):
    a,b=r1,r2
    print("q\tr1\tr2\tr\n")
    while(r2!=0):
        q=r1//r2
        r=r1%r2
        print(f"{q}\t{r1}\t{r2}\t{r}\n")
        r1,r2=r2,r
    print(f" \t{r1}\t{r2}\n")
    print(f"GCD: {r1}")

def extended_euclidean_algo(r1,r2):
    a,b=r1,r2
    s1,s2,t1,t2=1,0,0,1
    print("q\tr1\tr2\tr\ts1\ts2\ts\tt1\tt2\tt\n")
    while(r2!=0):
        q=r1//r2
        r=r1%r2
        s=s1-q*s2
        t=t1-q*t2
        print(f"{q}\t{r1}\t{r2}\t{r}\t{s1}\t{s2}\t{s}\t{t1}\t{t2}\t{t}\n")
        r1,r2=r2,r
        s1,s2=s2,s
        t1,t2=t2,t
    print(f" \t{r1}\t{r2}\t{s1}\t{s2}\t \t{t1}\t{t2}\t \n")
    print(f"GCD: {r1}")
    print(f"s: {s1}")
    print(f"t: {t1}")
#take care r1=m and r2=a and t is there
def MI(a,m):
    r1,r2=m,a
    t1,t2=0,1
    print("q\tr1\tr2\tr\tt1\tt2\tt\n")
    while(r2!=0):
        q=r1//r2
        r=r1%r2
        t=t1-q*t2
        print(f"{q}\t{r1}\t{r2}\t{r}\t{t1}\t{t2}\t{t}\n")
        r1,r2=r2,r
        t1,t2=t2,t
    print(f"GCD: {r1}")
    if(r1!=1):
        print("No MI Exist!")
    else:
        inv=t1%m
        print(f"MI: {inv}")

ch=0
while(ch!=4):
    ch=int(input("Enter choice:\n1.Euclidean Algorithm\n2.Extended Euclidean Algorithm\n3.Multiplicative Inverse\n4.Exit\nchoice: "))
    if(ch==1):
        r1=int(input("Enter first number: "))
        r2=int(input("Enter second number: "))
        euclidean_algo(r1,r2)
    elif(ch==2):
        r1=int(input("Enter first number: "))
        r2=int(input("Enter second number: "))
        extended_euclidean_algo(r1,r2)
    elif(ch==3):
        a=int(input("Enter a: "))
        m=int(input("Enter m: "))
        MI(a,m)
    elif(ch==4):
        print("Exiting...")
        break
    