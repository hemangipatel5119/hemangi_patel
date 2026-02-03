def bargraph(n):
    for i in n:
        print('* '*i)
n=[2,4,0,5,6,4]
bargraph(n)

def bargraph(n):
    for i in reversed(n):
        print('* '* i)
n=[2,4,0,5,6,4]
bargraph(n)

def bargraph(n):
    #for i in n:
        r=max(n)
        c=len(n)
        for i in range(1,r+1):
            for j in range(1,c+1): 
                if r-n[j-1]>=i:
                    print(' ', end='')
                else:
                    print('* ', end='')
            print()
n=[2,6,4,0,5]
bargraph(n)

class bike: # type="two wheel "= class variable
    def _init_(self,m,y,c,d):
        self.model=m #model color =instance variable
        self.year=y
        self.color=c   
        self.price=d 
    def speed (self):
        return "the bike is moving at 20 mph"
    def display(self):
        return f"this is a {self.year} {self.color} {self.model} {self.price} bike"
bullet=bike("bullet",2002,"black")
print(bullet.speed())
print(bullet.display())

