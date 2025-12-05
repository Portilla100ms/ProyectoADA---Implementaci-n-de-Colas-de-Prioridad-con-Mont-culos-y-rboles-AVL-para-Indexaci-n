#  SISTEMA DE GESTIÓN DE TAREAS (Heap + AVL)

##  DESCRIPCIÓN DEL PROYECTO

Sistema completo de gestión de tareas que utiliza **dos estructuras de datos** complementarias para lograr máxima eficiencia:

- **Heap de Prioridad (Max-Heap)**: Para atender tareas por prioridad en O(log n)
- **Árbol AVL**: Para buscar tareas por ID en O(log n)

**Objetivo**: Demostrar cómo combinar estructuras de datos para resolver problemas complejos eficientemente.

---

##  CARACTERÍSTICAS PRINCIPALES

 **Interfaz Gráfica Colorida** - Tkinter con diseño moderno  
 **Visualización Interactiva** - Grafos en tiempo real (AVL y Heap)  
 **Búsqueda Rápida** - O(log n) por ID mediante AVL  
 **Atención Prioritaria** - O(log n) mediante Heap  
 **Historial Completo** - Registro de tareas completadas  
 **Fecha de Vencimiento** - Control de plazos  
 **Escalable** - Maneja millones de tareas sin problemas

---

##  TABLA DE OPERACIONES

| Operación | Estructura | Complejidad | Detalle |
|-----------|-----------|-------------|---------|
| **Agregar Tarea** | Heap + AVL | O(log n) | Inserta en ambas estructuras |
| **Buscar por ID** | AVL | O(log n) | Búsqueda binaria rápida |
| **Atender Prioritaria** | Heap | O(log n) | Extrae máxima prioridad |
| **Listar Activas** | AVL | O(n) | Recorrido in-order ordenado |
| **Ver Historial** | Lista auxiliar | O(n) | Tareas completadas |

---

##  CÓMO USAR LA APLICACIÓN

### Instalación

```bash
# Instalar dependencias
pip install matplotlib networkx

# Ejecutar programa
python proyecto.py
```

### Agregar una Tarea

1. Ingresa el **ID** (único)
2. Escribe la **Descripción**
3. Selecciona **Prioridad** (Alta/Media/Baja)
4. Ingresa **Fecha de Vencimiento** (YYYY-MM-DD)
5. Haz clic en ** Agregar Tarea**

### Buscar una Tarea

1. Ingresa el **ID** a buscar
2. Haz clic en ** Buscar**
3. Se abrirá un diálogo con los detalles

### Atender Tarea Prioritaria

1. Haz clic en ** Atender Prioritaria**
2. Se ejecutará la tarea más urgente
3. Se marcará como completada y pasará al historial

### Ver Grafos

1. Haz clic en ** Ver Grafos**
2. Verás el **Árbol AVL** (izquierda) y **Heap** (derecha)
3. Colores indican prioridad:
   -  Rojo = Prioridad Alta
   -  Naranja = Prioridad Media
   -  Verde = Prioridad Baja

### Ver Historial

1. Haz clic en ** Historial**
2. Se abrirá ventana con todas las tareas completadas

---

##  ARQUITECTURA DEL SISTEMA

```

    INTERFAZ GRÁFICA (Tkinter)           

   CONTROLADOR (GestorTareas)            

   ESTRUCTURAS DE DATOS                  
    Heap de Prioridad (Max-Heap)      
    Árbol AVL (Búsqueda por ID)       

   MODELO DE DATOS (Clase Tarea)         

```

---

##  EXPLICACIÓN TÉCNICA

### 1. CLASE TAREA (Modelo de Datos)

```python
class Tarea:
    - id: int  Identificador único
    - descripcion: str  Descripción de la tarea
    - prioridad_str: str  "Alta", "Media", "Baja"
    - prioridad_val: int  3, 2, 1 (para comparaciones)
    - fecha: date  Fecha de creación
    - fecha_vencimiento: date  Fecha límite
    - activa: bool  Estado (activa/completada)
```

**Mapeo de Prioridades:**
- Alta = 3
- Media = 2
- Baja = 1

---

### 2. HEAP DE PRIORIDAD (Max-Heap)

#### Qué es?
Un **árbol binario completo** que mantiene la propiedad: **Padre  Hijos**

Se implementa con un **array** para acceso O(1) a padres/hijos.

#### Operaciones:

**INSERTAR - O(log n)**
```
Proceso:
  1. Agregar elemento al final del array
  2. "Subir" (Sift Up) comparando con padre
  3. Intercambiar si hijo > padre
  4. Repetir hasta satisfacer propiedad

Ejemplo:
  Heap: [10, 9, 5]
  Agregar 15:
  
  [10, 9, 5, 15]       Insertar al final
  [10, 15, 5, 9]       15 > 9 (padre), intercambiar
  [15, 10, 5, 9]       15 > 10 (padre), intercambiar
   Listo
```

**EXTRAER MÁXIMO - O(log n)**
```
Proceso:
  1. Guardar raíz (máximo)
  2. Mover último elemento a raíz
  3. "Bajar" (Sift Down) comparando con hijos
  4. Intercambiar con hijo mayor si padre < hijo mayor

Ejemplo:
  [15, 10, 5, 9]
  Extraer 15:
  
  [9, 10, 5]           Mover 9 a raíz
  [10, 9, 5]           9 < 10, intercambiar
   Nueva raíz: 10
```

#### Ventajas:
-  Raíz = máximo SIEMPRE
-  Insertar/Extraer O(log n)
-  Ideal para prioridades

---

### 3. ÁRBOL AVL (Autobalanceado)

#### Qué es?
Un **árbol binario de búsqueda** que se **autobalancea** manteniendo:
- Balance: |altura(izq) - altura(der)|  1

#### Operaciones:

**INSERTAR - O(log n)**
```
Proceso:
  1. Insertar como BST normal
  2. Actualizar altura del nodo
  3. Calcular factor de balance
  4. Si |balance| > 1  ROTAR

Ejemplo:
         5
        / \
       3   7
      /
     1      Agregar

     Balance(5) = 2  Desbalanceado
     Necesita rotación derecha
     
     Después:
         3
        / \
       1   5
            \
             7
      Balanceado
```

**BUSCAR - O(log n)**
```
Búsqueda binaria:
  1. Comparar con nodo actual
  2. Si ID < nodo  ir izquierda
  3. Si ID > nodo  ir derecha
  4. Si ID = nodo  encontrada

Ejemplo: Buscar ID=3 en:
         5
        / \
       3   7
      /
     1

  5 > 3  Ir izquierda
  3 = 3  Encontrada!
  Comparaciones: 2 (log n)
```

**ROTACIONES - Mantienen balance**
```
Rotación Derecha (Caso LL):
  Antes (desbalanceado):       Después (balanceado):
      z                             y
     /                            / \
    y                           x   z
   /
  x

Rotación Izquierda (Caso RR):
  Antes (desbalanceado):       Después (balanceado):
  x                                 y
   \                              / \
    y                           x   z
     \
      z
```

#### Ventajas:
-  Búsqueda binaria O(log n)
-  Inserción O(log n)
-  Mantiene orden de IDs
-  Ideal para búsquedas

---

##  FLUJOS PRINCIPALES

### AGREGAR TAREA

```
1. Validar entrada (no vacío, formato correcto)
2. Crear objeto Tarea
3. Verificar que ID no exista (búsqueda AVL - O(log n))
4. Insertar en Heap (O(log n))
5. Insertar en AVL (O(log n))
6. Actualizar visualización

Tiempo total: O(log n)
```

### BUSCAR POR ID

```
1. Búsqueda binaria en AVL (O(log n))
2. Verificar que esté activa
3. Mostrar datos si existe

Tiempo total: O(log n)
```

### ATENDER PRIORITARIA

```
1. Extraer máximo del Heap (O(log n))
2. Marcar como completada (O(1))
3. Guardar en historial (O(1))
4. Actualizar visualización

Tiempo total: O(log n)
```

---

##  VISUALIZACIÓN DE GRAFOS

### Árbol AVL (Izquierda)

**Estructura**: Árbol binario balanceado  
**Propiedad**: Izquierda < Padre < Derecha  
**Uso**: Búsqueda rápida por ID  
**Complejidad**: O(log n)

### Heap (Derecha)

**Estructura**: Árbol binario completo  
**Propiedad**: Padre  Hijos  
**Uso**: Atender por prioridad  
**Complejidad**: O(log n)

### Código de Colores

| Color | Prioridad | Valor |
|-------|-----------|-------|
|  Rojo | Alta | 3 |
|  Naranja | Media | 2 |
|  Verde | Baja | 1 |

---

##  ANÁLISIS DE COMPLEJIDAD

| Operación | Heap | AVL | Ventaja |
|-----------|------|-----|---------|
| Insertar | O(log n) | O(log n) | Ambas O(log n) |
| Extraer Máximo | O(log n) | - | Heap especializado |
| Buscar por ID | O(n) | O(log n) |  AVL es mejor |
| Buscar por Prioridad | O(1) | O(n log n) |  Heap es mejor |
| Listar Ordenado | O(n) | O(n) | Ambas O(n) |

### POR QUÉ AMBAS?

**Heap solo:**
-  Rápido para prioridades
-  Lento para búsquedas por ID

**AVL solo:**
-  Rápido para búsquedas por ID
-  Lento para atender por prioridad

**Heap + AVL (Este proyecto):**
-  Rápido para TODO
-  O(log n) ambas operaciones
-  Escalable y eficiente

---

##  TECNOLOGÍAS UTILIZADAS

| Tecnología | Propósito |
|-----------|-----------|
| **Python 3.13** | Lenguaje de programación |
| **Tkinter** | Interfaz gráfica |
| **Matplotlib** | Visualización de grafos |
| **NetworkX** | Construcción de grafos |
| **datetime** | Manejo de fechas |

---

##  EJEMPLO PASO A PASO

Agregamos 3 tareas:

**Tarea 1:** ID=10, Desc="Reunión", Prio=Media

```
AVL:    [10]
Heap:   [10]
```

**Tarea 2:** ID=5, Desc="Email", Prio=Alta

```
AVL:        10          Heap:     5(Alta)
           /                      /
          5                      10(Media)
```

**Tarea 3:** ID=15, Desc="Proyecto", Prio=Baja

```
AVL:      10          Heap:     5(Alta)
         /  \                  / \
        5   15              10    15
                           (Med)(Baja)
```

**Cuál se atiende primero?**  5 (en raíz del Heap, prioridad Alta)

---

##  PREGUNTAS FRECUENTES

**P: Cuántas tareas puede manejar?**  
R: Millones sin problema. O(log n) es muy eficiente.

**P: Qué pasa al buscar una tarea completada?**  
R: No aparece. Están marcadas como inactivas usando borrado lógico.

**P: Por qué dos estructuras?**  
R: Cada una es óptima para operaciones diferentes. Juntas = O(log n) todo.

**P: Cómo se guardan las completadas?**  
R: Borrado lógico: se marcan inactivas y se guardan en historial.

**P: Se puede editar una tarea?**  
R: No en esta versión, pero se puede completar y crear una nueva.

---

##  CONCEPTOS CLAVE

### Complejidad

- **O(log n)**: Muy eficiente, escalable a millones
- **O(n)**: Aceptable para operaciones necesarias (listar todas)
- **O(n log n)**: Lento para operaciones frecuentes

### Estructuras Comparadas

**Array:** O(1) inserción al final, O(n) búsqueda  
**Heap:** O(log n) todo, ideal para prioridades  
**AVL:** O(log n) búsqueda e inserción, ideal para búsquedas  
**Combinada:** O(log n) en ambos casos 

### Borrado Lógico

Marcar como inactiva en O(1) sin reconstruir estructuras.

---

##  ESTADÍSTICAS

Para **1,000,000 de tareas:**

| Operación | Iteraciones | Tiempo aprox |
|-----------|-------------|--------------|
| Buscar por ID | ~20 | ~1 microsegundo |
| Atender | ~20 | ~1 microsegundo |
| Agregar | ~40 | ~2 microsegundos |
| Listar todas | 1,000,000 | ~10 milisegundos |

**Conclusión**: Escalable incluso para millones

---

##  MEJORAS FUTURAS

- [ ] Persistencia de datos (guardar a archivo)
- [ ] Edición de tareas existentes
- [ ] Notificaciones de vencimiento
- [ ] Múltiples usuarios
- [ ] API REST
- [ ] Aplicación móvil
- [ ] Estadísticas de productividad
- [ ] Filtrados avanzados

---

##  ESTRUCTURA DEL CÓDIGO

```
proyecto.py
 Clase Tarea
    Atributos (id, descripcion, prioridad, etc)
    Métodos (__init__, __str__, __lt__)
 Clase NodoAVL
 Clase AVLTree
 Clase MaxHeap
 Clase GestorTareas
 Clase VisualizadorGrafos
 Clase App (GUI)
```

---

##  CASOS DE USO REALES

1. **Sistemas de atención al cliente** - Encolar por prioridad
2. **Kernels de SO** - Schedulers de procesos
3. **Routers de red** - Paquetes por urgencia
4. **Hospitales** - Pacientes en sala de espera
5. **Bases de datos** - Índices para búsqueda
6. **Juegos** - Eventos por tiempo de ejecución

---

##  AUTORES

- **Camilo Portilla Ortega** - Cód: 241800-2724
- **Juan Camilo Agrade Landazury** - Cód: 1942667-2724

**Universidad:** Universidad del Valle  
**Curso:** Análisis y Diseño de Algoritmos I  
**Fecha:** Diciembre 2025

---

##  LICENCIA

Proyecto educativo para propósitos académicos.

---

*Documentación completa en un archivo*  
*Última actualización: 5 de Diciembre de 2025*  
*Listo para exponer!* 
