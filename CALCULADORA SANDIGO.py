
# ==============================
# CALCULADORA LÓGICA Y MATEMÁTICA
# ==============================

import itertools

# -------- FUNCIONES --------

def operaciones_matematicas():
    print("\n--- OPERACIONES MATEMÁTICAS ---")
    a = float(input("Ingrese el primer número: "))
    b = float(input("Ingrese el segundo número: "))

    print("\nResultados:")
    print("Suma:", a + b)
    print("Resta:", a - b)
    print("Multiplicación:", a * b)

    if b != 0:
        print("División:", a / b)
    else:
        print("División: No se puede dividir entre 0")

    print("Potencia:", a ** b)


def operaciones_conjuntos():
    print("\n--- OPERACIONES CON CONJUNTOS ---")

    A = set(map(int, input("Ingrese A (separado por comas): ").split(",")))
    B = set(map(int, input("Ingrese B (separado por comas): ").split(",")))

    print("\nResultados:")
    print("Unión:", A | B)
    print("Intersección:", A & B)
    print("Diferencia A - B:", A - B)
    print("Diferencia simétrica:", A ^ B)

    producto = {(x, y) for x in A for y in B}
    print("Producto cartesiano:", producto)

    print("Cardinalidad de A:", len(A))
    print("Cardinalidad de B:", len(B))


def operaciones_logicas():
    print("\n--- OPERACIONES LÓGICAS ---")

    p = input("Ingrese p (True/False): ") == "True"
    q = input("Ingrese q (True/False): ") == "True"

    print("\nResultados:")
    print("AND:", p and q)
    print("OR:", p or q)
    print("NOT p:", not p)
    print("Condicional (p -> q):", (not p) or q)
    print("Bicondicional (p <-> q):", p == q)


def clasificacion_logica():
    print("\n--- CLASIFICACIÓN LÓGICA ---")
    print("Expresión: (p AND q) -> p\n")

    resultados = []

    for p, q in itertools.product([True, False], repeat=2):
        resultado = (not (p and q)) or p
        resultados.append(resultado)
        print("p =", p, "| q =", q, "| resultado =", resultado)

    print("\nClasificación:")
    if all(resultados):
        print("Es una TAUTOLOGÍA")
    elif not any(resultados):
        print("Es una CONTRADICCIÓN")
    else:
        print("Es una CONTINGENCIA")


# -------- PROGRAMA PRINCIPAL --------

def menu():
    while True:
        print("\n==============================")
        print(" CALCULADORA SANDIGO")
        print("==============================")
        print("1. Operaciones matemáticas")
        print("2. Operaciones con conjuntos")
        print("3. Operaciones lógicas")
        print("4. Clasificación lógica")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            operaciones_matematicas()

        elif opcion == "2":
            operaciones_conjuntos()

        elif opcion == "3":
            operaciones_logicas()

        elif opcion == "4":
            clasificacion_logica()

        elif opcion == "5":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida, intente nuevamente.")


# -------- EJECUCIÓN --------
menu()