products=[
    ("Pen",70),
    ("Pencil",100),
    ("Books",1000),
    ("Notebook",200),
    ("Bag",2000)
]
price=sorted(products,key=lambda x:x[1])
for i in price:
    print(i[0],"-",i[1])
cheapest_product=min(products,key=lambda x:x[1])
print("cheapest product:",cheapest_product[0])
costlier_product=max(products,key=lambda x:x[1])
print("costlier product",costlier_product[0])