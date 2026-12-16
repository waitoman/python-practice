a=int(input(""))
b=0
c=0
d=0
e=0
f=0
g=0
h=0
if 128> a >=0:
    pass
else :
    print("想定されていない数が入力されました")
if 128> a >=64:
    a=a-64
    b+=1

if a>=32:
    a-=32
    c+=1
    
if a>=16:
    a-=16
    d+=1
    
if a>=8:
    a-=8
    e+=1
    
if a>=4:
    a-=4
    f+=1
    
if a>=2:
    a-=2
    g+=1
    
if a>=1:
    a-=1
    h+=1

print(b,c,d,e,f,g,h)
