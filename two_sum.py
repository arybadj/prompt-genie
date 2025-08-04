
from typing import List

def two_sum(nums: List[int], target: int) -> List[int]:
    '''
    Function to find two numbers in a list that add up to a target number.
    
    Parameters:
    nums (List[int]): A list of integers.
    target (int): The target integer.
    
    Returns:
    List[int]: A list of two integers representing the indices of the two numbers. 
                If no such pair is found, an empty list is returned.
    '''
    
    # Check if the list is empty
    if not nums:
        print("Error: The input list is empty.")
        return []
    
    # Create a dictionary to store the numbers and their indices
    num_dict = {}
    
    # Loop through the list of numbers
    for i, num in enumerate(nums):
        # Calculate the complement of the current number
        complement = target - num
        
        # If the complement is in the dictionary, return the indices
        if complement in num_dict:
            return [num_dict[complement], i]
        
        # If the complement is not in the dictionary, add the current number and its index
        num_dict[num] = i
    
    # If no pair is found, return an empty list
    return []
    