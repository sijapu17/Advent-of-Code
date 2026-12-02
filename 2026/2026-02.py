#Advent of Code 2026 Day 2
f = open('C:/Users/Simon/OneDrive/Home Stuff/Python/Advent of Code/2026/2026-02.txt')
input = f.read()

waypoints='roygbv'

def get_dist(input):
    jumps='r'+ input #Add initial r as start point

    dist=0
    for i in range(len(input)):
        d=(waypoints.index(jumps[i+1]) - waypoints.index(jumps[i])) % len(waypoints)
        if d==0:
            d=len(waypoints)
        dist+=d

    return(dist)

print(get_dist(input))

#Part 2 - rearrange to maximise distance, grouping same letters and stepping backwards through circle
sorted_input=''.join(sorted(input,key=lambda x:'rvbgyo'.index(x)))

print(get_dist(sorted_input))
