from Listas import LinkedList, CircularLinkedList, Node
 
 
def pedir_entero(mensaje, minimo=None):
    while True:
        try:
            v = int(input(mensaje))
            if minimo is not None and v < minimo:
                print(f"  ⚠ El valor debe ser >= {minimo}.")
                continue
            return v
        except ValueError:
            print("   Ingresa un número entero válido.")
 
 
def separador(titulo):
    print(f"\n{'═'*50}")
    print(f"  {titulo}")
    print('═'*50)
 
 
def pedir_lista_extra():
    """Pide una lista extra valor por valor hasta que el usuario escriba 'fin'."""
    print("  Ingresa los valores uno por uno. Escribe 'fin' para terminar.")
    l2 = LinkedList()
    while True:
        v = input("  Valor: ").strip()
        if v.lower() == "fin":
            break
        try:
            l2.append(int(v))
        except ValueError:
            print("  ⚠ Solo números enteros.")
    return l2
 
 
ll = LinkedList()
 
print("\n╔════════════════════════════════════════════════╗")
print("║   Práctica de Listas Enlazadas — Python        ║")
print("╚════════════════════════════════════════════════╝")
 
while True:
    print("\n" + "─"*50)
    print(f"  Lista actual: {ll}")
    print("─"*50)
    print("  ── Gestión ─────────────────────────────────")
    print("   1)  Insertar al inicio")
    print("   2)  Insertar al final")
    print("   3)  Leer / imprimir la lista")
    print("  ── Operaciones de lista simple ─────────────")
    print("   4)  Fusionar con otra lista ordenada")
    print("   5)  Intersección con otra lista")
    print("   6)  Zigzag")
    print("   7)  Invertir en grupos de K")
    print("   8)  Mover posiciones pares al final")
    print("   9)  Dividir y revertir segunda mitad")
    print("  ── Lista circular ──────────────────────────")
    print("  c1)  Josephus con salto por múltiplos")
    print("  c2)  Rotación dinámica por paridad")
    print("  c3)  Hot-Potato con enfriamiento")
    print("  c4)  Infección que duplica salto (primos)")
    print("  c5)  Puertas de reversa")
    print("  c6)  Saltos por ventanas")
    print("  c7)  Juego de turnos")
    print("   q)  Salir")
    print("─"*50)
 
    op = input("  Elige una opción: ").strip().lower()
 
    if op == "1":
        separador("Insertar al inicio")
        val = pedir_entero("  Valor: ")
        nuevo = Node(val)
        nuevo.next = ll.head
        ll.head = nuevo
        print(f"  Lista: {ll}")
 
    elif op == "2":
        separador("Insertar al final")
        val = pedir_entero("  Valor: ")
        ll.append(val)
        print(f"  Lista: {ll}")
 
    elif op == "3":
        separador("Lista actual")
        print(f"  {ll}")
 
    elif op == "4":
        separador("Fusionar con otra lista ordenada")
        if not ll.head:
            print("   La lista está vacía, inserta elementos primero.")
        else:
            l2 = pedir_lista_extra()
            if not l2.head:
                print("   No ingresaste valores para la segunda lista.")
            else:
                print(f"  Lista original : {ll}")
                print(f"  Segunda lista  : {l2}")
                ll.fusionar(l2)
                print(f"  Resultado      : {ll}")
 
    elif op == "5":
        separador("Intersección con otra lista")
        if not ll.head:
            print("   La lista está vacía, inserta elementos primero.")
        else:
            l2 = pedir_lista_extra()
            if not l2.head:
                print("   No ingresaste valores para la segunda lista.")
            else:
                vals, curr = set(), ll.head
                while curr:
                    vals.add(curr.data); curr = curr.next
                resultado = None
                curr = l2.head
                while curr:
                    if curr.data in vals:
                        resultado = curr.data; break
                    curr = curr.next
                print(f"  Lista original     : {ll}")
                print(f"  Segunda lista      : {l2}")
                print(f"  Primer valor común : {resultado}")
 
    elif op == "6":
        separador("Zigzag")
        if not ll.head:
            print("   La lista está vacía.")
        else:
            print(f"  Antes   : {ll}")
            ll.zigzag()
            print(f"  Después : {ll}")
 
    elif op == "7":
        separador("Invertir en grupos de K")
        if not ll.head:
            print("   La lista está vacía.")
        else:
            k = pedir_entero("  Valor de K: ", minimo=1)
            print(f"  Antes   : {ll}")
            ll.invertir_grupos_k(k)
            print(f"  Después : {ll}")
 
    elif op == "8":
        separador("Mover posiciones pares al final")
        if not ll.head:
            print("   La lista está vacía.")
        else:
            print(f"  Antes   : {ll}")
            ll.mover_pares_al_final()
            print(f"  Después : {ll}")
 
    elif op == "9":
        separador("Dividir y revertir segunda mitad")
        if not ll.head:
            print("   La lista está vacía.")
        else:
            print(f"  Original                : {ll}")
            h1, h2 = ll.dividir_y_revertir_segunda()
            LinkedList.print_from(h1, "  Primera mitad          : ")
            LinkedList.print_from(h2, "  Segunda mitad invertida: ")
 
    elif op == "c1":
        separador("C1 — Josephus con salto por múltiplos")
        n = pedir_entero("  Cantidad de nodos (1 al n): ", minimo=2)
        m = pedir_entero("  Eliminar cada m-ésimo nodo: ", minimo=2)
        k = pedir_entero("  Saltar siguiente si eliminado es múltiplo de k: ", minimo=1)
        cll = CircularLinkedList(); cll.build(n)
        print(f"  Lista circular: {cll}\n")
        cll.josephus_multiplos(m, k)
 
    elif op == "c2":
        separador("C2 — Rotación dinámica por paridad")
        n = pedir_entero("  Cantidad de nodos (1 al n): ", minimo=2)
        m = pedir_entero("  Valor inicial de m: ", minimo=2)
        cll = CircularLinkedList(); cll.build(n)
        print(f"  Lista circular: {cll}\n")
        cll.rotacion_paridad(m)
 
    elif op == "c3":
        separador("C3 — Hot-Potato con enfriamiento")
        n = pedir_entero("  Cantidad de nodos (1 al n): ", minimo=2)
        t = pedir_entero("  Pasos por ronda (t): ", minimo=1)
        q = pedir_entero("  Hits para eliminar (q): ", minimo=1)
        cll = CircularLinkedList(); cll.build(n)
        print(f"  Lista circular: {cll}\n")
        cll.hot_potato(t, q)
 
    elif op == "c4":
        separador("C4 — Infección que duplica salto (primos)")
        n = pedir_entero("  Cantidad de nodos (1 al n): ", minimo=2)
        m = pedir_entero("  Valor de m: ", minimo=2)
        cll = CircularLinkedList(); cll.build(n)
        print(f"  Lista circular: {cll}\n")
        cll.infeccion_primos(m)
 
    elif op == "c5":
        separador("C5 — Puertas de reversa")
        n = pedir_entero("  Cantidad de nodos (1 al n): ", minimo=2)
        m = pedir_entero("  Eliminar cada m-ésimo nodo: ", minimo=2)
        a = pedir_entero("  Invertir si eliminado es múltiplo de a: ", minimo=1)
        cll = CircularLinkedList(); cll.build(n)
        print(f"  Lista circular: {cll}\n")
        cll.puertas_reversa(m, a)
 
    elif op == "c6":
        separador("C6 — Saltos por ventanas")
        n = pedir_entero("  Cantidad de nodos (1 al n): ", minimo=2)
        m = pedir_entero("  Eliminar cada m-ésimo nodo: ", minimo=2)
        w = pedir_entero("  Nodos a saltar tras cada eliminación (w): ", minimo=0)
        cll = CircularLinkedList(); cll.build(n)
        print(f"  Lista circular: {cll}\n")
        cll.saltos_ventana(m, w)
 
    elif op == "c7":
        separador("C7 — Juego de turnos")
        n = pedir_entero("  ¿Cuántos jugadores? ", minimo=2)
        jugadores = []
        for i in range(n):
            nombre = input(f"  Nombre jugador {i+1}: ").strip() or f"Jugador{i+1}"
            pts    = pedir_entero(f"  Puntaje de {nombre}: ", minimo=1)
            jugadores.append((nombre, pts))
        print()
        CircularLinkedList.juego_turnos(jugadores)
 
    elif op == "q":
        print("\n  ¡Hasta luego! \n")
        break
 
    else:
        print("  Opción no válida.")
 