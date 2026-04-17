from sympy import Matrix
k=[[3,3],[2,5]]
ki=Matrix(k).inv_mod(26).tolist()
print(ki)

def hill(t,mat):
    if len(t)%2!=0:
        t+="x"
    r=""
    b=ord('a')
    for i in range(0,len(t),2):
        x=ord(t[i])-b
        y=ord(t[i+1])-b
        a=(mat[0][0]*x+mat[0][1]*y)%26
        ba=(mat[1][0]*x+mat[1][1]*y)%26
        r+=chr(a+ord('a'))+chr(ba+ord('a'))
    return r

t=input("Enter the message: ").lower()
print("Original message: ",t)
e=hill(t,k)
print("Encrypted message: ",e)  
d=hill(e,ki)
print("Decrypted message: ",d)