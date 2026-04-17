p= int (input("Enter a prime number: "))
q=int (input("Enter  number: "))

n=p*q
phi=(p-1)*(q-1)

e=int (input("Enter a number less than phi: "))

for d in range(1,phi):
    if (d*e)%phi==1:
        break

msg=int (input("Enter a message: "))
c=pow(msg,e,n)
print("Encrypted message: ",c)
m=pow(c,d,n)
print("Decrypted message: ",m)
