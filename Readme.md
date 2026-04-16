# 🔧 Sistema de Gestión de Préstamos de Herramientas

Sistema desarrollado en Python para gestionar el préstamo de herramientas, usuarios, categorías e inventario, con almacenamiento en archivos JSON.

---

## 📋 Tabla de Contenidos

- [Prompts Utilizados con GitHub Copilot](#-prompts-utilizados-con-github-copilot)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Módulos del Sistema](#-módulos-del-sistema)
- [Pruebas de Funciones](#-pruebas-de-funciones)
- [Flujo Completo de Ejemplo](#-flujo-completo-de-ejemplo)
- [Tecnologías](#-tecnologías)

---

## 🤖 Prompts Utilizados con GitHub Copilot

### Prompt 1 — Refactorización del Código

> Usado directamente en Visual Studio Code con GitHub Copilot para limpiar y mejorar el código existente sin cambiar su lógica.

```
Eres un asistente experto en Python. Tienes acceso a todos los archivos de este proyecto.
Tu tarea es REFACTORIZAR el código existente sin cambiar su lógica ni funcionalidad.
NO debes crear nuevos módulos ni archivos. Solo limpiar y mejorar lo que ya existe.

Aplica las siguientes mejoras en TODOS los archivos .py del proyecto:

### 1. ESPACIADO Y FORMATO (PEP 8)
- Agrega espacios alrededor de operadores de asignación: x=1 → x = 1
- Agrega espacio después de comas: f(a,b) → f(a, b)
- Separa funciones con exactamente 2 líneas en blanco
- Elimina líneas en blanco innecesarias dentro de funciones

### 2. NOMBRES DE VARIABLES
- Renombra `id` a `id_buscar`, `id_eliminar` o similar (evitar usar builtin de Python)
- Renombra `dato` en validaciones a nombres más descriptivos: `valor`, `entrada`
- `diccionario` en funciones `guardar_*` → renombrar a `nuevo_registro`

### 3. CONSTANTES DE FALLBACK REPETIDAS
- La cadena 'Clave no encontrada' se repite en cada .get(). Define al inicio de cada archivo:
  CLAVE_NO_ENCONTRADA = 'Clave no encontrada'
  Y reemplaza todas sus apariciones.

### 4. IMPORTS
- Reemplaza `from gestionar_json import *` con imports explícitos:
  from gestionar_json import cargar, guardar, generar_id
- Ordena los imports: stdlib primero, luego módulos locales

### 5. LÓGICA DUPLICADA
- En gestionar_herramienta.py y gestionar_prestamo.py, el bloque de búsqueda por id
  se repite en buscar_*, actualizar_* y eliminar_*. Extrae una función auxiliar privada:
  _buscar_por_id(registros, id_buscar) que retorne el elemento o None.

### 6. STRINGS MULTILÍNEA DE MENÚS
- Los menús con ''' tienen sangría inconsistente. Ajusta usando textwrap.dedent()
  si es necesario.

### 7. COMENTARIOS
- Elimina comentarios vacíos o inútiles como # al final de líneas
- Agrega un docstring breve a cada función si no tiene uno.

### 8. VALIDAR TEXTO (validaciones.py)
- La función validar_texto tiene un try/except que nunca se activa realmente.
  Simplifica eliminando el try/except y dejando solo el while de validación.

### RESTRICCIONES IMPORTANTES:
- NO cambies la lógica de ninguna función
- NO combines ni separes archivos
- NO cambies los nombres de funciones públicas
- NO modifiques la estructura de los diccionarios/JSON
- Mantén los mensajes de usuario exactamente iguales (los prints al usuario)
```

---

### Prompt 2 — Análisis de Pruebas

> Enviado a GitHub Copilot para obtener los casos de prueba esperados por módulo.

```
Prueba todas las funciones y dime el resultado esperado con los parámetros
```

---

## 📁 Estructura del Proyecto

```
proyecto/
│
├── gestionar_json.py        # Carga, guardado y generación de IDs en JSON
├── validaciones.py          # Validación de entradas del usuario
├── transformaciones.py      # Conversión de códigos a textos legibles
├── permisos.py              # Login y control de acceso
│
├── gestionar_categoria.py   # CRUD de categorías
├── gestionar_herramienta.py # CRUD de herramientas
├── gestionar_usuario.py     # CRUD de usuarios
├── gestionar_prestamo.py    # CRUD y gestión de préstamos
├── gestionar_consultas.py   # Reportes y consultas avanzadas
│
├── categorias.json
├── herramientas.json
├── usuarios.json
└── prestamos.json
```

---

## 📦 Módulos del Sistema

| Módulo | Responsabilidad |
|---|---|
| `gestionar_json.py` | Operaciones base sobre archivos JSON |
| `validaciones.py` | Validar entradas de texto, enteros y menús |
| `transformaciones.py` | Convertir códigos numéricos a texto legible |
| `permisos.py` | Control de acceso y login |
| `gestionar_categoria.py` | Alta, baja, búsqueda y modificación de categorías |
| `gestionar_herramienta.py` | Alta, baja, búsqueda y modificación de herramientas |
| `gestionar_usuario.py` | Alta, baja, búsqueda y modificación de usuarios |
| `gestionar_prestamo.py` | Registro, gestión y eliminación de préstamos |
| `gestionar_consultas.py` | Reportes: stock mínimo, historial, herramienta más usada |

---

## 🧪 Pruebas de Funciones

### 1. `gestionar_categoria.py`

| Función | Parámetros | Resultado Esperado |
|---|---|---|
| `guardar_categoria()` | Input: `"Herramientas Jardín"` | Crea categoría con ID autoincremental, guarda en JSON |
| `listar_categoria()` | — | Imprime todas las categorías con ID y nombre |
| `buscar_categoria()` | Input: ID = `1` | Muestra la categoría encontrada o `"NO SE ENCONTRÓ"` |
| `validar_categoria()` | `id_categoria = 1` | Retorna `dict {id, categoria}` o `False` |
| `actualizar_categoria()` | ID=`1`, nuevo nombre=`"Herramientas Electricidad"` | Actualiza nombre en JSON |
| `eliminar_categoria()` | Input: ID = `1` | Elimina categoría y actualiza JSON |

---

### 2. `gestionar_herramienta.py`

| Función | Parámetros | Resultado Esperado |
|---|---|---|
| `guardar_herramienta()` | nombre=`"Taladro"`, categoría=`1`, cantidad=`5`, estado=`1`, precio=`50000` | Crea herramienta con ID autoincremental |
| `listar_herramienta()` | — | Lista todas las herramientas con detalles completos |
| `buscar_herramienta()` | Input: ID = `1` | Muestra detalles de la herramienta encontrada |
| `validar_herramienta()` | `id_herramienta = 1` | Retorna `dict` con datos o `None` |
| `actualizar_herramienta()` | ID=`1`, opción=`1`, nuevo nombre=`"Taladro Inalámbrico"` | Actualiza campo seleccionado |
| `eliminar_herramienta()` | Input: ID = `1` | Elimina herramienta del JSON |

---

### 3. `gestionar_usuario.py`

| Función | Parámetros | Resultado Esperado |
|---|---|---|
| `guardar_usuario()` | nombre=`"Juan"`, apellido=`"García"`, tel=`3001234567`, dirección=`"Calle 5 #10"`, tipo=`1` | Crea usuario con ID autoincremental |
| `listar_usuario()` | — | Lista todos los usuarios registrados |
| `buscar_usuario()` | Input: ID = `1` | Muestra datos del usuario encontrado |
| `validar_usuario()` | `id_usuario = 1` | Retorna `dict` con datos o `None` |
| `actualizar_usuario()` | ID=`1`, opción=`1`, nuevo nombre=`"Carlos"` | Actualiza campo seleccionado |
| `eliminar_usuario()` | Input: ID = `1` | Elimina usuario del JSON |

---

### 4. `gestionar_prestamo.py`

| Función | Parámetros | Resultado Esperado |
|---|---|---|
| `guardar_prestamo()` | usuario=`1`, herramienta=`1`, cantidad=`2`, fecha_inicio=`2026-04-16`, días=`7` | Crea préstamo con estado `"En proceso"` |
| `listar_prestamo()` | — | Muestra todos los préstamos con detalles |
| `consultar_prestamo()` | Input: ID usuario = `1` | Muestra préstamos del usuario específico |
| `buscar_prestamo()` | Input: ID préstamo = `1` | Muestra detalles del préstamo |
| `gestionar_prestamo()` | ID=`1`, opción=`1` (Gestionar) | Si hay stock: estado=`"Aceptada"`, decrementa stock. Si no: `"Rechazada"` |
| `eliminar_prestamo()` | Input: ID = `1` | Elimina préstamo del JSON |

---

### 5. `transformaciones.py`

| Función | Parámetros | Resultado Esperado |
|---|---|---|
| `transformar_estado()` | estado = `1` | Retorna `"Activo"` |
| `transformar_estado()` | estado = `2` | Retorna `"En reparación"` |
| `transformar_estado()` | estado = `3` | Retorna `"Inactiva"` |
| `transformar_tipo()` | tipo = `1` | Retorna `"Residente"` |
| `transformar_tipo()` | tipo = `2` | Retorna `"Administrador"` |
| `solicitar_fecha_inicio()` | año=`2026`, mes=`4`, día=`16` | Retorna `date(2026, 4, 16)` |

---

### 6. `gestionar_consultas.py`

| Función | Parámetros | Resultado Esperado |
|---|---|---|
| `stock_minimo()` | Input: stock = `3` | Muestra herramientas con cantidad ≤ `3` |
| `activos_completados()` | opción = `1` | Muestra préstamos en estado `"En proceso"` |
| `activos_completados()` | opción = `2` | Muestra préstamos `"Aceptada"` o `"Rechazada"` |
| `historial_usuarios()` | Input: ID usuario = `1` | Muestra todos los préstamos del usuario |
| `herramienta_mas_usada()` | — | Imprime conteo de préstamos por herramienta |
| `usuario_mas_usado()` | — | Imprime conteo de préstamos por usuario |

---

### 7. `validaciones.py`

| Función | Parámetros | Resultado Esperado |
|---|---|---|
| `validar_entero()` | Input: `"50"` | Retorna `50` |
| `validar_entero()` | Input: `"-5"` | Pide reintentar (rechaza negativos) |
| `validar_entero()` | Input: `"abc"` | Muestra error, pide reintentar |
| `validar_texto()` | Input: `"Juan"`, min=`1`, max=`20` | Retorna `"Juan"` |
| `validar_texto()` | Input: `""` (vacío), min=`1`, max=`20` | Pide reintentar |
| `validar_menu()` | Input: `"3"`, min=`1`, max=`6` | Retorna `3` |
| `validar_menu()` | Input: `"10"`, min=`1`, max=`6` | Pide reintentar |

---

### 8. `permisos.py`

| Función | Parámetros | Resultado Esperado |
|---|---|---|
| `login()` | opción=`1`, contraseña=`"admin123"` | Retorna `"admin"` |
| `login()` | opción=`1`, contraseña incorrecta | Mensaje de error, reinicia login |
| `login()` | opción=`2`, contraseña=`"residente123"` | Retorna `"residente"` |
| `login()` | opción=`3` | Muestra despedida y termina |

---

### 9. `gestionar_json.py`

| Función | Parámetros | Resultado Esperado |
|---|---|---|
| `cargar()` | `nombre_archivo="categorias.json"` | Retorna lista del JSON o `[]` si no existe |
| `guardar()` | `nombre="test.json"`, `datos=[{id:1, nombre:"Test"}]` | Crea/actualiza archivo JSON con `indent=4` |
| `generar_id()` | `datos=[]` | Retorna `1` |
| `generar_id()` | `datos=[{id:1}, {id:2}]` | Retorna `3` |

---

## 🔄 Flujo Completo de Ejemplo

```python
# 1. Crear categoría
Input:  "Herramientas Jardín"
Output: ID = 1 → categorias.json actualizado

# 2. Crear herramienta
Input:  nombre="Taladro", categoría=1, cantidad=5, estado=Activa, precio=50000
Output: ID = 1 → herramientas.json actualizado

# 3. Crear usuario
Input:  "Juan García", tel=3001234567, dirección="Calle 5", tipo=Residente
Output: ID = 1 → usuarios.json actualizado

# 4. Crear préstamo
Input:  usuario=1, herramienta=1, cantidad=2, días=7
Output: ID = 1 → prestamos.json con estado = "En proceso"

# 5. Gestionar préstamo
Input:  prestamo=1, opción=Gestionar
Output: estado = "Aceptada", herramienta.cantidad = 3, observaciones = aprobado
```

---

## 🛠️ Tecnologías

- **Lenguaje:** Python 3.x
- **Almacenamiento:** JSON (sin base de datos externa)
- **Herramienta de desarrollo:** Visual Studio Code + GitHub Copilot
- **Estilo de código:** PEP 8