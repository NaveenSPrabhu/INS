pc1=list(range(55,-1,-1 ))
pc2=list(range(47,-1,-1 ))
sh=[1,2,2,2,2,2,2,1,2,2,2,2,2,2,1]
t=input("Enter a message:")
bk="".join(format(ord(c), '08b') for c in t)
k=bk.ljust(64,'0')[:64]
k56=[k[i]for i in pc1]
C,D=k56[:28],k56[28:]
for r,s in enumerate(sh):
    C,D=C[s:]+C[:s],D[s:]+D[:s]
    sk="".join((C+D)[i] for i in pc2)
  
    print(f"Round {r+1} key: {sk}")



