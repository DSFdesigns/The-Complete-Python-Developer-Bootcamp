# Exercise Cats Everywhere
# Given the below class:
# 1 Instantiate the Cat object with 3 cats.
# 2 Create a function that finds the oldest cat.
# 3 Print out: "The oldest cat is x years old.".
# x will be the oldest cat age by using the function in #2

class Cat:
    species = 'mammal'

    def __init__(self, name, age):
        self.name = name
        self.age = age


gato1 = Cat('Debu', 18)
gato2 = Cat('Young', 11)
gato3 = Cat('Kan', 20)

#print(oldest_cat([gato1.age, gato2.age, gato3.age]))
#print(oldest_cat)

print(gato1.name, gato1.age)
print(gato2.name, gato2.age)
print(gato3.name, gato3.age)

def oldest_cats(*args):
	return max(args)
	
print(f'The oldest cat is {oldest_cats(gato1.age, gato2.age, gato3.age)} years old.')

#Answers:
# 1 Instantiate the Cat object with 3 cats.
cat1 = Cat('cat1', 5)
cat2 = Cat('Cat2', 7)
cat3 = Cat('Cat3', 3)


# 2 Create a function that finds the oldest cat.
def oldest_cat(*args):
    return max(args)


# 3 Print out: "The oldest cat is x years old.".
# x will be the oldest cat age by using the function in #2
print(f'Oldest Cat is {oldest_cat(cat1.age, cat2.age, cat3.age)} years old.')
