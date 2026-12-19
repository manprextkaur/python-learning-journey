price=[3000,4000,6000,7000]
new_price=list(map(lambda price:price+price*18/100,price))
print("old price:",price)
print("new price:",new_price)
print("Total products:",len(price))