prices=[100,200,300]
gst_price=[price*1.18 for price in prices ]
print("Price with gst:",gst_price)
print("Total:",sum(gst_price))