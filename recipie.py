pasta=("pasta", "tomato sauce", "cheese")
Chowmein=("chowmein", "soy sauce", "vegetables")

print("pasta ingredients:", pasta)
print("name of the dish:", pasta[0])
print("last ingredients:", pasta[-1])
print("chowmein ingredients:", Chowmein)
print("name of the dish:", Chowmein[0])
print("last ingredients:", Chowmein[-1])
print("slicing the ingredients:", pasta[0:3])
print("slicing the ingredients:", Chowmein[0:3])
print("tuple length of pasta:", len(pasta))
print("tuple length of chowmein:", len(Chowmein))


items= ["salt", "pepper", "oil", "vinegar"]
food=set(items)

print("food items:", food)
print("set length of food items:", len(food))
print("data type of food items:", type(food))
food.add("sugar")
print("after adding sugar:", food)
food.remove("salt")
print("after removing salt:", food)
food.discard("pepper")
print("after discarding pepper:", food)
a=food.pop()
print("after popping an item:", food)


new_food=food.copy()
print("copied food items:", new_food)

dish1={"pasta", "chowmein", "burger"}
dish2={"pizza", "burger", "pasta"}

print("common dishes:", dish1.intersection(dish2))
print("all dishes:", dish1.union(dish2))
print("dishes in dish1 but not in dish2:", dish1.difference(dish2))
print("symmetric difference of dishes:", dish1.symmetric_difference(dish2))
