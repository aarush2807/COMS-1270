# Aarush Pathuri
# Lab 11
# This program solves the two-sum problem using loops and dictionaries

def twoSumLoops(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return None

def twoSumDict(nums, target):
    num_dict = {}
    for i in range(len(nums)):
        complement = target - nums[i]
        if complement in num_dict:
            return [num_dict[complement], i]
        num_dict[nums[i]] = i
    return None

def twoSumLoopsAll(nums, target):
    result = []
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                result.append([i, j])
    return result

def twoSumDictAll(nums, target):
    result = []
    num_dict = {}
    for i in range(len(nums)):
        complement = target - nums[i]
        if complement in num_dict:
            for index in num_dict[complement]:
                result.append([index, i])
        if nums[i] not in num_dict:
            num_dict[nums[i]] = []
        num_dict[nums[i]].append(i)
    return result

def main():
    # Hardcoded list and target
    nums = [2, 7, 11, 15, 3, 6]
    target = 9
    
    result1 = twoSumLoops(nums, target)
    print("twoSumLoops result:", result1)
    
    result2 = twoSumDict(nums, target)
    print("twoSumDict result:", result2)
    
    result3 = twoSumLoopsAll(nums, target)
    print("twoSumLoopsAll result:", result3)
    
    result4 = twoSumDictAll(nums, target)
    print("twoSumDictAll result:", result4)

if __name__ == "__main__":
    main()

