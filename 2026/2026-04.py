#Advent of Code 2026 Day 4
from math import ceil
f = open('C:/Users/Simon/OneDrive/Home Stuff/Python/Advent of Code/2026/2026-04.txt')
contents = f.read()
input = contents.splitlines()


def find_shortest_pattern(barcode):
    n=1
    while n<=len(barcode):
        valid=True
        #Slice barcode and see if any slice has more than one non-? character
        for i in range(n):
            chars=set(barcode[i::n])-set('?') 
            if len(chars)>1:
                n+=1
                valid=False
                break
        if valid:
            return(n)
    return(0) #Line never visited, but required for Python to recognise that output will always be int

print(sum([find_shortest_pattern(x) for x in input]))

big_barcode=''.join(input)
print(find_shortest_pattern(big_barcode))
