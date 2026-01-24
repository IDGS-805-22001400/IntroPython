

def funcion1():
    print("Hola mundo")
    
def funcion2(a,b):
    suma=a+b
    print("La suma de {} + {} = {}")
    
def funcion3(a,b):
    return a+b

funcion1()
funcion2(2,4)
resultado=(funcion3(2,4))
print("el resultado de la funcion3 es: {}".format(resultado))

if __name__=="__main__":
    main()
    
'''
practica2.py
crear un programa que tenga un menu con:
suma
resta
multiplicacion
division
salir
cada opcion debe ser una funcion diferente
'''