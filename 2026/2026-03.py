#Advent of Code 2026 Day 3

f = open('C:/Users/Simon/OneDrive/Home Stuff/Python/Advent of Code/2026/2026-03.txt')
contents = f.read()
input = contents.splitlines()

trees=set()
x_max=len(input[0])
y_max=len(input)

#Import map
for j in range(y_max):
    for i in range(x_max):
        if input[j][i]=='#':
            trees.add(complex(i,j))

def count_squares():
    total=0
    #For each tree, check all grid-aligned squares it could be the top left corner of
    for t in trees:
        i=int(t.real)
        j=int(t.imag)
        max_len=min(x_max-i,y_max-j)
        for s in range(1,max_len):
            if {complex(i,j+s),complex(i+s,j),complex(i+s,j+s)}.issubset(trees):
                total+=1
    return(total)

print(count_squares())

def count_rotated_squares():
    total=0
    #For each tree, check all squares it could be the first corner in reading order
    for t in trees:
        i=int(t.real)
        j=int(t.imag)
        #Check which trees could be next (going clockwise around the square)
        tree2s={x for x in trees if x.imag>t.imag and x.real>=t.real}
        for t2 in tree2s:
            vector=t2-t
            #Calculate t3 and t4 by rotating (mult by i) and adding vector
            t3=t2+vector*complex(0,1)
            t4=t3+vector*complex(-1,0)
            if t3 in trees and t4 in trees:
                total+=1
    return(total)

print(count_rotated_squares())
