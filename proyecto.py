#   UNIVERSIDAD DEL VALLLE
#   CURSO: ANALISIS Y DISENO DE ALGORITMOS I

#   AUTORES: CAMILO PORTILLA ORTEGA; COD: 241800-2724
#            JUAN CAMILO AGRADE LANDAZURY; COD: 1942667 - 2724

#   LEER EL READ.ME PARA ENTENDER COMO FUNCICIONA EL CODIGO

import tkinter as tk
from tkinter import messagebox, ttk
import datetime

# ==========================================
# 1. CLASE TAREA (Modelo de Datos)
# ==========================================
class Tarea:
    def __init__(self, id_tarea, descripcion, prioridad, fecha):
        # Identificador, descripción, prioridad (string y valor numérico) y fecha
        self.id = int(id_tarea)
        self.descripcion = descripcion
        # Convertimos prioridad a número para el Heap: Alta=3, Media=2, Baja=1
        self.prioridad_str = prioridad
        self.prioridad_val = self._asignar_valor_prioridad(prioridad)
        self.fecha = fecha
        self.activa = True  # Para borrado lógico

    def _asignar_valor_prioridad(self, p):
        # Mapear prioridad a valor numérico breve
        if p == "Alta": return 3
        if p == "Media": return 2
        return 1

    def __lt__(self, other):
        # Comparación por prioridad (para estructuras que la requieran)
        return self.prioridad_val < other.prioridad_val

    def __str__(self):
        # Representación compacta de la tarea
        return f"ID: {self.id} | {self.descripcion} | Prio: {self.prioridad_str} | Fecha: {self.fecha}"

# ==========================================
# 2. ÁRBOL AVL (Indexación O(log n))
# ==========================================
class NodoAVL:
    def __init__(self, tarea):
        # Nodo que contiene una tarea y enlaces
        self.tarea = tarea
        self.izquierda = None
        self.derecha = None
        self.altura = 1

class AVLTree:
    def obtener_altura(self, nodo):
        # Retorna altura segura (0 si es None)
        if not nodo: return 0
        return nodo.altura

    def obtener_balance(self, nodo):
        # Balance = altura(izq) - altura(dcha)
        if not nodo: return 0
        return self.obtener_altura(nodo.izquierda) - self.obtener_altura(nodo.derecha)

    def rotar_derecha(self, z):
        # Rotación derecha simple
        y = z.izquierda
        T3 = y.derecha
        y.derecha = z
        z.izquierda = T3
        z.altura = 1 + max(self.obtener_altura(z.izquierda), self.obtener_altura(z.derecha))
        y.altura = 1 + max(self.obtener_altura(y.izquierda), self.obtener_altura(y.derecha))
        return y

    def rotar_izquierda(self, z):
        # Rotación izquierda simple
        y = z.derecha
        T2 = y.izquierda
        y.izquierda = z
        z.derecha = T2
        z.altura = 1 + max(self.obtener_altura(z.izquierda), self.obtener_altura(z.derecha))
        y.altura = 1 + max(self.obtener_altura(y.izquierda), self.obtener_altura(y.derecha))
        return y

    def insertar(self, nodo, tarea):
        # Inserta por ID manteniendo propiedades AVL
        if not nodo:
            return NodoAVL(tarea)
        
        if tarea.id < nodo.tarea.id:
            nodo.izquierda = self.insertar(nodo.izquierda, tarea)
        elif tarea.id > nodo.tarea.id:
            nodo.derecha = self.insertar(nodo.derecha, tarea)
        else:
            return nodo # No duplicados

        # Actualizar altura y balancear
        nodo.altura = 1 + max(self.obtener_altura(nodo.izquierda), self.obtener_altura(nodo.derecha))
        balance = self.obtener_balance(nodo)

        # Rotaciones según caso de desbalance
        if balance > 1 and tarea.id < nodo.izquierda.tarea.id:
            return self.rotar_derecha(nodo)
        if balance < -1 and tarea.id > nodo.derecha.tarea.id:
            return self.rotar_izquierda(nodo)
        if balance > 1 and tarea.id > nodo.izquierda.tarea.id:
            nodo.izquierda = self.rotar_izquierda(nodo.izquierda)
            return self.rotar_derecha(nodo)
        if balance < -1 and tarea.id < nodo.derecha.tarea.id:
            nodo.derecha = self.rotar_derecha(nodo.derecha)
            return self.rotar_izquierda(nodo)

        return nodo

    def buscar(self, nodo, id_buscado):
        # Búsqueda binaria por ID
        if not nodo or nodo.tarea.id == id_buscado:
            return nodo
        if id_buscado < nodo.tarea.id:
            return self.buscar(nodo.izquierda, id_buscado)
        return self.buscar(nodo.derecha, id_buscado)

    def recorrido_inorder(self, nodo, lista_resultado):
        # Recorre en-order y añade tareas activas
        if nodo:
            self.recorrido_inorder(nodo.izquierda, lista_resultado)
            if nodo.tarea.activa:
                lista_resultado.append(nodo.tarea)
            self.recorrido_inorder(nodo.derecha, lista_resultado)

# ==========================================
# 3. HEAP (Prioridad O(log n))
# ==========================================
class MaxHeap:
    def __init__(self):
        # Lista que almacena tareas en forma de heap
        self.heap = []

    def insertar(self, tarea):
        # Añade y ajusta hacia arriba
        self.heap.append(tarea)
        self._sift_up(len(self.heap) - 1)

    def extraer_maximo(self):
        # Extrae el máximo (raíz) y reajusta heap
        if not self.heap: return None
        max_tarea = self.heap[0]
        ultimo = self.heap.pop()
        if self.heap:
            self.heap[0] = ultimo
            self._sift_down(0)
        return max_tarea

    def _sift_up(self, idx):
        # Ajuste hacia arriba por prioridad_val
        padre = (idx - 1) // 2
        if padre >= 0 and self.heap[idx].prioridad_val > self.heap[padre].prioridad_val:
            self.heap[idx], self.heap[padre] = self.heap[padre], self.heap[idx]
            self._sift_up(padre)

    def _sift_down(self, idx):
        # Ajuste hacia abajo por prioridad_val
        mayor = idx
        izq = 2 * idx + 1
        der = 2 * idx + 2
        n = len(self.heap)
        if izq < n and self.heap[izq].prioridad_val > self.heap[mayor].prioridad_val:
            mayor = izq
        if der < n and self.heap[der].prioridad_val > self.heap[mayor].prioridad_val:
            mayor = der
        if mayor != idx:
            self.heap[idx], self.heap[mayor] = self.heap[mayor], self.heap[idx]
            self._sift_down(mayor)

# ==========================================
# 4. GESTOR (Controlador)
# ==========================================
class GestorTareas:
    def __init__(self):
        # Contenedor de heap y árbol AVL y historial
        self.heap = MaxHeap()
        self.avl = AVLTree()
        self.raiz_avl = None
        self.historial = []

    def agregar(self, id, desc, prio, fecha):
        # Verifica existencia por AVL antes de agregar
        if self.avl.buscar(self.raiz_avl, int(id)):
            return False, "ID ya existe"
        
        nueva = Tarea(id, desc, prio, fecha)
        self.heap.insertar(nueva)  # Insertar en heap por prioridad
        self.raiz_avl = self.avl.insertar(self.raiz_avl, nueva)  # Indexar en AVL
        return True, "Tarea agregada"

    def atender_prioritaria(self):
        # Extrae del heap la tarea activa de mayor prioridad
        while True:
            tarea = self.heap.extraer_maximo()
            if not tarea: return None
            if tarea.activa:
                tarea.activa = False 
                self.historial.append(tarea) # Guardar en historial (borrado lógico)
                return tarea
            # Si tarea no está activa, continuar con siguiente del heap

    def buscar(self, id_tarea):
        # Buscar por ID en AVL y comprobar que esté activa
        nodo = self.avl.buscar(self.raiz_avl, int(id_tarea))
        if nodo and nodo.tarea.activa:
            return nodo.tarea
        return None

    def listar_todas(self):
        # Devuelve lista ordenada (in-order) de tareas activas
        res = []
        self.avl.recorrido_inorder(self.raiz_avl, res)
        return res

# ==========================================
# 5. INTERFAZ GRÁFICA (GUI)
# ==========================================
class App:
    def __init__(self, root):
        # Inicializa gestor y ventana principal
        self.gestor = GestorTareas()
        self.root = root
        self.root.title("Sistema de Gestión de Tareas (Heap + AVL)")
        self.root.geometry("700x500")
        # ... (Botones anteriores) ...
        # Botón Nuevo para Historial
       

        # --- Panel de Entrada ---
        frame_in = tk.LabelFrame(root, text="Nueva Tarea")
        frame_in.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_in, text="ID:").grid(row=0, column=0)
        self.entry_id = tk.Entry(frame_in, width=10)
        self.entry_id.grid(row=0, column=1)

        tk.Label(frame_in, text="Descripción:").grid(row=0, column=2)
        self.entry_desc = tk.Entry(frame_in, width=30)
        self.entry_desc.grid(row=0, column=3)

        tk.Label(frame_in, text="Prioridad:").grid(row=0, column=4)
        self.combo_prio = ttk.Combobox(frame_in, values=["Alta", "Media", "Baja"], width=8)
        self.combo_prio.current(1)
        self.combo_prio.grid(row=0, column=5)

        tk.Button(frame_in, text="Agregar", command=self.agregar_tarea, bg="#ddffdd").grid(row=0, column=6, padx=10)

        # --- Panel de Acciones ---
        frame_act = tk.Frame(root)
        frame_act.pack(pady=5)
        
        tk.Button(frame_act, text="Atender Tarea Más Urgente (Heap)", command=self.atender, bg="#ffdddd").pack(side="left", padx=20)
        
        tk.Label(frame_act, text="Buscar ID:").pack(side="left")
        self.entry_buscar = tk.Entry(frame_act, width=10)
        self.entry_buscar.pack(side="left")
        tk.Button(frame_act, text="Buscar (AVL)", command=self.buscar).pack(side="left")
        tk.Button(frame_act, text="Ver Historial", command=self.ver_historial, bg="#ddddff").pack(side="left", padx=10)
        # --- Lista de Tareas (Visualización) ---
        self.tree = ttk.Treeview(root, columns=("ID", "Desc", "Prio", "Fecha"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Desc", text="Descripción")
        self.tree.heading("Prio", text="Prioridad")
        self.tree.heading("Fecha", text="Fecha")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def actualizar_lista(self):
        # Refresca la vista de tareas activas
        for i in self.tree.get_children():
            self.tree.delete(i)
        tareas = self.gestor.listar_todas()
        for t in tareas:
            self.tree.insert("", "end", values=(t.id, t.descripcion, t.prioridad_str, t.fecha))

    def agregar_tarea(self):
        # Recolecta campos y solicita al gestor agregar tarea
        try:
            id_t = int(self.entry_id.get())
            desc = self.entry_desc.get()
            prio = self.combo_prio.get()
            fecha = datetime.date.today()
            
            ok, msg = self.gestor.agregar(id_t, desc, prio, fecha)
            if ok:
                self.actualizar_lista()
                self.entry_id.delete(0, 'end')
                self.entry_desc.delete(0, 'end')
            else:
                messagebox.showerror("Error", msg)
        except ValueError:
            messagebox.showerror("Error", "El ID debe ser un número entero.")

    def atender(self):
        # Atiende la tarea más prioritaria y actualiza GUI
        tarea = self.gestor.atender_prioritaria()
        if tarea:
            messagebox.showinfo("Tarea Atendida", f"Se atendió: {tarea.descripcion}\n(Prioridad: {tarea.prioridad_str})")
            self.actualizar_lista()
        else:
            messagebox.showinfo("Info", "No hay tareas pendientes.")

    def buscar(self):
        # Busca por ID y muestra resultado
        try:
            id_b = self.entry_buscar.get()
            tarea = self.gestor.buscar(id_b)
            if tarea:
                messagebox.showinfo("Encontrado", str(tarea))
            else:
                messagebox.showwarning("No encontrado", "No existe tarea con ese ID.")
        except:
            pass

    def ver_historial(self):
        # Ventana que muestra las tareas atendidas (historial)
        ventana_h = tk.Toplevel(self.root)
        ventana_h.title("Historial de Tareas Completadas")
        ventana_h.geometry("600x400")

        # Título
        tk.Label(ventana_h, text="Tareas Atendidas", font=("Arial", 12, "bold")).pack(pady=10)

        # Tabla para el historial
        tree_h = ttk.Treeview(ventana_h, columns=("ID", "Desc", "Prio", "Fecha"), show="headings")
        tree_h.heading("ID", text="ID")
        tree_h.heading("Desc", text="Descripción")
        tree_h.heading("Prio", text="Prioridad")
        tree_h.heading("Fecha", text="Fecha")
        
        tree_h.pack(fill="both", expand=True, padx=10, pady=10)

        # Llenar la tabla con los datos del gestor
        for t in self.gestor.historial:
            tree_h.insert("", "end", values=(t.id, t.descripcion, t.prioridad_str, t.fecha))

        tk.Button(ventana_h, text="Cerrar", command=ventana_h.destroy).pack(pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()