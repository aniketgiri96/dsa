def remove_dublicates(arr):
    seen = set()
    result = []
    for x in arr:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result
print(remove_dublicates([1,2,3,1,2,4]))