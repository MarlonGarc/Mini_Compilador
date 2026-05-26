# Guía Rápida - GUI KALX Compilador v1.0

## Inicio Rápido

### Opción 1: Abrir GUI (Recomendado)
```bash
python compilador.py
```
Se abrirá una ventana con editor integrado y panel de resultados.

### Opción 2: Compilar archivo directo
```bash
python compilador.py archivo.klx
```
Muestra resultados en la consola.

---

## Interfaz Gráfica - Explicación

### 📝 Lado Izquierdo: EDITOR

#### 1. **Editor de Código**
- Escriba su código KALX aquí
- Soporte completo de sintaxis KALX
- Scrollbar automático para archivos largos

#### 2. **Botones de Ejemplos**
- **✓ Válidos**: Botones para cargar los 5 ejemplos que funcionan
  - test1, test2, test3, test4, test5
- **✗ Con Errores**: Botones para cargar los 5 ejemplos con problemas
  - error1, error2, error3, error4, error5

#### 3. **Botones de Control**
- **▶ COMPILAR**: Analiza el código y muestra resultados
- **🗑 LIMPIAR**: Borra editor y todas las pestañas de resultados

#### 4. **Barra de Estado**
- Muestra mensajes de estado, errores o confirmaciones

---

### 📊 Lado Derecho: RESULTADOS

Panel con **6 pestañas** para diferentes vistas:

#### 📋 **Pestaña: Tokens**
Muestra tabla de los lexemas identificados:
```
#  │ Lexema      │ Tipo          │ Línea │ Col
──┼─────────────┼───────────────┼───────┼────
1  │ kalku       │ KALKU         │ 1     │ 1
2  │ MiPrograma  │ ID            │ 1     │ 7
3  │ :           │ COLON         │ 1     │ 18
...
```

#### 🔤 **Pestaña: Símbolos**
Variables y funciones encontradas:
```
Nombre      │ Tipo    │ Valor       │ Línea │ Col │ Clase
────────────┼─────────┼─────────────┼───────┼─────┼──────
edad        │ entero  │ 25          │ 3     │ 5   │ variable
nombre      │ texto   │ "Juan"      │ 4     │ 5   │ variable
duplicar    │ función │ entero      │ 7     │ 1   │ función
...
```

#### 🌳 **Pestaña: Árbol**
Árbol de derivación sintáctico (AST):
```
Programa [ kalku 'MiPrograma' ]
├── Declaracion [ entero edad := 25 ]
├── Declaracion [ texto nombre := "Juan" ]
├── Instruccion [ mostrar ( "La edad es: " ) ]
└── Declaracion [ funcion duplicar ( entero x ) -> entero ]
    └── retorna [ x * 2 ]
```

#### ❌ **Pestaña: Errores Léxicos**
Caracteres o lexemas no válidos:
```
Tipo       │ Línea │ Col │ Descripción          │ Causa
───────────┼───────┼─────┼──────────────────────┼──────────
CARACTER   │ 5     │ 10  │ Carácter inválido    │ @
NO_VALIDO  │ 8     │ 15  │ Lexema no reconocido │ @@
...
```

#### ❌ **Pestaña: Errores Sintácticos**
Errores en la estructura del código:
```
Tipo       │ Línea │ Col │ Descripción            │ Causa
───────────┼───────┼─────┼────────────────────────┼────────────
INESPERADO │ 3     │ 12  │ Token inesperado       │ esperaba ;
FALTA      │ 6     │ 1   │ Falta cerrar bloque    │ falta fin
...
```

#### 📊 **Pestaña: Resumen**
Estadísticas completas de la compilación:
```
╔══════════════════════════════════════╗
║     RESUMEN DE COMPILACIÓN           ║
╚══════════════════════════════════════╝

📊 ESTADÍSTICAS:
  • Tokens encontrados:        15
  • Símbolos registrados:      3
  
⚠️  ERRORES:
  • Errores léxicos:           0
  • Errores sintácticos:       0
  • TOTAL:                     0

✓ VÁLIDO
```

---

## Funciones del Menú Superior

### 📂 **Botón: Abrir**
- Abre un diálogo para seleccionar un archivo `.klx`
- Carga el contenido en el editor
- Actualiza barra de estado

### 💾 **Botón: Guardar**
- Guarda el código del editor en un archivo
- Primera vez: abre diálogo para seleccionar ubicación
- Próximas veces: guarda en el mismo archivo

### **?** **Botón: Ayuda**
- Abre ventana flotante con esta guía
- Incluye lista de atajos y funciones

---

## Atajos de Teclado

| Atajo | Función |
|-------|---------|
| `Ctrl+Enter` | Compilar código rápidamente |
| `Ctrl+S` | Guardar archivo (si está implementado) |

---

## Flujo de Trabajo Típico

### 1. **Crear Programa Nuevo**
```
1. Abra GUI: python compilador.py
2. Escriba código en el editor
3. Presione "COMPILAR" o Ctrl+Enter
4. Revise resultados en las pestañas
```

### 2. **Cargar Ejemplo**
```
1. Haga clic en uno de los botones de ejemplos
2. El código se carga automáticamente
3. Presione "COMPILAR"
4. Observe los resultados
```

### 3. **Depuración**
```
1. Si hay errores, verifique:
   - Pestaña "Errores Léxicos" → caracteres inválidos
   - Pestaña "Errores Sintácticos" → estructura del código
2. Corrija el código en el editor
3. Presione "COMPILAR" nuevamente
```

### 4. **Guardar Código**
```
1. Presione botón "Guardar" 
2. Seleccione ubicación (primera vez)
3. Archivo se guarda con extensión .klx
```

---

## Ejemplos Rápidos

### Ejemplo 1: Aritmética Simple
```kalx
kalku Aritmetica:
    entero a := 10;
    entero b := 20;
    entero c := a + b;
    mostrar(c);
fin
```
**Resultado esperado:** 30 tokens, 3 símbolos, ✓ VÁLIDO

### Ejemplo 2: Condicional
```kalx
kalku Condicion:
    entero nota := 75;
    si (nota >= 60):
        mostrar("Aprobado");
    sino:
        mostrar("Reprobado");
    fin
fin
```
**Resultado esperado:** ✓ VÁLIDO con estructura correcta

### Ejemplo 3: Ciclo
```kalx
kalku Ciclo:
    para entero i desde 1 hasta 5:
        mostrar(i);
    fin
fin
```
**Resultado esperado:** ✓ VÁLIDO con 5 iteraciones

---

## Solución de Problemas

### ❌ "La GUI no se abre"
- Verifique que tiene Python 3.8 o superior
- Instale tkinter: `pip install tk`
- Verifique que está en la carpeta del proyecto

### ❌ "Error al importar módulos"
- Instale dependencias: `pip install -r requirements.txt`
- Verifique que `gui_compilador.py` existe en la misma carpeta

### ❌ "Errores no aparecen después de compilar"
- Presione "LIMPIAR" primero
- Intente de nuevo con "COMPILAR"
- Revise la barra de estado para mensajes

### ❌ "El código no compila aunque se ve correcto"
- Verifique que cada instrucción termina con `;`
- Verifique que cada bloque se cierra con `fin`
- Revise las pestañas de errores para detalles

---

## Referencia Rápida de KALX

### Tipos de Datos
- `entero` → números enteros (-∞ a +∞)
- `decimal` → números con decimales
- `texto` → cadenas de texto entre comillas
- `bool` → `vero` (verdadero) o `falso`

### Palabras Clave
- `kalku` → inicio del programa
- `fin` → cierre de bloque
- `si` / `sino` → condicionales
- `mientras` / `para` → ciclos
- `funcion` → definición de función
- `mostrar` → imprimir en pantalla
- `leer` → leer del teclado

### Operadores
- `+`, `-`, `*`, `/`, `%`, `^` → aritméticos
- `==`, `!=`, `<`, `>`, `<=`, `>=` → comparación
- `y`, `o`, `no` → lógicos
- `:=` → asignación

---

## Más Información

Para documentación completa, consulte:
- **MANUAL_USUARIO.md** → Cómo programar en KALX
- **DOCUMENTO_TECNICO.md** → Gramática y diseño del compilador
- **README.md** → Información general del proyecto

---

**¡Bienvenido al compilador KALX!** 🎉
