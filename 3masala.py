def list(list1, list2):
    natija = []
    kichik = min(len(list1), len(list2))
    
    for i in range(kichik):
        natija.append(list1[i])
        natija.append(list2[i])
    if len(list1) > kichik:
        qolgani = list1[kichik:]
        natija.extend(qolgani)
    else:
        qolgani = list2[kichik:]
        natija.extend(qolgani)
    return natija

print(list([1, 2, 3,], [11, 22, 33]))
