from Listas import LinkedList, CircularLinkedList, Node
 
 
def pedir_entero(mensaje, minimo=None):
    while True:
        try:
            v = int(input(mensaje))
            if minimo is not None and v < minimo:
                print(f"El valor debe ser >= {minimo}.")
                continue
            return v
        except ValueError:
            print("Ingresa un número entero válido.")
 
 
def pedir_lista_extra():
    print("Ingresa los valores uno por uno. Escribe 'fin' para terminar.")
    l2 = LinkedList()
    while True:
        v = input("  Valor: ").strip()
        if v.lower() == "fin":
            break
        try:
            l2.insert_at_end(int(v))
        except ValueError:
            print("Solo números enteros.")
    return l2
 
 
# Lista principal persistente
ll = LinkedList()
 
print("=" * 45)
print("   Práctica de Listas Enlazadas - Python")
print("=" * 45)
 
while True:
    print("\nLista actual:", ll)
    print("-" * 45)
    print("  -- Gestión de la lista --")
    print("  1) Insertar al inicio")
    print("  2) Insertar al final")
    print("  3) Mostrar la lista")
    print("  -- Operaciones lista simple --")
    print("  4) Fusionar con otra lista ordenada")
    print("  5) Intersección con otra lista")
    print("  6) Zigzag")
    print("  7) Invertir en grupos de K")
    print("  8) Mover posiciones pares al final")
    print("  9) Dividir y revertir segunda mitad")
    print("  -- Lista circular --")
    print(" c1) Josephus con salto por múltiplos")
    print(" c2) Rotación dinámica por paridad")
    print(" c3) Hot-Potato con enfriamiento")
    print(" c4) Infección que duplica salto (primos)")
    print(" c5) Puertas de reversa")
    print(" c6) Saltos por ventanas")
    print(" c7) Juego de turnos")
    print("  q) Salir")
    print("-" * 45)
 
    op = input("Elige una opción: ").strip().lower()
 
    # ── 1. Insertar al inicio ────────────────────────────────
    if op == "1":
        data = pedir_entero("Valor a insertar al inicio: ")
        ll.insert_at_beginning(data)
        ll.display()
 
    # ── 2. Insertar al final ─────────────────────────────────
    elif op == "2":
        data = pedir_entero("Valor a insertar al final: ")
        ll.insert_at_end(data)
        ll.display()
 
    # ── 3. Mostrar ───────────────────────────────────────────
    elif op == "3":
        ll.display()
 
    # ── 4. Fusionar ──────────────────────────────────────────
    elif op == "4":
        if ll.head is None:
            print("La lista está vacía. Inserta elementos primero.")
        else:
            l2 = pedir_lista_extra()
            if l2.head is None:
                print("No ingresaste valores para la segunda lista.")
            else:
                print("Lista original:", ll)
                print("Segunda lista: ", l2)
                ll.fusionar(l2)
                print("Resultado:     ", ll)
 
    # ── 5. Intersección ──────────────────────────────────────
    elif op == "5":
        if ll.head is None:
            print("La lista está vacía. Inserta elementos primero.")
        else:
            l2 = pedir_lista_extra()
            if l2.head is None:
                print("No ingresaste valores para la segunda lista.")
            else:
                vals = set()
                current = ll.head
                while current is not None:
                    vals.add(current.data)
                    current = current.next
 
                resultado = None
                current = l2.head
                while current is not None:
                    if current.data in vals:
                        resultado = current.data
                        break
                    current = current.next
 
                print("Lista original:     ", ll)
                print("Segunda lista:      ", l2)
                print("Primer valor común: ", resultado)
 
    # ── 6. Zigzag ────────────────────────────────────────────
    elif op == "6":
        if ll.head is None:
            print("La lista está vacía.")
        else:
            print("Antes:  ", ll)
            ll.zigzag()
            print("Después:", ll)
 
    # ── 7. Invertir grupos K ─────────────────────────────────
    elif op == "7":
        if ll.head is None:
            print("La lista está vacía.")
        else:
            k = pedir_entero("Valor de K: ", minimo=1)
            print("Antes:  ", ll)
            ll.invertir_grupos_k(k)
            print("Después:", ll)
 
    # ── 8. Pares al final ────────────────────────────────────
    elif op == "8":
        if ll.head is None:
            print("La lista está vacía.")
        else:
            print("Antes:  ", ll)
            ll.mover_pares_al_final()
            print("Después:", ll)
 
    # ── 9. Dividir y revertir ────────────────────────────────
    elif op == "9":
        if ll.head is None:
            print("La lista está vacía.")
        else:
            print("Original:", ll)
            h1, h2 = ll.dividir_y_revertir_segunda()
            LinkedList.display_from(h1, "Primera mitad:           ")
            LinkedList.display_from(h2, "Segunda mitad invertida: ")
 
    # ── C1 ───────────────────────────────────────────────────
    elif op == "c1":
        n = pedir_entero("Cantidad de nodos (1 al n): ", minimo=2)
        m = pedir_entero("Eliminar cada m-ésimo nodo: ", minimo=2)
        k = pedir_entero("Saltar siguiente si eliminado es múltiplo de k: ", minimo=1)
        cll = CircularLinkedList()
        cll.build(n)
        print("Lista circular:", cll)
        cll.josephus_multiplos(m, k)
 
    # ── C2 ───────────────────────────────────────────────────
    elif op == "c2":
        n = pedir_entero("Cantidad de nodos (1 al n): ", minimo=2)
        m = pedir_entero("Valor inicial de m: ", minimo=2)
        cll = CircularLinkedList()
        cll.build(n)
        print("Lista circular:", cll)
        cll.rotacion_paridad(m)
 
    # ── C3 ───────────────────────────────────────────────────
    elif op == "c3":
        n = pedir_entero("Cantidad de nodos (1 al n): ", minimo=2)
        t = pedir_entero("Pasos por ronda (t): ", minimo=1)
        q = pedir_entero("Hits para eliminar (q): ", minimo=1)
        cll = CircularLinkedList()
        cll.build(n)
        print("Lista circular:", cll)
        cll.hot_potato(t, q)
 
    # ── C4 ───────────────────────────────────────────────────
    elif op == "c4":
        n = pedir_entero("Cantidad de nodos (1 al n): ", minimo=2)
        m = pedir_entero("Valor de m: ", minimo=2)
        cll = CircularLinkedList()
        cll.build(n)
        print("Lista circular:", cll)
        cll.infeccion_primos(m)
 
    # ── C5 ───────────────────────────────────────────────────
    elif op == "c5":
        n = pedir_entero("Cantidad de nodos (1 al n): ", minimo=2)
        m = pedir_entero("Eliminar cada m-ésimo nodo: ", minimo=2)
        a = pedir_entero("Invertir si eliminado es múltiplo de a: ", minimo=1)
        cll = CircularLinkedList()
        cll.build(n)
        print("Lista circular:", cll)
        cll.puertas_reversa(m, a)
 
    # ── C6 ───────────────────────────────────────────────────
    elif op == "c6":
        n = pedir_entero("Cantidad de nodos (1 al n): ", minimo=2)
        m = pedir_entero("Eliminar cada m-ésimo nodo: ", minimo=2)
        w = pedir_entero("Nodos a saltar tras cada eliminación (w): ", minimo=0)
        cll = CircularLinkedList()
        cll.build(n)
        print("Lista circular:", cll)
        cll.saltos_ventana(m, w)
 
    # ── C7 ───────────────────────────────────────────────────
    elif op == "c7":
        n = pedir_entero("¿Cuántos jugadores? ", minimo=2)
        jugadores = []
        for i in range(n):
            nombre = input(f"Nombre jugador {i+1}: ").strip() or f"Jugador{i+1}"
            pts    = pedir_entero(f"Puntaje de {nombre}: ", minimo=1)
            jugadores.append((nombre, pts))
        CircularLinkedList.juego_turnos(jugadores)
 
    # ── Salir ────────────────────────────────────────────────
    elif op == "q":
        print("Hasta luego!")
        break
 
    else:
        print("Opción no válida. Intenta de nuevo.")
 