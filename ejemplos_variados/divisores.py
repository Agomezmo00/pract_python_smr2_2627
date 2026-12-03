

def divisores(num):
    lista = []
    for x in range(1, num):
        if num % x == 0:
            lista.append(x)       
    return lista

suma = sum(divisores(220))
suma2 = sum(divisores(284))

def amigos(a, b):
    if sum(divisores(a)) == b and sum(divisores(b))==a:
        return True
    else:
        return False
    
num_a = 221
num_b = 284
resultado = amigos(num_a, num_b)
if resultado == True:
    print(f"{num_a} y {num_b} son amigos")
else: 
    print(f"{num_a} y {num_b} no son amigos")

        