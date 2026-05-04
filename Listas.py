# ============================================================
#  listas.py  —  Nodos, listas simples y circulares
# ============================================================
 
 
class Node:
    def __init__(self, data):
        self.data    = data
        self.next    = None
        self.hits    = 0      # Hot-Potato
        self.infected = False # Infección por primos
 
 
# ════════════════════════════════════════════════════════════
#  LISTA SIMPLE
# ════════════════════════════════════════════════════════════
class LinkedList:
    def __init__(self):
        self.head = None
 
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node
 
    def __str__(self):
        parts, curr = [], self.head
        while curr:
            parts.append(str(curr.data))
            curr = curr.next
        return " -> ".join(parts) + " -> None"
 
    @staticmethod
    def print_from(node, label=""):
        parts, curr = [], node
        while curr:
            parts.append(str(curr.data))
            curr = curr.next
        print(label + " -> ".join(parts) + " -> None")
 
    # ── E1: Fusionar dos listas ordenadas ───────────────────
    def fusionar(self, otra):
        c1, c2 = self.head, otra.head
        if not c1:
            self.head = c2; return
        if not c2:
            return
        if c1.data <= c2.data:
            self.head = c1; c1 = c1.next
        else:
            self.head = c2; c2 = c2.next
        tail = self.head
        while c1 and c2:
            if c1.data <= c2.data:
                tail.next = c1; c1 = c1.next
            else:
                tail.next = c2; c2 = c2.next
            tail = tail.next
        tail.next = c1 if c1 else c2
 
    # ── E2: Intersección de dos listas ──────────────────────
    @staticmethod
    def encontrar_interseccion(l1, l2):
        def length(head):
            n, c = 0, head
            while c: n += 1; c = c.next
            return n
        len1, len2 = length(l1.head), length(l2.head)
        c1, c2 = l1.head, l2.head
        while len1 > len2: c1 = c1.next; len1 -= 1
        while len2 > len1: c2 = c2.next; len2 -= 1
        while c1 and c2:
            if c1 is c2: return c1.data
            c1 = c1.next; c2 = c2.next
        return None
 
    # ── E3: Zigzag ──────────────────────────────────────────
    def zigzag(self):
        curr = self.head
        while curr and curr.next and curr.next.next:
            first  = curr
            second = curr.next
            third  = curr.next.next
            first.next  = third
            second.next = third.next
            third.next  = second
            curr = second.next
 
    # ── E4: Invertir en grupos de K ─────────────────────────
    def invertir_grupos_k(self, k):
        def reverse_group(head, k):
            prev, curr, count = None, head, 0
            while curr and count < k:
                nxt = curr.next; curr.next = prev
                prev = curr; curr = nxt; count += 1
            if count < k:
                prev2, curr2 = None, prev
                while curr2:
                    nxt2 = curr2.next; curr2.next = prev2
                    prev2 = curr2; curr2 = nxt2
                return head, None
            return prev, curr
        dummy = Node(0); dummy.next = self.head
        group_prev = dummy; curr = self.head
        while curr:
            new_head, next_group = reverse_group(curr, k)
            group_prev.next = new_head
            curr.next = next_group
            group_prev = curr; curr = next_group
        self.head = dummy.next
 
    # ── E5: Mover posiciones pares al final ─────────────────
    def mover_pares_al_final(self):
        if not self.head or not self.head.next: return
        odd_head = odd_tail = self.head
        even_head = even_tail = self.head.next
        curr = self.head.next.next; pos = 3
        while curr:
            nxt = curr.next
            if pos % 2 == 1:
                odd_tail.next = curr; odd_tail = curr
            else:
                even_tail.next = curr; even_tail = curr
            curr = nxt; pos += 1
        even_tail.next = None
        odd_tail.next = even_head
        self.head = odd_head
 
    # ── E6: Dividir y revertir segunda mitad ────────────────
    def dividir_y_revertir_segunda(self):
        if not self.head or not self.head.next:
            return self.head, None
        slow, fast = self.head, self.head
        while fast.next and fast.next.next:
            slow = slow.next; fast = fast.next.next
        second_head = slow.next; slow.next = None
        prev, curr = None, second_head
        while curr:
            nxt = curr.next; curr.next = prev
            prev = curr; curr = nxt
        return self.head, prev
 
 
# ════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════
#  LISTA CIRCULAR
# ════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════
class CircularLinkedList:
    def __init__(self):
        self.head = None
 
    def build(self, n):
        self.head = Node(1)
        curr = self.head
        for i in range(2, n + 1):
            curr.next = Node(i); curr = curr.next
        curr.next = self.head
 
    def __str__(self):
        if not self.head: return "Vacía"
        parts = [str(self.head.data)]
        curr = self.head.next
        while curr != self.head:
            parts.append(str(curr.data)); curr = curr.next
        return " -> ".join(parts) + " -> (cabeza)"
 
    # ── C1: Josephus con salto por múltiplos ────────────────
    def josephus_multiplos(self, m, k):
        prev = self.head
        while prev.next != self.head: prev = prev.next
        curr = self.head; eliminados = []
        while curr.next != curr:
            for _ in range(m - 1): prev = curr; curr = curr.next
            eliminados.append(curr.data)
            es_mult_k = (curr.data % k == 0)
            prev.next = curr.next; curr = curr.next
            if es_mult_k and curr.next != curr:
                prev = curr; curr = curr.next
        print(f"  Eliminados en orden : {eliminados}")
        print(f"  Sobreviviente        : {curr.data}")
        return curr.data
 
    # ── C2: Rotación dinámica por paridad ───────────────────
    def rotacion_paridad(self, m):
        prev = self.head
        while prev.next != self.head: prev = prev.next
        curr = self.head; eliminados = []
        while curr.next != curr:
            for _ in range(m - 1): prev = curr; curr = curr.next
            eliminados.append(curr.data)
            m = m + 1 if curr.data % 2 == 0 else max(2, m - 1)
            prev.next = curr.next; curr = curr.next
        print(f"  Eliminados en orden : {eliminados}")
        print(f"  Sobreviviente        : {curr.data}")
        return curr.data
 
    # ── C3: Hot-Potato ──────────────────────────────────────
    def hot_potato(self, t, q):
        curr = self.head; eliminados = []
        while curr.next != curr:
            for _ in range(t): curr = curr.next
            curr.hits += 1
            if curr.hits >= q:
                prev = curr
                while prev.next != curr: prev = prev.next
                eliminados.append(curr.data)
                prev.next = curr.next; curr = curr.next
        print(f"  Eliminados en orden : {eliminados}")
        print(f"  Sobreviviente        : {curr.data}")
        return curr.data
 
    # ── C4: Infección por primos ────────────────────────────
    def infeccion_primos(self, m):
        def es_primo(n):
            if n < 2: return False
            for i in range(2, int(n**0.5) + 1):
                if n % i == 0: return False
            return True
 
        def avanzar(curr, pasos):
            for _ in range(pasos):
                curr = curr.next
                if curr.infected: curr = curr.next
            return curr
 
        prev = self.head
        while prev.next != self.head: prev = prev.next
        curr = self.head; eliminados = []
        while curr.next != curr:
            curr = avanzar(curr, m - 1)
            eliminados.append(curr.data)
            siguiente = curr.next
            if es_primo(curr.data) and siguiente.next != siguiente:
                siguiente.infected = True
            prev_node = self.head
            while prev_node.next != curr: prev_node = prev_node.next
            prev_node.next = curr.next; curr = siguiente
        print(f"  Eliminados en orden : {eliminados}")
        print(f"  Sobreviviente        : {curr.data}")
        return curr.data
 
    # ── C5: Puertas de reversa ──────────────────────────────
    def puertas_reversa(self, m, a):
        def anterior(target):
            c = target.next
            while c.next != target: c = c.next
            return c
 
        prev = self.head
        while prev.next != self.head: prev = prev.next
        curr = self.head; hacia_adelante = True; eliminados = []
        while curr.next != curr:
            if hacia_adelante:
                for _ in range(m - 1): prev = curr; curr = curr.next
            else:
                for _ in range(m - 1): curr = anterior(curr)
                prev = anterior(curr)
            eliminados.append(curr.data)
            es_mult = (curr.data % a == 0)
            prev.next = curr.next; curr = curr.next
            if es_mult: hacia_adelante = not hacia_adelante
        print(f"  Eliminados en orden : {eliminados}")
        print(f"  Sobreviviente        : {curr.data}")
        return curr.data
 
    # ── C6: Saltos por ventanas ─────────────────────────────
    def saltos_ventana(self, m, w):
        prev = self.head
        while prev.next != self.head: prev = prev.next
        curr = self.head; eliminados = []
        while curr.next != curr:
            for _ in range(m - 1): prev = curr; curr = curr.next
            eliminados.append(curr.data)
            prev.next = curr.next; curr = curr.next
            for _ in range(w):
                if curr.next == curr: break
                prev = curr; curr = curr.next
        print(f"  Eliminados en orden : {eliminados}")
        print(f"  Sobreviviente        : {curr.data}")
        return curr.data
 
    # ── C7: Juego de turnos ─────────────────────────────────
    @staticmethod
    def juego_turnos(jugadores):
        head = Node(jugadores[0])
        curr = head
        for j in jugadores[1:]:
            curr.next = Node(j); curr = curr.next
        curr.next = head
        curr = head; eliminados = []
        while curr.next != curr:
            nombre, pts = curr.data
            pts -= 1
            if pts <= 0:
                eliminados.append(nombre)
                prev = head
                while prev.next != curr: prev = prev.next
                prev.next = curr.next
                if curr == head: head = curr.next
                curr = curr.next
            else:
                curr.data = (nombre, pts)
                curr = curr.next
        print(f"  Eliminados en orden : {eliminados}")
        print(f"  Ganador              : {curr.data[0]}")
        return curr.data[0]
 