def list1(lst):
    son = []
    for i in lst:
        if son.count(i) == 0:
            son.append(i)
            return son

lst = [[10, 20], [40], [30, 56, 25], [10, 20], [33], [40]]
print(list1(lst))