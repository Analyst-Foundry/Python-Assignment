'''
Mr David
python Item.py
'''


items = ["apple-fruit", "carrot-veg", "banana-fruit", "spinach-veg", "grape-fruit",  "broccoli-veg", "mango-fruit", "lettuce-veg", "orange-fruit",  "cucumber-veg", "pineapple-fruit",  "pepper-veg",  "watermelon-fruit", "tomato-veg",  "strawberry-fruit", "onion-veg", "blueberry-fruit", "cabbage-veg", "papaya-fruit",  "zucchini-veg"]

item_with_veg =[]
item_with_fruit = []

for item in items:
    result= item.endswith ('veg')

    if result:
        item_with_veg.append(item)
    else:
        item_with_fruit.append(item)
print(item_with_veg)
print(item_with_fruit)