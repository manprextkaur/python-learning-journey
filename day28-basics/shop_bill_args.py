def total_bill(*price):
    total=0
    for prices in price:
        total=total+prices


    print("Items:",len(price))
    print("total bill:",total)
total_bill(1000,8999,9000,8999)
total_bill(500000)
total_bill()