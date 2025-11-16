#convert a tuple into a list, add 3 new elements, and convert it back into a tuple
a = (1,23,5,7)
convert_a = list(a)
convert_a.append(4)
convert_a.append(69)
convert_a.append(99)

new_tuple = tuple(convert_a)
print(new_tuple)