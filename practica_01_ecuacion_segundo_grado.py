# PRACTICA 01
# Pensamiento Matematico II
# Solucion de ecuaciones de segundo grado
#
# Forma general: ax^2 + bx + c = 0

print("Bienvenido. Este programa te ayudara a calcular")
print("las soluciones de una ecuacion de segundo grado.")
print("Forma general: ax^2 + bx + c = 0")
print()

print("Por favor introduce el valor de a:")
a = float(input())

print("Por favor introduce el valor de b:")
b = float(input())

print("Por favor introduce el valor de c:")
c = float(input())

# Una ecuacion de segundo grado requiere que a sea diferente de cero.
if a == 0:
    print("El valor de a no puede ser cero.")
    print("La ecuacion no es de segundo grado.")

else:
    # Calculamos el discriminante.
    dis = b*b - 4*a*c
    print("El valor del discriminante es:", dis)

    # Analizamos el discriminante para conocer las raices reales.
    if dis < 0:
        print("La ecuacion no tiene raices reales.")

    elif dis == 0:
        print("La ecuacion tiene una raiz real.")
        x = -b / (2*a)
        print("x =", x)

    else:
        print("La ecuacion tiene dos raices reales.")
        x1 = (-b + dis**0.5) / (2*a)
        x2 = (-b - dis**0.5) / (2*a)
        print("x1 =", x1)
        print("x2 =", x2)
