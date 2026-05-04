numbers = [1,2,3,4,5,6,7,8,9]
even = []
for i in numbers:
    if i%2==0:
        even.append(i)

even=[i for i in numbers if i%2==0]
print(even)
sqr_num = [i*i for i in numbers]
print(sqr_num)
s = set([1,2,3,3,5,6,7,7,9])
print(s)
even = {i for i in s if i%2==0}
print(even)


#dic
cities=["mumbai","shanghai","paris"]
countries = ["india","china","france"]
z=zip(cities,countries)
for i in z:
    print(i)
d = {city:country for city,country in zip(cities,countries)}
print(d)

 
 