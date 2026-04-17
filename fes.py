def fes(l,r,Key):
    for k in key:
        l,r=r,l^(r^k)
    return l,r

m=input("Enter the message: ")

nums=[ord(i) for i in m]


l,r=nums[0],nums[1]

print("Original message: ",l,r)

key=list(range(1,16))

l,r=fes(l,r,key)
print("Encrypted message: ",l,r)
l,r=fes(l,r,key)
print("Decrypted message: ",l,r)
