actual_cost = float(input("please Enter the Actual Product Price: "))
sale_amount = float(input("please Enter thesales amount:"))

if(sale_amount >actual_cost):
    amount = sale_amount-actual_cost
    print("total Profit = {0}".format(amount))
else:
    print("no profit!!!")