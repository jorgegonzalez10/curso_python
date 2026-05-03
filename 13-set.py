# set no permite duplicados
#No tiene orden, te puede devolver lo que quiera
#Es mutable
#Es mas rapido para buscar datos con in
#ejemplo
"""
>>> set_1 = {1,2,3}
>>> numeros = {1,2,2,3}
>>> numeros
{1, 2, 3} -> elimina solo los duplicados

>>> numeros = set([1,2,2,3])
>>> numeros
{1, 2, 3}
>>>
"""
# metodos principales del set
 #.add() para agregar elementos
 #remove() para remover, da error si el numero no existe
 #discard() elimita si existe, pero si no existe el programa no se rompe
# pop() borra un elemento cualquiera
# funciones que se utilizan: len(), max(), min(), sum(), type()

