file = open("input.txt","r")
input_string = file.read()

# we know the track is just a repeating string of roygbv, we might be able to cheese it
# since we know current waypoint, and next way point and those distances are fixed, we might be able to just math it
def get_total_distance(input_string):
    waypoint_distances = {
        'r' : 1,
        'o' : 2,
        'y' : 3,
        'g' : 4,
        'b' : 5,
        'v' : 6
    }
    
    distance = 0
    current = 'r'
    for c in input_string:
        if c == current:
            distance += 6
        else:
            distance += (waypoint_distances[c] - waypoint_distances[current]) % 6
            current = c
    
    print(distance)


# Part 2 solution lol
optimal_string = ""

waypoints = ('r','v','b','g','y','o')
for c in waypoints:
    n = input_string.count(c)
    optimal_string += n*c
    
get_total_distance(optimal_string)