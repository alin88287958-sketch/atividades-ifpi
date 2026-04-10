largura1 = float(input("Largura do Retângulo 1: "))
altura1 = float(input("Altura do Retângulo 1: "))
largura2 = float(input("Largura do Retângulo 2: "))
altura2 = float(input("Altura do Retângulo 2: "))

area1 = largura1 * altura1
area2 = largura2 * altura2

if area1 > area2:
    print("O primeiro retângulo possui a maior área.")
    elif area2 > area1:
        print("O segundo retângulo possui a maior área.")
        else:
            print("Empate: ambos possuem a mesma área.")
            
