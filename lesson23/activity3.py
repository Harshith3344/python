class pair_elements:

    def twoSum(self, nums, target):
        dict1 = {}
        for i, num in enumerate(nums):
            if target - num in dict1:
                return(dict1[target - num], i)
            dict1[num] = i

value = int(input("Enter sum for which you want to make this search :"))
print("index1=%d, index2= %d" % pair_elements().twoSum((10,20,30,40,50,60,70),value))