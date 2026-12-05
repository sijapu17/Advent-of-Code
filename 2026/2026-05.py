#Advent of Code 2026 Day 5
import re
from itertools import product
input='[*6] [4] [oct] [7] [bksp] [*9] [1->9] [/2] [0->9]'.split()

def press_button(value:str,button):
    if m := re.search(r"\[(\d+)\]",button): #Append
        if value=='0':
            result=m.group(1)
        else:
            result=value+m.group(1)
    elif m := re.search(r"\*(\d+)",button): #Multiply
        result=str(int(value)*int(m.group(1)))
    elif m := re.search(r"\/(\d+)",button): #Floor divide
        result=str(int(value)//int(m.group(1)))
    elif m := re.search(r"(\d+)\->(\d+)",button): #Replace
        result=value.replace(m.group(1),m.group(2))
    elif button=='[oct]': #Convert to octal
        result=str(oct(int(value)))[2:]
    elif button=='[bksp]': #Backspace
        if len(value)==1:
            result='0'
        else:
            result=value[:-1]
    #Check if result is >4 digits
    if len(result)<=4:
        return(result)
    else:
        return(value)

def find_combinations(n=3):
    values=set()
    for comb in product(input,repeat=n):
        val='0'
        for b in comb:
            val=press_button(val,b)
        values.add(int(val))
    return(sum(values))

#Find all possible result values
def find_all_values():
    old_values=set()
    frontier=set([0])
    #Try pressing each button on each previously-reached value, until no new values are found
    while True:
        new_frontier=set()
        old_values|=frontier #Add all values from previous frontier to old_values
        for val in frontier:
            for b in input:
                v=press_button(str(val),b)
                if int(v) not in old_values:
                    new_frontier.add(int(v))
        if len(new_frontier)==0:
            return(sum(old_values))
        frontier=new_frontier

print(find_combinations())
print(find_all_values())