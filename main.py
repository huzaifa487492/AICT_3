menu = [
    "Ginger Tea",
    "iced Peach tea",
    "mango iced tea",
    "Furry tea"
]

#LIST COMPREHENSIONS
iced_tea  = [tea for tea in menu if "iced" in tea]
print(iced_tea)

#Basic syntax of comprehensions :
# [expression for i in interation if condition]

#for sets we use {}

#for disctionary compr:
tea_price = {
    "masala":40,
    "chai":30,
    "cock":100
}

tea_prices_usd = {tea:prices /80  for tea,prices in tea_price.items()}
print(tea_prices_usd)


#GENERATOR COMPREHENSIONS - generators are used to make it faster and use less memory
# (expression for i in interation if condition)
