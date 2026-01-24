import time 

def suma(a, b): return a + b
def resta(a, b): return a - b
def multiplicacion(a, b): return a * b
def division(a, b): return a / b

def main():
    opcion = 0
    while opcion != 5:
        try:
            print("\n--- MENÚ ---")
            print("1.Suma\n2.Resta\n3.Multiplicación\n4.División\n5.Salir")
            
            opcion = int(input("Opcion: "))

            if opcion >= 1 and opcion <= 4:
                n1 = float(input("Introduce el primer número: "))
                n2 = float(input("Introduce el segundo número: "))

                if opcion == 1:
                    print("El resultado de la suma de: {} + {} = {}".format(n1, n2, suma(n1, n2)))
                elif opcion == 2:
                    print("El resultado de la resta de: {} - {} = {}".format(n1, n2, resta(n1, n2)))
                elif opcion == 3:
                    print("El resultado de la multiplicación de: {} * {} = {}".format(n1, n2, multiplicacion(n1, n2)))
                elif opcion == 4:
                    if n2 != 0:
                        print("El resultado de la división de: {} / {} = {}".format(n1, n2, division(n1, n2)))
                    else:
                        print("Error: Division entre 0 no se puede")
                
                time.sleep(3)
            
            elif opcion == 5:
                print("Saliendo...")
            else:
                print("Opcion no valida")
                time.sleep(3)

        except ValueError:
            print("\nError: Por favor, ingresa solo números (no letras).")
            time.sleep(3)

if __name__ == "__main__":
    main()