"""
This exercise stub and the test suite contain several enumerated constants.

Enumerated constants can be done with a NAME assigned to an arbitrary,
but unique value. An integer is traditionally used because it’s memory
efficient.
It is a common practice to export both constants and functions that work with
those constants (ex. the constants in the os, subprocess and re modules).

You can learn more here: https://en.wikipedia.org/wiki/Enumerated_type
"""

# Possible sublist categories.
# Change the values as you see fit.
SUBLIST = "SUBLIST"
SUPERLIST = "SUPERLIST"
EQUAL = "EQUAL"
UNEQUAL = "UNEQUAL"


def sublist(list_one, list_two):
    if list_one == list_two:
        return EQUAL
    
    # Check if list_one is a sublist of list_two
    if is_sublist(list_one, list_two):
        return SUBLIST
    
    # Check if list_two is a sublist of list_one
    if is_sublist(list_two, list_one):
        return SUPERLIST
    
    return UNEQUAL

def is_sublist(list_a, list_b):
    if not list_a: # An empty list is a sublist of any other list
        return True
    
    # Check if list_a is a sublist of list_b
    if list_a in (list_b[i:i+len(list_a)] for i in range(len(list_b) - len(list_a) + 1)):
        return True
    
    return False
