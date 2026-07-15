def multiply_tuple(nums):
    product = 1
    for x in nums:
        product *= x
    return product
nums = (2,4,8,8,3,2,9)
print("original Tuple:",nums)
print("product of all numbers:",multiply_tuple(nums))