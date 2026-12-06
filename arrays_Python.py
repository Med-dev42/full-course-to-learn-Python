# collection = single "variable" used to store multiple values
#   List  = [] ordered and changeable, Duplicates OK
#   Set   = {} unordered and immutable, but add/Remove 0K, NO duplicates
#   Tuple = () ordered and unchangeable, duplicates )K, FASTER
#example:
sity = ["laayoune", "rabat", "benguirer", "tetoun"]
print(sity[0])


# if you have 3 index in your array and you try to go index 4, you cannot it!
# and the python give you indexerror for this try!
#   example:
#           sity = ["laayoune", "rabat", "benguirer", "tetoun"]
#           print(sity[4])


# sometimes if you want go to index 0 to final index or secand index you only need add colon.
# and add where you want to go!
# for example:
citys = ["laayoune", "rabat", "benguirer", "tetoun"]
print(citys[0:3])


# and good practice if you want to scipe any index you only need add double colon
#for example with lase example (reverse)
print(citys[::-1])
#how it work: sequence[start:stop:step\9fz]


# and you can read all index with use for loop.
#example:
for city in citys:
    print(city)


# if you want to check string is included in your array.
# just add in with your arrays, for example:
print("khourbga" in citys) # -> print i n outpuy: folse
# becouse you don't have any string with this name in your arrays


# you have acces to change any value in your arrays, for example:
citys[0] = "Med"
print(citys[0])


# and can you use the method string in your arrays
# for example:
#       citys.remove("khourubga") -> remove this string in my arrays




# if you use {} in your arrays.
# you cannot change place the vales.
# plus the ordered is not fix.
# if you want go to any index in your arrays
# you cannot go to it, becouse the index is unordered
# but you can add/remove new values in your arrays




# if you use () in your arrays.
# if you want go to any index in your arrays, you can go it.
# but you cannot add/remove new values in your arrays
# plus the () is faster if you want read all arrays
citys = ("laayoune", "rabat", "benguirer", "tetoun")
print(citys[0])      
print(citys[1:3])    # name it is: slicing
for c in citys: 
    print(c)

#citys[0] = "Med"       # TypeError
#citys.append("x")      # AttributeError
#citys.remove("rabat")  # AttributeError




#help: if you want learn more about it, just use this functions:
#  print(help(your arrays)).
#  print(dir(your a)).
# for understanding more about your acces in your arrays (list, set, tuple).