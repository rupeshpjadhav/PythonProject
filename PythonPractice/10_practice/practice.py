
l = [10,20,30,40,50,30,40]

ln = len(l)
c=0
while c < ln:
    print (l[c])
    c = c+1


for x in l:
    print(x)


# inp = int(input("How many items you want in the list?"))

# item = 0
# l1 = []
# for x in range(inp):
#     item = int(input(f"Enter the item {x}:"))
#     l1.append(item)
# print("Here is the new list",l1)

sum = 0
for x in l:
    sum = sum + x
print ("Sum of the list is ",sum)

s = set(l)
print (s)

s.add(80)
print (s)

s1 = {10,30,40,90,85}
s2 = {10,20,40,50,80}
print ("Union of sets",s1| s2) 
print ("Intersection of sets", s1 & s2)
print ("Difference of sets", s1-s2)
print ("Difference of sets", s2-s1)

l = [10,20,30,40,50,30,40]
# remove duplicates from l
l1 = []

for x in l:
    if x not in l1:
        l1.append(x)
print(l1)



#dictionary

word_count = {}

sentence = "Python is really useful, it is best used in AI. Python is very easy to learn as well"
clean_sentence = sentence.replace(",","").replace(".","")
words = clean_sentence.lower().split()

#print (words)

for w in words:
    if w in word_count: 
        word_count[w]  = word_count[w] + 1
        
    else:
         word_count[w] = 1   

print (word_count)

for key,val in word_count.items():
    print (f"{key}:{val}")


#functions 
l=[10,20,30,40,50,60,5]


def maxElement (l):
    max = l[0]

    for i in l:
        if i > max:
            max = i
    print ("Max element is ",max)

def minElement (l):
    min = l[0]

    for i in l:
        if i < min:
            min = i
    print ("Min element is ",min)

maxElement(l)
minElement(l)


l = [
  {
    "id": 1,
    "name": "Jane Carter",
    "email": "Brando_Jacobson@yahoo.com"
  },
  {
    "id": 2,
    "name": "Chris Davis",
    "email": "Jordan_Cremin3@gmail.com"
  },
  {
    "id": 3,
    "name": "Norma Ruecker",
    "email": "Salma_Quitzon@hotmail.com"
  },
  {
    "id": 4,
    "name": "Drew Moore",
    "email": "Angela.Mayer53@hotmail.com"
  }
]

print (l[0]["email"])

for i in l:
    print (i["name"])

def person (name,age = 47,city="Pune"):
    print (f"Person details are as follows: Name -> {name}, Age -> {age}, City -> {city}")

person("Rupesh")
person("Rupesh",age=30,city = "Poona")