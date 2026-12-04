"""
This is Guido's Gorgeous Lasagna module.
This module gives info around time spent/remaining while preparing lasagna.
"""

# define the 'EXPECTED_BAKE_TIME' constant
EXPECTED_BAKE_TIME = 40

# define the 'PREPARATION_TIME' constant
PREPARATION_TIME = 2

# define the 'bake_time_remaining()' function
def bake_time_remaining(elapsed_bake_time: int) -> int:
    '''
    :param elapsed_bake_time: int baking time already elapsed
    :return: int remaining bake time derived from 'EXPECTED_BAKE_TIME'

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    '''
    return EXPECTED_BAKE_TIME - elapsed_bake_time

# define the 'preparation_time_in_minutes()' function
def preparation_time_in_minutes(number_of_layers: int) -> int:
    '''
    :param number_of_layers: int number of layers to be prepared
    :return: int the total time to prepare `number_of_layers` number of layers

    Function that takes the actual number_of_layers the lasagna has as
    an argument and returns how many minutes the lasagna would take to be prepared
    '''
    return PREPARATION_TIME * number_of_layers

# define the 'elapsed_time_in_minutes()' function
def elapsed_time_in_minutes(number_of_layers: int, time_elapsed: int) -> int:
    '''
    :param number_of_layers: int number of layers to be prepared
    :param time_elapsed: int number of minutes spent already baking the lasagna
    :return: int the total time spent over preparing/baking the lasagna so far

    Function that takes the actual number_of_layers the lasagna has, and the time 
    spent so far baking the lasagna in the oven as arguments and 
    returns how many minutes have been spent so far preparing the lasagna
    '''
    return number_of_layers * PREPARATION_TIME + time_elapsed
