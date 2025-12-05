#   UNIVERSIDAD DEL VALLLE
#   CURSO: ANALISIS Y DISENO DE ALGORITMOS I

#   AUTORES: CAMILO PORTILLA ORTEGA; COD: 241800-2724
#            JUAN CAMILO AGRADE LANDAZURY; COD: 1942667 - 2724

#   LEER EL READ.ME PARA ENTENDER COMO FUNCICIONA EL CODIGO

import tkinter as tk
from tkinter import messagebox, ttk
import datetime
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import networkx as nx
import os

# ==========================================
# 1. CLASE TAREA (Modelo de Datos)
# ==========================================
class Tarea:
    def __init__(self, id_tarea, descripcion, prioridad, fecha, fecha_vencimiento):
        # Identificador, descripción, prioridad (string y valor numérico), fecha y fecha de vencimiento
        self.id = int(id_tarea)
        self.descripcion = descripcion
        # Convertimos prioridad a número para el Heap: Alta=3, Media=2, Baja=1
        self.prioridad_str = prioridad
        self.prioridad_val = self._asignar_valor_prioridad(prioridad)
        self.fecha = fecha
        self.fecha_vencimiento = fecha_vencimiento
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
        return f"ID: {self.id} | {self.descripcion} | Prio: {self.prioridad_str} | Fecha: {self.fecha} | Vencimiento: {self.fecha_vencimiento}"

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

    def agregar(self, id, desc, prio, fecha, fecha_vencimiento):
        # Verifica existencia por AVL antes de agregar
        if self.avl.buscar(self.raiz_avl, int(id)):
            return False, "ID ya existe"
        
        nueva = Tarea(id, desc, prio, fecha, fecha_vencimiento)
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
# 5. VISUALIZADOR DE GRAFOS
# ==========================================
class VisualizadorGrafos:
    @staticmethod
    def construir_grafo_avl(nodo, graph=None, pos=None, contador=[0], x=0, y=0, layer=1):
        """Construye un grafo networkx del árbol AVL"""
        if graph is None:
            graph = nx.DiGraph()
            pos = {}
        
        if not nodo:
            return graph, pos
        
        node_id = f"avl_{nodo.tarea.id}"
        label = f"{nodo.tarea.id}"
        graph.add_node(node_id, label=label, prioridad=nodo.tarea.prioridad_val)
        pos[node_id] = (x, y)
        
        # Calcular posiciones de hijos
        offset = 2 / layer
        if nodo.izquierda:
            child_id_izq = f"avl_{nodo.izquierda.tarea.id}"
            graph.add_edge(node_id, child_id_izq)
            VisualizadorGrafos.construir_grafo_avl(nodo.izquierda, graph, pos, contador, x - offset, y - 1, layer + 1)
        
        if nodo.derecha:
            child_id_der = f"avl_{nodo.derecha.tarea.id}"
            graph.add_edge(node_id, child_id_der)
            VisualizadorGrafos.construir_grafo_avl(nodo.derecha, graph, pos, contador, x + offset, y - 1, layer + 1)
        
        return graph, pos
    
    @staticmethod
    def construir_grafo_heap(heap_list):
        """Construye un grafo networkx del heap"""
        graph = nx.DiGraph()
        pos = {}
        
        for i, tarea in enumerate(heap_list):
            node_id = f"heap_{i}"
            label = f"{tarea.id}"
            graph.add_node(node_id, label=label, prioridad=tarea.prioridad_val)
            
            # Calcular posición en forma de árbol binario completo
            depth = int(i.bit_length() - 1) if i > 0 else 0
            pos_en_nivel = i - (2 ** depth - 1)
            x = pos_en_nivel - (2 ** (depth - 1) if depth > 0 else 0)
            y = -depth
            pos[node_id] = (x, y)
            
            # Agregar arista con padre
            if i > 0:
                padre_idx = (i - 1) // 2
                padre_id = f"heap_{padre_idx}"
                graph.add_edge(padre_id, node_id)
        
        return graph, pos
    
    @staticmethod
    def dibujar_avl(ax, nodo):
        """Dibuja el árbol AVL en un matplotlib axis"""
        if not nodo:
            ax.text(0.5, 0.5, "No hay tareas en el AVL", 
                   ha='center', va='center', fontsize=12, color='gray')
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')
            return
        
        graph, pos = VisualizadorGrafos.construir_grafo_avl(nodo)
        
        # Colorear nodos por prioridad
        colors = []
        for node in graph.nodes():
            prio = graph.nodes[node].get('prioridad', 2)
            if prio == 3:
                colors.append('#e74c3c')  # Rojo - Alta
            elif prio == 2:
                colors.append('#f39c12')  # Naranja - Media
            else:
                colors.append('#2ecc71')  # Verde - Baja
        
        nx.draw_networkx_nodes(graph, pos, ax=ax, node_color=colors, node_size=800, node_shape='o')
        nx.draw_networkx_edges(graph, pos, ax=ax, edge_color='gray', arrows=True, arrowsize=20, width=2)
        
        # Etiquetas
        labels = {node: graph.nodes[node]['label'] for node in graph.nodes()}
        nx.draw_networkx_labels(graph, pos, labels, ax=ax, font_size=9, font_weight='bold')
        
        ax.set_title("Árbol AVL (Búsqueda por ID)", fontsize=12, fontweight='bold', color='#e74c3c')
        ax.axis('off')
    
    @staticmethod
    def dibujar_heap(ax, heap_list):
        """Dibuja el heap en un matplotlib axis"""
        if not heap_list:
            ax.text(0.5, 0.5, "No hay tareas en el Heap", 
                   ha='center', va='center', fontsize=12, color='gray')
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')
            return
        
        graph, pos = VisualizadorGrafos.construir_grafo_heap(heap_list)
        
        # Colorear nodos por prioridad
        colors = []
        for node in graph.nodes():
            prio = graph.nodes[node].get('prioridad', 2)
            if prio == 3:
                colors.append('#e74c3c')  # Rojo - Alta
            elif prio == 2:
                colors.append('#f39c12')  # Naranja - Media
            else:
                colors.append('#2ecc71')  # Verde - Baja
        
        nx.draw_networkx_nodes(graph, pos, ax=ax, node_color=colors, node_size=600, node_shape='o')
        nx.draw_networkx_edges(graph, pos, ax=ax, edge_color='gray', arrows=True, arrowsize=15, width=1.5)
        
        # Etiquetas
        labels = {node: graph.nodes[node]['label'] for node in graph.nodes()}
        nx.draw_networkx_labels(graph, pos, labels, ax=ax, font_size=8, font_weight='bold')
        
        ax.set_title("Heap de Prioridad (Max-Heap)", fontsize=12, fontweight='bold', color='#9b59b6')
        ax.axis('off')

# ==========================================
# 5. INTERFAZ GRÁFICA (GUI)
# ==========================================
class App:
    def __init__(self, root):
        # Inicializa gestor y ventana principal
        self.gestor = GestorTareas()
        self.root = root
        self.root.title("Sistema de Gestión de Tareas (Heap + AVL)")
        self.root.geometry("1200x750")
        self.root.configure(bg="#f0f0f0")
        
        # Colores personalizados
        self.color_header = "#e74c3c"
        self.color_primary = "#3498db"
        self.color_success = "#2ecc71"
        self.color_warning = "#f39c12"
        self.color_light = "#ecf0f1"
        
        # Crear marco principal con fondo
        self.main_frame = tk.Frame(root, bg="#ffffff")
        self.main_frame.pack(fill="both", expand=True)
        
        # Header con logo
        self.crear_header()
        
        # --- Panel de Entrada ---
        frame_in = tk.LabelFrame(self.main_frame, text="Nueva Tarea", font=("Arial", 11, "bold"),
                                 bg=self.color_light, fg=self.color_header, padx=10, pady=10)
        frame_in.pack(fill="x", padx=15, pady=10)

        tk.Label(frame_in, text="ID:", bg=self.color_light, font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w")
        self.entry_id = tk.Entry(frame_in, width=10, font=("Arial", 10), relief="solid", borderwidth=2)
        self.entry_id.grid(row=0, column=1, padx=5)

        tk.Label(frame_in, text="Descripción:", bg=self.color_light, font=("Arial", 10, "bold")).grid(row=0, column=2, sticky="w")
        self.entry_desc = tk.Entry(frame_in, width=25, font=("Arial", 10), relief="solid", borderwidth=2)
        self.entry_desc.grid(row=0, column=3, padx=5)

        tk.Label(frame_in, text="Prioridad:", bg=self.color_light, font=("Arial", 10, "bold")).grid(row=0, column=4, sticky="w")
        self.combo_prio = ttk.Combobox(frame_in, values=["Alta", "Media", "Baja"], width=10, font=("Arial", 10))
        self.combo_prio.current(1)
        self.combo_prio.grid(row=0, column=5, padx=5)
        
        tk.Label(frame_in, text="Vencimiento:", bg=self.color_light, font=("Arial", 10, "bold")).grid(row=1, column=0, sticky="w", pady=10)
        self.entry_vencimiento = tk.Entry(frame_in, width=15, font=("Arial", 10), relief="solid", borderwidth=2)
        self.entry_vencimiento.insert(0, "YYYY-MM-DD")
        self.entry_vencimiento.grid(row=1, column=1, padx=5)

        btn_agregar = tk.Button(frame_in, text="✓ Agregar Tarea", command=self.agregar_tarea, 
                               bg=self.color_success, fg="white", font=("Arial", 10, "bold"),
                               relief="raised", padx=15, pady=5, cursor="hand2")
        btn_agregar.grid(row=1, column=3, padx=5, columnspan=2)

        # --- Panel de Acciones ---
        frame_act = tk.Frame(self.main_frame, bg=self.color_light, padx=10, pady=10)
        frame_act.pack(fill="x", padx=15, pady=5)
        
        btn_atender = tk.Button(frame_act, text="⚡ Atender Prioritaria", command=self.atender, 
                               bg=self.color_header, fg="white", font=("Arial", 10, "bold"),
                               relief="raised", padx=15, pady=8, cursor="hand2")
        btn_atender.pack(side="left", padx=10)
        
        tk.Label(frame_act, text="Buscar ID:", bg=self.color_light, font=("Arial", 10, "bold")).pack(side="left", padx=5)
        self.entry_buscar = tk.Entry(frame_act, width=12, font=("Arial", 10), relief="solid", borderwidth=2)
        self.entry_buscar.pack(side="left", padx=5)
        
        btn_buscar = tk.Button(frame_act, text="🔍 Buscar", command=self.buscar,
                              bg=self.color_primary, fg="white", font=("Arial", 10, "bold"),
                              relief="raised", padx=12, pady=6, cursor="hand2")
        btn_buscar.pack(side="left", padx=5)
        
        btn_historial = tk.Button(frame_act, text="📋 Historial", command=self.ver_historial,
                                 bg=self.color_warning, fg="white", font=("Arial", 10, "bold"),
                                 relief="raised", padx=12, pady=6, cursor="hand2")
        btn_historial.pack(side="left", padx=10)
        
        btn_grafos = tk.Button(frame_act, text="📊 Ver Grafos", command=self.mostrar_grafos,
                              bg="#9b59b6", fg="white", font=("Arial", 10, "bold"),
                              relief="raised", padx=12, pady=6, cursor="hand2")
        btn_grafos.pack(side="left", padx=10)
        
        # --- Tabs para Tabla y Grafos ---
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(fill="both", expand=True, padx=15, pady=10)
        
        # Tab 1: Tabla
        frame_tabla_tab = tk.Frame(self.notebook, bg=self.color_light)
        self.notebook.add(frame_tabla_tab, text="📋 Tabla")
        
        self.tree = ttk.Treeview(frame_tabla_tab, columns=("ID", "Desc", "Prio", "Fecha", "Vencimiento"), show="headings", height=15)
        self.tree.heading("ID", text="ID")
        self.tree.heading("Desc", text="Descripción")
        self.tree.heading("Prio", text="Prioridad")
        self.tree.heading("Fecha", text="Fecha Creación")
        self.tree.heading("Vencimiento", text="Fecha Vencimiento")
        
        self.tree.column("ID", width=40)
        self.tree.column("Desc", width=350)
        self.tree.column("Prio", width=80)
        self.tree.column("Fecha", width=120)
        self.tree.column("Vencimiento", width=120)
        
        # Estilo de la tabla
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview", font=("Arial", 10), rowheight=25)
        style.configure("Treeview.Heading", font=("Arial", 10, "bold"), background=self.color_primary, foreground="white")
        style.map('Treeview', background=[('selected', self.color_header)])
        
        self.tree.pack(fill="both", expand=True, side="left", padx=10, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla_tab, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side="right", fill="y", padx=(0, 10), pady=10)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Tab 2: Grafos
        self.frame_grafos_tab = tk.Frame(self.notebook, bg="#f0f0f0")
        self.notebook.add(self.frame_grafos_tab, text="📊 Visualización")
        
        tk.Label(self.frame_grafos_tab, text="Selecciona una visualización en el botón 'Ver Grafos'",
                font=("Arial", 12), bg="#f0f0f0", fg="#7f8c8d").pack(pady=20)
        
        self.actualizar_lista()
    
    def crear_header(self):
        """Crea el header con logo y título"""
        header_frame = tk.Frame(self.main_frame, bg=self.color_header, height=100)
        header_frame.pack(fill="x", padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        titulo = tk.Label(header_frame, text="📌 SISTEMA DE GESTIÓN DE TAREAS", 
                         font=("Arial", 16, "bold"), bg=self.color_header, fg="white")
        titulo.pack(pady=15)
        
        subtitulo = tk.Label(header_frame, text="Heap de Prioridad + Árbol AVL para Indexación", 
                            font=("Arial", 10), bg=self.color_header, fg="#ecf0f1")
        subtitulo.pack(pady=5)

    def actualizar_lista(self):
        # Refresca la vista de tareas activas
        for i in self.tree.get_children():
            self.tree.delete(i)
        tareas = self.gestor.listar_todas()
        for t in tareas:
            self.tree.insert("", "end", values=(t.id, t.descripcion, t.prioridad_str, t.fecha, t.fecha_vencimiento))

    def agregar_tarea(self):
        # Recolecta campos y solicita al gestor agregar tarea
        try:
            id_t = int(self.entry_id.get())
            desc = self.entry_desc.get()
            prio = self.combo_prio.get()
            fecha_venc = self.entry_vencimiento.get()
            
            # Validar que la descripción no esté vacía
            if not desc.strip():
                messagebox.showerror("Error", "La descripción no puede estar vacía.")
                return
            
            # Validar formato de fecha de vencimiento
            try:
                datetime.datetime.strptime(fecha_venc, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror("Error", "Formato de fecha inválido. Use YYYY-MM-DD")
                return
            
            fecha = datetime.date.today()
            ok, msg = self.gestor.agregar(id_t, desc, prio, fecha, fecha_venc)
            if ok:
                self.actualizar_lista()
                self.entry_id.delete(0, 'end')
                self.entry_desc.delete(0, 'end')
                self.entry_vencimiento.delete(0, 'end')
                self.entry_vencimiento.insert(0, "YYYY-MM-DD")
                messagebox.showinfo("Éxito", msg)
            else:
                messagebox.showerror("Error", msg)
        except ValueError:
            messagebox.showerror("Error", "El ID debe ser un número entero.")

    def atender(self):
        # Atiende la tarea más prioritaria y actualiza GUI
        tarea = self.gestor.atender_prioritaria()
        if tarea:
            messagebox.showinfo("✓ Tarea Atendida", 
                              f"Completada: {tarea.descripcion}\n\nPrioridad: {tarea.prioridad_str}\nVencimiento: {tarea.fecha_vencimiento}")
            self.actualizar_lista()
        else:
            messagebox.showinfo("ℹ️ Información", "No hay tareas pendientes.")

    def buscar(self):
        # Busca por ID y muestra resultado
        try:
            id_b = self.entry_buscar.get()
            if not id_b.strip():
                messagebox.showwarning("Advertencia", "Ingrese un ID para buscar.")
                return
            tarea = self.gestor.buscar(id_b)
            if tarea:
                messagebox.showinfo("✓ Encontrado", str(tarea))
            else:
                messagebox.showwarning("✗ No encontrado", "No existe tarea con ese ID o fue completada.")
        except Exception as e:
            messagebox.showerror("Error", f"Error en la búsqueda: {str(e)}")

    def ver_historial(self):
        # Ventana que muestra las tareas atendidas (historial)
        ventana_h = tk.Toplevel(self.root)
        ventana_h.title("Historial de Tareas Completadas")
        ventana_h.geometry("700x450")
        ventana_h.configure(bg="#f0f0f0")

        # Header del historial
        header_h = tk.Frame(ventana_h, bg="#e74c3c", height=60)
        header_h.pack(fill="x")
        header_h.pack_propagate(False)
        
        tk.Label(header_h, text="📋 HISTORIAL DE TAREAS COMPLETADAS", 
                font=("Arial", 13, "bold"), bg="#e74c3c", fg="white").pack(pady=15)

        # Tabla para el historial
        frame_tabla = tk.Frame(ventana_h, bg="#ecf0f1", padx=10, pady=10)
        frame_tabla.pack(fill="both", expand=True)
        
        tree_h = ttk.Treeview(frame_tabla, columns=("ID", "Desc", "Prio", "Fecha", "Vencimiento"), show="headings", height=12)
        tree_h.heading("ID", text="ID")
        tree_h.heading("Desc", text="Descripción")
        tree_h.heading("Prio", text="Prioridad")
        tree_h.heading("Fecha", text="Fecha Creación")
        tree_h.heading("Vencimiento", text="Vencimiento")
        
        tree_h.column("ID", width=40)
        tree_h.column("Desc", width=240)
        tree_h.column("Prio", width=80)
        tree_h.column("Fecha", width=110)
        tree_h.column("Vencimiento", width=110)
        
        tree_h.pack(fill="both", expand=True, side="left")
        
        # Scrollbar
        scrollbar_h = ttk.Scrollbar(frame_tabla, orient="vertical", command=tree_h.yview)
        scrollbar_h.pack(side="right", fill="y")
        tree_h.configure(yscrollcommand=scrollbar_h.set)

        # Llenar la tabla con los datos del gestor
        for t in self.gestor.historial:
            tree_h.insert("", "end", values=(t.id, t.descripcion, t.prioridad_str, t.fecha, t.fecha_vencimiento))

        # Botones de acción
        frame_botones = tk.Frame(ventana_h, bg="#f0f0f0", pady=10)
        frame_botones.pack(fill="x")
        
        tk.Button(frame_botones, text="✓ Cerrar", command=ventana_h.destroy,
                 bg="#3498db", fg="white", font=("Arial", 10, "bold"),
                 relief="raised", padx=20, pady=8, cursor="hand2").pack(side="right", padx=10)
    
    def mostrar_grafos(self):
        """Muestra los grafos del AVL y Heap en la ventana de visualización"""
        if not self.gestor.raiz_avl and not self.gestor.heap.heap:
            messagebox.showwarning("Advertencia", "No hay tareas para visualizar.")
            return
        
        # Limpiar el frame de grafos
        for widget in self.frame_grafos_tab.winfo_children():
            widget.destroy()
        
        # Crear figura con dos subplots
        fig = Figure(figsize=(12, 5), dpi=100)
        ax1 = fig.add_subplot(121)
        ax2 = fig.add_subplot(122)
        
        # Dibujar AVL
        VisualizadorGrafos.dibujar_avl(ax1, self.gestor.raiz_avl)
        
        # Dibujar Heap
        VisualizadorGrafos.dibujar_heap(ax2, self.gestor.heap.heap)
        
        # Ajustar espacios
        fig.tight_layout()
        
        # Incrustar en tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.frame_grafos_tab)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
        
        # Frame de información
        frame_info = tk.Frame(self.frame_grafos_tab, bg="#ecf0f1", height=60)
        frame_info.pack(fill="x", padx=10, pady=5)
        frame_info.pack_propagate(False)
        
        info_texto = f"✓ AVL: {self._contar_nodos(self.gestor.raiz_avl)} nodos | Heap: {len(self.gestor.heap.heap)} elementos"
        tk.Label(frame_info, text=info_texto, font=("Arial", 10), bg="#ecf0f1", fg="#27ae60").pack(pady=10)
        
        self.notebook.select(self.frame_grafos_tab)
    
    @staticmethod
    def _contar_nodos(nodo):
        """Cuenta los nodos del AVL"""
        if not nodo:
            return 0
        return 1 + App._contar_nodos(nodo.izquierda) + App._contar_nodos(nodo.derecha)

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()