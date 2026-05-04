# ============================================================
#  listas.py
# ============================================================
 
 
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.hits     = 0      # para Hot-Potato
        self.infected = False  # para Infección por primos
 
 
# ════════════════════════════════════════════════════════════
#  LISTA SIMPLE
# ════════════════════════════════════════════════════════════
class LinkedList:
    def __init__(self):
        self.head = None
 
    # ── Insertar al inicio ───────────────────────────────────
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
 
    # ── Insertar al final ────────────────────────────────────
    def insert_at_end(self, data):
        new_node = Node(data)
 
        if self.head is None:
            self.head = new_node
            return
 
        current = self.head
        while current.next is not None:
            current = current.next
 
        current.next = new_node
 
    # ── Mostrar la lista ─────────────────────────────────────
    def display(self):
        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
 
    # ── Buscar un valor ──────────────────────────────────────
    def search(self, target):
        current = self.head
 
        while current is not None:
            if current.data == target:
                return True
            current = current.next
 
        return False
 
    # ── Eliminar el primero ──────────────────────────────────
    def delete_first(self):
        if self.head is not None:
            self.head = self.head.next
 
    # ── Auxiliar: imprimir desde un nodo suelto ──────────────
    @staticmethod
    def display_from(node, label=""):
        print(label, end="")
        current = node
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
 
    # ── Auxiliar: representación como string ─────────────────
    def __str__(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.data))
            current = current.next
        return " -> ".join(parts) + " -> None"
 
    # ────────────────────────────────────────────────────────
    #  E1 — Fusionar dos listas ordenadas
    # ────────────────────────────────────────────────────────
    def fusionar(self, otra):
        c1 = self.head
        c2 = otra.head
 
        if c1 is None:
            self.head = c2
            return
        if c2 is None:
            return
 
        if c1.data <= c2.data:
            self.head = c1
            c1 = c1.next
        else:
            self.head = c2
            c2 = c2.next
 
        current = self.head
 
        while c1 is not None and c2 is not None:
            if c1.data <= c2.data:
                current.next = c1
                c1 = c1.next
            else:
                current.next = c2
                c2 = c2.next
            current = current.next
 
        if c1 is not None:
            current.next = c1
        else:
            current.next = c2
 
    # ────────────────────────────────────────────────────────
    #  E2 — Intersección de dos listas
    # ────────────────────────────────────────────────────────
    @staticmethod
    def encontrar_interseccion(l1, l2):
        def get_length(head):
            length = 0
            current = head
            while current is not None:
                length += 1
                current = current.next
            return length
 
        len1 = get_length(l1.head)
        len2 = get_length(l2.head)
 
        c1 = l1.head
        c2 = l2.head
 
        while len1 > len2:
            c1 = c1.next
            len1 -= 1
        while len2 > len1:
            c2 = c2.next
            len2 -= 1
 
        while c1 is not None and c2 is not None:
            if c1 is c2:
                return c1.data
            c1 = c1.next
            c2 = c2.next
 
        return None
 
    # ────────────────────────────────────────────────────────
    #  E3 — Zigzag
    # ────────────────────────────────────────────────────────
    def zigzag(self):
        current = self.head
 
        while current is not None and current.next is not None and current.next.next is not None:
            first  = current
            second = current.next
            third  = current.next.next
 
            first.next  = third
            second.next = third.next
            third.next  = second
 
            current = second.next
 
    # ────────────────────────────────────────────────────────
    #  E4 — Invertir en grupos de K
    # ────────────────────────────────────────────────────────
    def invertir_grupos_k(self, k):
        def reverse_group(head, k):
            prev = None
            current = head
            count = 0
 
            while current is not None and count < k:
                nxt = current.next
                current.next = prev
                prev = current
                current = nxt
                count += 1
 
            if count < k:   # grupo incompleto: deshacer
                prev2 = None
                current2 = prev
                while current2 is not None:
                    nxt2 = current2.next
                    current2.next = prev2
                    prev2 = current2
                    current2 = nxt2
                return head, None
 
            return prev, current
 
        dummy = Node(0)
        dummy.next = self.head
        group_prev = dummy
        current = self.head
 
        while current is not None:
            new_head, next_group = reverse_group(current, k)
            group_prev.next = new_head
            current.next = next_group
            group_prev = current
            current = next_group
 
        self.head = dummy.next
 
    # ────────────────────────────────────────────────────────
    #  E5 — Mover posiciones pares al final
    # ────────────────────────────────────────────────────────
    def mover_pares_al_final(self):
        if self.head is None or self.head.next is None:
            return
 
        odd_head  = self.head
        odd_tail  = odd_head
        even_head = self.head.next
        even_tail = even_head
 
        current = self.head.next.next
        pos = 3
 
        while current is not None:
            nxt = current.next
            if pos % 2 == 1:
                odd_tail.next = current
                odd_tail = current
            else:
                even_tail.next = current
                even_tail = current
            current = nxt
            pos += 1
 
        even_tail.next = None
        odd_tail.next  = even_head
        self.head      = odd_head
 
    # ────────────────────────────────────────────────────────
    #  E6 — Dividir y revertir segunda mitad
    # ────────────────────────────────────────────────────────
    def dividir_y_revertir_segunda(self):
        if self.head is None or self.head.next is None:
            return self.head, None
 
        slow = self.head
        fast = self.head
 
        while fast.next is not None and fast.next.next is not None:
            slow = slow.next
            fast = fast.next.next
 
        second_head = slow.next
        slow.next = None
 
        prev = None
        current = second_head
        while current is not None:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
 
        return self.head, prev
 
 
# ════════════════════════════════════════════════════════════
#  LISTA CIRCULAR SIMPLE
# ════════════════════════════════════════════════════════════
class CircularLinkedList:
    def __init__(self):
        self.head = None
 
    # ── Insertar al inicio ───────────────────────────────────
    def insert_at_beginning(self, data):
        new_node = Node(data)
 
        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return
 
        current = self.head
        while current.next != self.head:
            current = current.next
 
        new_node.next = self.head
        current.next = new_node
        self.head = new_node
 
    # ── Insertar al final ────────────────────────────────────
    def insert_at_end(self, data):
        new_node = Node(data)
 
        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return
 
        current = self.head
        while current.next != self.head:
            current = current.next
 
        current.next = new_node
        new_node.next = self.head
 
    # ── Mostrar la lista ─────────────────────────────────────
    def display(self):
        if self.head is None:
            print("Empty list")
            return
 
        current = self.head
        while True:
            print(current.data, end=" -> ")
            current = current.next
            if current == self.head:
                break
        print("(back to head)")
 
    # ── Buscar un valor ──────────────────────────────────────
    def search(self, target):
        if self.head is None:
            return False
 
        current = self.head
        while True:
            if current.data == target:
                return True
            current = current.next
            if current == self.head:
                break
 
        return False
 
    # ── Construir lista 1..n ─────────────────────────────────
    def build(self, n):
        self.head = None
        for i in range(1, n + 1):
            self.insert_at_end(i)
 
    def __str__(self):
        if self.head is None:
            return "Empty list"
        parts = []
        current = self.head
        while True:
            parts.append(str(current.data))
            current = current.next
            if current == self.head:
                break
        return " -> ".join(parts) + " -> (back to head)"
 
    # ────────────────────────────────────────────────────────
    #  C1 — Josephus con salto por múltiplos
    # ────────────────────────────────────────────────────────
    def josephus_multiplos(self, m, k):
        prev = self.head
        while prev.next != self.head:
            prev = prev.next
 
        current = self.head
        eliminados = []
 
        while current.next != current:
            for _ in range(m - 1):
                prev = current
                current = current.next
 
            eliminados.append(current.data)
            es_multiplo_k = (current.data % k == 0)
 
            prev.next = current.next
            current = current.next
 
            if es_multiplo_k and current.next != current:
                prev = current
                current = current.next
 
        print("Eliminados en orden:", eliminados)
        print("Sobreviviente:", current.data)
        return current.data
 
    # ────────────────────────────────────────────────────────
    #  C2 — Rotación dinámica por paridad
    # ────────────────────────────────────────────────────────
    def rotacion_paridad(self, m):
        prev = self.head
        while prev.next != self.head:
            prev = prev.next
 
        current = self.head
        eliminados = []
 
        while current.next != current:
            for _ in range(m - 1):
                prev = current
                current = current.next
 
            eliminados.append(current.data)
 
            if current.data % 2 == 0:
                m += 1
            else:
                m = max(2, m - 1)
 
            prev.next = current.next
            current = current.next
 
        print("Eliminados en orden:", eliminados)
        print("Sobreviviente:", current.data)
        return current.data
 
    # ────────────────────────────────────────────────────────
    #  C3 — Hot-Potato con enfriamiento
    # ────────────────────────────────────────────────────────
    def hot_potato(self, t, q):
        current = self.head
        eliminados = []
 
        while current.next != current:
            for _ in range(t):
                current = current.next
 
            current.hits += 1
 
            if current.hits >= q:
                prev = current
                while prev.next != current:
                    prev = prev.next
 
                eliminados.append(current.data)
                prev.next = current.next
                current = current.next
 
        print("Eliminados en orden:", eliminados)
        print("Sobreviviente:", current.data)
        return current.data
 
    # ────────────────────────────────────────────────────────
    #  C4 — Infección que duplica salto (primos)
    # ────────────────────────────────────────────────────────
    def infeccion_primos(self, m):
        def es_primo(n):
            if n < 2:
                return False
            for i in range(2, int(n ** 0.5) + 1):
                if n % i == 0:
                    return False
            return True
 
        def avanzar(current, pasos):
            for _ in range(pasos):
                current = current.next
                if current.infected:
                    current = current.next
            return current
 
        prev = self.head
        while prev.next != self.head:
            prev = prev.next
 
        current = self.head
        eliminados = []
 
        while current.next != current:
            current = avanzar(current, m - 1)
            eliminados.append(current.data)
 
            siguiente = current.next
            if es_primo(current.data) and siguiente.next != siguiente:
                siguiente.infected = True
 
            prev_node = self.head
            while prev_node.next != current:
                prev_node = prev_node.next
 
            prev_node.next = current.next
            current = siguiente
 
        print("Eliminados en orden:", eliminados)
        print("Sobreviviente:", current.data)
        return current.data
 
    # ────────────────────────────────────────────────────────
    #  C5 — Puertas de reversa
    # ────────────────────────────────────────────────────────
    def puertas_reversa(self, m, a):
        def anterior(target):
            current = target.next
            while current.next != target:
                current = current.next
            return current
 
        prev = self.head
        while prev.next != self.head:
            prev = prev.next
 
        current = self.head
        hacia_adelante = True
        eliminados = []
 
        while current.next != current:
            if hacia_adelante:
                for _ in range(m - 1):
                    prev = current
                    current = current.next
            else:
                for _ in range(m - 1):
                    current = anterior(current)
                prev = anterior(current)
 
            eliminados.append(current.data)
            es_multiplo = (current.data % a == 0)
 
            prev.next = current.next
            current = current.next
 
            if es_multiplo:
                hacia_adelante = not hacia_adelante
 
        print("Eliminados en orden:", eliminados)
        print("Sobreviviente:", current.data)
        return current.data
 
    # ────────────────────────────────────────────────────────
    #  C6 — Saltos por ventanas
    # ────────────────────────────────────────────────────────
    def saltos_ventana(self, m, w):
        prev = self.head
        while prev.next != self.head:
            prev = prev.next
 
        current = self.head
        eliminados = []
 
        while current.next != current:
            for _ in range(m - 1):
                prev = current
                current = current.next
 
            eliminados.append(current.data)
            prev.next = current.next
            current = current.next
 
            for _ in range(w):
                if current.next == current:
                    break
                prev = current
                current = current.next
 
        print("Eliminados en orden:", eliminados)
        print("Sobreviviente:", current.data)
        return current.data
 
    # ────────────────────────────────────────────────────────
    #  C7 — Juego de turnos
    # ────────────────────────────────────────────────────────
    @staticmethod
    def juego_turnos(jugadores):
        head = Node(jugadores[0])
        current = head
        for j in jugadores[1:]:
            current.next = Node(j)
            current = current.next
        current.next = head
 
        current = head
        eliminados = []
 
        while current.next != current:
            nombre, pts = current.data
            pts -= 1
            if pts <= 0:
                eliminados.append(nombre)
                prev = head
                while prev.next != current:
                    prev = prev.next
                prev.next = current.next
                if current == head:
                    head = current.next
                current = current.next
            else:
                current.data = (nombre, pts)
                current = current.next
 
        print("Eliminados en orden:", eliminados)
        print("Ganador:", current.data[0])
        return current.data[0]
 