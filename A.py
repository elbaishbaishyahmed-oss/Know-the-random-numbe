import random, os, sys
 




c=0
r=int(open("p.txt").read()) if os.path.exists("p.txt") else 0
p= r//71 if r%71==0 else 0
e=random.randrange(1,100)
while True:
    try:
     b=int(input("1,100 "))
     if b==e:
        
        p+=1
        print("(:")
        with open("p.txt","w") as f:
            f.write(str(p*71))
            print(p)
            print("________________________________________________________")
            print("l",c)
            sys.exit()
     elif b>e:
       c+=1
       print("⬇,):")
     elif b<e:
        c+=1
        print("⬆,):")

    except ValueError:
       print("x")