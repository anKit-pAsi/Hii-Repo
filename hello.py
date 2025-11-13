print("Hello from my local code and GitHub code combined!")

print("---------|--Hello World--|---------")


# Indexing List
fruits = ["Apple", "Banana", "Mango", "Cherry", "Kiwi"]
print(fruits[2])

# Add list value on Append function
num = [10, 20, 30]
print(num)
num.append(40)
print(num)

# Remove list value on Remove function
name = ["Ankit", "Prince", "Ravi"]
print(name)
name.remove("Ravi")
print(name)

# Update list value 
a = [5, 10, 20, 30, 40, 50, 100]
print(a)
a[6] = 60
print(a)

# Reverse list items
number = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
print(number)
number.reverse()
print(number)

# Nested List
student = [["Amit", 78], ["Rahul", 88], ["Piyush", 67]]
print(student)
print(student[1][0])

# List sorting using sort() function
sort_num = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
print(sort_num)
sort_num.sort()
print(sort_num)

# List copy function
n = [1, 2, 3, 4]
print(n)
na = n.copy()
print(na)
na.pop()
print(na)

# List Clear function empty all list item
clea = [10, 20, 30, 40]
print(clea)
clea.clear()
print(clea)

# Adding two list using + operator
a = [1, 2, 3, 4]
b = [5, 6, 7, 8]
print(a + b)

tup = (7, 8, 9)
print(tup)

lis = list(tup)
lis[-1] = 99
print(lis)

tup = tuple(lis)
print(tup)

tp = ("Ankit", 18, True, 70.89, "Hello World" "Mirzapur")
name, *age,  city = tp
print(name)
print(age)
print(city)

lst = [1, 2, 2, 3, 4, 4, 5]

st = set(lst)
print(st)

s = {10, 20, 25, 30, 35}

print(25 in s)
print(40 in s)

a = {1, 2, 3}
b = {3, 4, 5, 6}
print(a & b)
print(a | b)
print(a - b)
print(a ^ b)
b.add(7)
print(b)
a.clear()
print(a)
b.remove(4)
print(b)
b.pop()
print(b)
b.update("Hello")
print(b)

student = {
    "Name": "Ankit",
    "Age": 18,
    "City": "Delhi"
}
print(student.get("Name", "Not-Found"))
student["Age"] = 19
print(student["Age"])

items = {
    "Milk": 50,
    "Bread": 30,
    "egg": 60
}
print(sum(items.values()))

def vote(x):
    if x >= 18:
        return(f"{'*######-You are Minor-######*':40}")

        return(f"{'*######-You are Minor-######*':>40}")

    else:
        return("You are Minor!")
    
x = vote(int(input("Enter your age: ")))

print(x)

def fun_print():
    return("Inside fun_print: Hello!")
    
y = fun_print()
print("Value of y is:", y)

print(max("Intelligent"))

for i in range(1, 21):
    print(i * 7)

print(ord("A"))
print(ord("a"))
print(chr(12))