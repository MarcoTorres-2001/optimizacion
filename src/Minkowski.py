k=int(input("k-medias: "))
d=int(input("dimension de los vectores: "))
n=int(input("numero de vectores: "))
p=int(input("potencia p: "))
z=[]
nz=[]
l=[]
v=[]

print("Vectores")
for i in range(0,n,1):
    for j in range(0,d,1):
        print(i,",",j,": ",end="")
        x=int(input())
        v.append(x)
    l.append(v)
    v=[]

print("Centroides")
for i in range(0,k,1):
    for j in range(0,d,1):
        print(i,",",j,": ",end="")
        x=int(input())
        v.append(x)
    z.append(v)
    v=[]

for i in range(0,k,1):
    for j in range(0,d,1):
        v.append(0)
    nz.append(v)
    v=[]

f=True

while(f):
    print("\t\t",end="")
    for i in range(0,n,1):
        print("[",end="")
        for j in range(0,d,1):
            if (j == d-1):
                print("{:.1f}".format(l[i][j]),end="")
            else:
                print("{:.1f}".format(l[i][j]),",",end="")
        print("]\t",end="")
    print()

    c=[]
    r=[]
    for i in range(0,k,1):
        for j in range(0,n,1):
            r.append(0)
        c.append(r)
        r=[]

    for i in range(0,k,1):
        print("[",end="")
        for j in range(0,d,1):
            if (j == d-1):
                print("{:.1f}".format(z[i][j]),end="")
            else:
                print("{:.1f}".format(z[i][j]),",",end="")
        print("]\t",end="")

        for j in range(0,n,1):
            for h in range(0,d,1):
                c[i][j]=c[i][j]+(abs(l[j][h]-z[i][h]))**p
            print("{:.1f}".format(c[i][j]),"\t\t",end="")
        print()

    m=[]
    for i in range(0,k,1):
        m.append([])

    for i in range(0,n,1):
        min=c[0][i]
        indx=0
        for j in range(0,k,1):
            if (min > c[j][i]):
                min = c[j][i]
                indx = j
        m[indx].append(l[i])
    
    for i in range(0,k,1):
        print("X",i,"={",end="")
        for j in range(0,len(m[i]),1):
            print("(",end="")
            for h in range(0,d,1):
                if (h == d-1):
                    print("{:.1f}".format(m[i][j][h]),end="")
                else:
                    print("{:.1f}".format(m[i][j][h]),",",end="")
            print(") ",end="")
        print("}\n",end="")

    for i in range(0,k,1):
        for j in range(0,d,1):
            tot=0
            for h in range(0,len(m[i]),1):
                tot = tot + m[i][h][j]
            nz[i][j]=tot/len(m[i])

    for i in range(0,k,1):
        print("Z",i,"=(",end="")
        for j in range(0,d,1):
            if (j == d-1):
                print(nz[i][j],end="")
            else:
                print(nz[i][j],",",end="")
        print(")")
    """
    cont=0
    for i in range(0,k,1):
        for j in range(0,d,1):
            if(nz[i][j] == z[i][j]):
                cont = cont + 1
    
    if (cont == k*d):
        f = False
    else:
        z = nz
    """
    z = nz
        
    input()