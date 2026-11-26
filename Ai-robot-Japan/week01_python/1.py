def calculate(price, quantity):
    return price * quantity
   

def discount(total):   
    if total>= 10000:
        final_price =total*0.9
    else:
        final_price = total

    return final_price
        
   


total = calculate(5000, 3)

final_price = discount(total)

print("原价：", total)
print("折后价格：", final_price)