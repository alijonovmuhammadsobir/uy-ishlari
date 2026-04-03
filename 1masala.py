def nollar(sonlar):
    natija = [] 
    nollar_soni = 0
    
    for son in sonlar:
        if son != 0:
            natija.append(son)
        else:
            nollar_soni = nollar_soni + 1
    for i in range(nollar_soni):
        natija.append(0)        
    return natija
input_list = [3,4,0,0,0,6,2,0,6,7,6,0,0,0,9,10,7,4,4,5,3,0,0,2,9,7,1]

print(nollar(input_list))