def factorielle(n):
    result = 1
    for i in range(1,n+1):
        result *=i
    return result
print(factorielle(5))
print(factorielle(0))
def est_carre_parfait(nombre):
    i=0
    while i*i < nombre:
        i = i + 1
    if i * i == nombre :
            return True
    else :
        return False
print(est_carre_parfait(49))
print(est_carre_parfait(50))