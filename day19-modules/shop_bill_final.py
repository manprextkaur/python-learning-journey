import shop_tool
price=int(input("enter the price:"))
quantity=int(input("enter the quantity:"))
total=price*quantity
discount=shop_tool.find_discount(total)
after_discount=total-discount
final=shop_tool.add_gst(after_discount)
print("Total:",total)
print("discount:",discount)
print("finall bill:",final)