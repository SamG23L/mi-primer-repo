"""Multiplica cada elemento de la lista por 2"""
def double(arr):
    return [x * 2 for x in arr]

"""Elemento máximo de la lista"""
def maximum(arr):
    if not arr:
        return None
    return max(arr)

"""Promedio de los elementos de la lista"""
def average(arr):
    if not arr:
        return 0 
    return sum(arr) / len(arr)
   
"""Prueba las funciones con varias listas"""
def main():
    lista1 = [1, 2, 3, 4, 5]
    lista2 = [10, 20, 30]

    print("Lista original:", lista1)
    print("Lista duplicada:", double(lista1))
    print("Máximo de la lista:", maximum(lista1))
    print("Promedio de la lista:", average(lista1))

    print("\nLista original:", lista2)
    print("Lista duplicada:", double(lista2))
    print("Máximo de la lista:", maximum(lista2))
    print("Promedio de la lista:", average(lista2))

if __name__ == "__main__":
    main()