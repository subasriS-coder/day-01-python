
#arithmetic operators
a=10
b=40
print(a+b)
print(a-b)
print(a^b)
print(b/a)
print(b//a)
print(b%a)
print(4**3)


#assignment operator
a=10
a+=20  #a=30
print(a)

a-=10
print(a)  #a=20

a*=2
print(a)  #a=40

a/=50
print(a)  #a=0.8

a//=3
print(a)  #a=0.0

a//=10
print(a)  #a=0.0

a=30
a%=10
print(a)

#comparision operator
print(10==10)#true
print(10!=90)#true
print(10>20)#false
print(53<=53)#true
print(90<40)#false
print(90>=40)#true


#logical operator
print((10==10)and (20==90))#false
print((10==10)and (20!=90))#true
print((10==10)or (20==90))#true
print(not(10==10))#false


#membership operator
a=['a','e','i','o','u']
x=input("enter a character:")
print(x in a)
print(x not in a)


#identity operator
x=10
y=30
z=10
print(x is y)#false
print(x is z)#true
print(x is not y)#true
print(x is not z)#false


#types
a=10
print(type(a))

a=("subasri")
print(type(a))

a=10.664
print(type(a))

a={1:"one",2:"two",1:"three"}
print(a)
print(type(a))

a=[1,1,"hii",[1,2,3],"true"]
print(type(a))

a={1,1,"hii","true"}
print(type(a))

#bitwise operator
print(532|345)
























