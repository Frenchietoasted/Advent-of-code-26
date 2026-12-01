file = open("input.txt","r")
input_data = file.readlines()
file.close()

# Going with a dictionary, probably bad memory wise but lets see another way later
frequency_map = {}

# (n) steps to construct
for num in input_data:
    num = int(num)
    if frequency_map.get(num,0) == 0:
        frequency_map[num] = 1
    else:
        frequency_map[num] += 1


# Part 1
# Getting top 3 numbers, sorting and getting top 3 (might?) be faster but idk lets see
# Sort() complextity (n log n) so steps = 1993 * log(1993)  = 21845
# 3 max() complexity (n) steps = 3 * 1993 = 5979
# In practice, sort() uses C and max() uses python itself, so max() and min() are really damn slow
max1 = max(frequency_map,key=frequency_map.get)
frequency_map.pop(max1,None)
max2 = max(frequency_map,key=frequency_map.get)
frequency_map.pop(max2,None)
max3 = max(frequency_map,key=frequency_map.get)
frequency_map.pop(max3,None)

print(max1 ," ", max2 ," ", max3)
print(max1*max2*max3)

# Part 2 
# Bottom 3, same way but min

min1 = min(frequency_map,key=frequency_map.get)
frequency_map.pop(min1,None)
min2 = min(frequency_map,key=frequency_map.get)
frequency_map.pop(min2,None)
min3 = min(frequency_map,key=frequency_map.get)
frequency_map.pop(min3,None)

print(min1 ," ", min2 ," ", min3)
print(min1*min2*min3)