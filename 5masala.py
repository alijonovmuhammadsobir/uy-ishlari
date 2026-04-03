def son(nums):
    natija = []    
    for son in nums:
        nechta = nums.count(son)
        
        if nechta > 1:
            natija.append(son)
            
    return natija

sonlar = [1, 2, 6, 4, 3, 2, 4, 6]

print(son(sonlar))
