s='AICW Training for    BCA'
print(s[5:13])
print(s[-16:-5])
print(s[-16:-8])
print(s.title())
print(s.upper())
print(s.capitalize())
print(s.lower())
print(s.split())
print(s.replace('a','@'))
print(s.split('for'))
print(s.find('for'))
print(s.strip())

for i in range(1,6):
    print("* " * i)
for i in range(6 , 0 ,-1):
    print("* " * i)
a= 5
for i in range(1,a+1):
    print("*" * i)

li=(True,1,2,100,'bob','alice')
print(li)
print(li[4:6])
li.append('priya')
li.insert(4,'john')
li.extend(['hi','hello'])
li.reverse()
li.remove('hi')
li.pop()
print(li)

Employee={"Name":"Hetal","Age":32,"salary":50000,"company":["TCS"]}
Employee.update({"Agee":36})
print(Employee)

s1={1,2,'bob'}
s2={4,5,'john'}
s3=s1.union(s2)
print(s3)
s4=s1.intersection(s2)
s3.update({10,"bob"})
print(s3)
