
 ProyectoADA---Implementaci-n-de-Colas-de-Prioridad-con-Mont-culos-y-rboles-AVL-para-Indexaci-n

 

Operación,Estructura Usada,Detalle Funcional
Agregar Tarea,Heap y AVL,Inserta en ambas estructuras. 

Maneja el reciclaje de IDs (ver Justificación Técnica).

Atender Prioritaria,Heap,Extrae la tarea con la prioridad más alta.

Buscar Tarea,AVL,Permite la búsqueda eficiente por el ID de la tarea.

Ver Tareas Pendientes,AVL (Recorrido In-order),Muestra las tareas pendientes ordenadas por ID.

Ver Historial,Estructura auxiliar,Muestra las tareas que fueron marcadas como atendidas.


Funcionalidad:

Para anadir una nueva tarea:

1. Ingresar la ID de la tarea (No puede ser igual a una ya existente).

2. anadir una descripcion de la tarea (No obligatorio).

3. Asignar la prioridad de la tarea (Baja, Media, Alta).


Puede buscar una tarea ya existente ingresando su ID en el Entry "Buscar ID" y luego en el boton "Buscar (AVL)"

El boton "Atender Tarea Mas Urgente (Heap)" y se atenderan primero las tareas de mayor prioridad en orden de llegada.

Se puede ver el historial de tareas ya atendidas con el boton "Ver Historial"