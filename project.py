def multiple_tuple(nums):
    temp = list(nums)
    product = 1
    for x in temp:
        product *= x
        return product
    
    nums = (1,2,3,4,-6,5)
    print("Original tuple:", nums)
    print("Product - Multiplying all the numbers of Tuple:", multiple_tuple(nums))

    nums = (2,3,4,6,1,7)
    print("\nOriginal tuple:", nums)
    print("Product - Multiplying all the numbers of Tuple:", multiple_tuple(nums))
