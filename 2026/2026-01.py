#Advent of Code 2026 Day 1

f = open('C:/Users/Simon/OneDrive/Home Stuff/Python/Advent of Code/2026/2026-01.txt')
contents = f.read()
input=[int(x) for x in contents.splitlines()]

counts={}
for n in input:
    if n in counts.keys():
        counts[n]+=1
    else:
        counts[n]=1

max3=sorted(counts.items(),key=lambda x:x[1])[-3:]
print(max3[0][0]*max3[1][0]*max3[2][0])

min3=sorted(counts.items(),key=lambda x:x[1])[:3]
print(min3[0][0]*min3[1][0]*min3[2][0])