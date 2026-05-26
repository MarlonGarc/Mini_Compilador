# Manual de Usuario — KALX Compilador v1.0

> **KALX** (Cálculo Matemático Expresivo) es un lenguaje de programación  
> diseñado para expresar operaciones matemáticas de forma clara y natural,  
> mezclando vocabulario en español, latín matemático y palabras creativas.

---

## 1. Instalación

### Requisitos
- Python 3.8 o superior  
- pip (gestor de paquetes de Python)

### Pasos

```bash
# 1. Instalar la dependencia PLY
pip install ply

# o usando el archivo de dependencias del proyecto
pip install -r requirements.txt
```

Verificar instalación:
```bash
python --version      # debe mostrar Python 3.8+
python -c "import ply; print(ply.__version__)"
```

---

## 2. Ejecutar el compilador

```bash
python compilador.py <archivo.klx>
```

### Ejemplos

```bash
# Analizar un programa válido
python compilador.py tests/validos/test1.klx

# Analizar un programa con errores
python compilador.py tests/errores/error1.klx
```

### Salida

El compilador imprime en la consola:

| Sección | Descripción |
|---------|-------------|
| Tabla de Tokens | Todos los lexemas identificados con tipo, línea y columna |
| Tabla de Símbolos | Variables y funciones declaradas |
| Árbol de Derivación | Representación visual del AST |
| Errores Léxicos | Caracteres o lexemas no válidos |
| Errores Sintácticos | Estructuras incorrectas según la gramática |

**Código de salida:**
- `0` → programa KALX válido
- `1` → se encontraron errores

---

## 3. Estructura de un programa KALX

Todo programa KALX tiene la siguiente estructura:

```
kalku NombreDelPrograma:
    // instrucciones ...
fin
```

- `kalku` abre el programa y le da nombre.  
- El cuerpo es un bloque de instrucciones indentado (recomendado, no obligatorio).  
- `fin` cierra el bloque del programa.  
- La extensión del archivo es `.klx`.

### Ejemplo mínimo

```kalx
kalku Hola:
    mostrar("Hola desde KALX");
fin
```

---

## 4. Tipos de datos

| Palabra reservada | Tipo | Ejemplo de valor |
|-------------------|------|-----------------|
| `entero` | Número entero | `42`, `-7`, `0` |
| `decimal` | Número decimal | `3.14`, `-0.5`, `100.0` |
| `texto` | Cadena de texto | `"Hola"`, `"resultado: "` |
| `bool` | Valor booleano | `vero` (true), `falso` (false) |

---

## 5. Declaración de variables

```kalx
tipo nombreVariable := valor;
tipo nombreVariable;
```

### Ejemplos

```kalx
entero  edad      := 25;
decimal temperatura := 36.5;
texto   nombre    := "KALX";
bool    activo    := vero;

// Sin valor inicial (indefinido)
entero contador;
```

**Reglas:**
- El nombre debe empezar con letra o `_`, seguido de letras, dígitos o `_`.
- Toda declaración termina con `;`.
- La asignación inicial usa `:=`.

---

## 6. Asignación

```kalx
nombreVariable := nuevaExpresion;
```

```kalx
entero x := 5;
x := x + 10;        // ahora x vale 15
x := x * 2;         // ahora x vale 30
```

---

## 7. Operadores

### Aritméticos

| Operador | Significado | Ejemplo |
|----------|-------------|---------|
| `+` | Suma | `a + b` |
| `-` | Resta / negación | `a - b`, `-a` |
| `*` | Multiplicación | `a * b` |
| `/` | División | `a / b` |
| `%` | Módulo (resto) | `a % b` |
| `^` | Potencia | `2 ^ 8` → 256 |

### Comparación

| Operador | Significado |
|----------|-------------|
| `==` | Igual a |
| `!=` | Diferente de |
| `<` | Menor que |
| `>` | Mayor que |
| `<=` | Menor o igual |
| `>=` | Mayor o igual |

### Lógicos (palabras reservadas)

| Operador | Significado | Ejemplo |
|----------|-------------|---------|
| `y` | AND | `a > 0 y a < 10` |
| `o` | OR | `a == 0 o b == 0` |
| `no` | NOT | `no activo` |

### Asignación

| Símbolo | Uso |
|---------|-----|
| `:=` | Asignar valor a variable |

### Precedencia (de menor a mayor)

```
o  →  y  →  no  →  == !=  →  < > <= >=  →  + -  →  * / %  →  ^  →  - (unario)
```

---

## 8. Función integrada: raiz

```kalx
raiz(expresion)
```

Calcula la raíz cuadrada de una expresión decimal.

```kalx
decimal r := raiz(144.0);    // r = 12.0
decimal h := raiz(2.0);      // h ≈ 1.4142...
```

---

## 9. Estructura condicional si / sino

```kalx
si (condicion):
    // instrucciones si es verdad
fin

si (condicion):
    // instrucciones si es verdad
sino:
    // instrucciones si es falso
fin
```

### Ejemplo

```kalx
entero nota := 75;
si (nota >= 60):
    mostrar("Aprobado");
sino:
    mostrar("Reprobado");
fin
```

**Reglas:**
- La condición **siempre** va entre paréntesis `( )`.
- El bloque cierra con `fin`.
- `sino:` es opcional.

---

## 10. Ciclo mientras

```kalx
mientras (condicion):
    // cuerpo del ciclo
fin
```

### Ejemplo

```kalx
entero n := 10;
mientras (n > 0):
    mostrar(n);
    n := n - 1;
fin
```

**Regla:** la condición se evalúa antes de cada iteración; si es `falso` desde el inicio, el cuerpo nunca se ejecuta.

---

## 11. Ciclo para

```kalx
para tipo variable desde valorInicio hasta valorFin:
    // cuerpo del ciclo
fin
```

- La variable de control se declara e inicializa en la cabecera.  
- El ciclo avanza de `desde` hasta `hasta` de uno en uno (**inclusive** en ambos extremos).

### Ejemplo

```kalx
// Imprime los números del 1 al 5
para entero i desde 1 hasta 5:
    mostrar(i);
fin

// Calcula 5! = 120
entero factorial := 1;
para entero k desde 1 hasta 5:
    factorial := factorial * k;
fin
mostrar(factorial);
```

---

## 12. Funciones

### Definición

```kalx
funcion nombreFuncion(tipo param1, tipo param2) -> tipoRetorno:
    // cuerpo
    retorna expresion;
fin
```

### Llamada

```kalx
tipo resultado := nombreFuncion(arg1, arg2);
mostrar(nombreFuncion(arg1, arg2));
```

### Ejemplo completo

```kalx
funcion potencia(entero base, entero exp) -> entero:
    entero r := 1;
    para entero i desde 1 hasta exp:
        r := r * base;
    fin
    retorna r;
fin

kalku UsarFuncion:
    entero resultado := potencia(2, 10);
    mostrar(resultado);    // 1024
fin
```

**Reglas:**
- `->` indica el tipo de retorno.
- El cuerpo cierra con `fin`.
- `retorna` finaliza la ejecución y devuelve el valor.
- Funciones sin parámetros: `funcion nombre() -> tipo:`.

---

## 13. Entrada y Salida

### mostrar — imprimir en pantalla

```kalx
mostrar(expresion);
```

```kalx
mostrar(42);
mostrar(x + y);
mostrar("Resultado: ");
mostrar(vero);
```

### leer — leer desde teclado

```kalx
leer(nombreVariable);
```

```kalx
entero n;
leer(n);
mostrar(n);
```

---

## 14. Comentarios

```kalx
// Comentario de una línea

/* Comentario
   de múltiples
   líneas */
```

Los comentarios son ignorados por el compilador y sirven para documentar el código.

---

## 15. Palabras reservadas completas

| Palabra | Tipo | Descripción |
|---------|------|-------------|
| `kalku` | Estructura | Inicio del programa |
| `fin` | Estructura | Fin de bloque |
| `entero` | Tipo | Número entero |
| `decimal` | Tipo | Número decimal |
| `texto` | Tipo | Cadena de texto |
| `bool` | Tipo | Booleano |
| `vero` | Literal | Verdadero (true) |
| `falso` | Literal | Falso (false) |
| `si` | Control | Condicional if |
| `sino` | Control | Alternativa else |
| `mientras` | Control | Ciclo while |
| `para` | Control | Ciclo for |
| `desde` | Control | Límite inferior del for |
| `hasta` | Control | Límite superior del for |
| `funcion` | Función | Definición de función |
| `retorna` | Función | Valor de retorno |
| `mostrar` | E/S | Imprimir en pantalla |
| `leer` | E/S | Leer desde teclado |
| `y` | Lógico | AND |
| `o` | Lógico | OR |
| `no` | Lógico | NOT |
| `raiz` | Matemático | Raíz cuadrada |

---

## 16. Reglas de escritura

| Aspecto | Regla |
|---------|-------|
| Mayúsculas/minúsculas | **Sensible** — `Edad` ≠ `edad` |
| Palabras reservadas | Siempre en **minúsculas** |
| Identificadores | Letras, dígitos y `_`; no empezar con dígito |
| Cadenas de texto | Entre comillas dobles `"..."` en una sola línea |
| Terminación de instrucciones | Toda instrucción termina con `;` |
| Bloques | Se cierran con la palabra `fin` |
| Indentación | No obligatoria, pero recomendada para claridad |

---

## 17. Errores comunes y soluciones

| Mensaje | Causa | Solución |
|---------|-------|----------|
| `Carácter no reconocido: '@'` | Símbolo `@` no existe en KALX | Reemplazar por operador válido |
| `Token inesperado: 'entero'` | Falta `;` en la línea anterior | Agregar `;` al final de la línea anterior |
| `Token inesperado: ':'` | Falta `)` en condición | Cerrar el paréntesis de la condición |
| `Fin de archivo inesperado` | Falta un `fin` para cerrar un bloque | Revisar que cada `si/mientras/para/funcion/kalku` tenga su `fin` |
| `Token inesperado: 'integer'` | Tipo desconocido | Usar `entero` en vez de `integer` |

---

## 18. Programa de ejemplo completo

```kalx
// Calculadora de estadísticas básicas
kalku Estadisticas:

    funcion promedio(decimal a, decimal b, decimal c) -> decimal:
        retorna (a + b + c) / 3.0;
    fin

    funcion maximo(decimal a, decimal b) -> decimal:
        si (a >= b):
            retorna a;
        sino:
            retorna b;
        fin
    fin

    decimal n1 := 85.0;
    decimal n2 := 92.5;
    decimal n3 := 78.0;

    decimal prom := promedio(n1, n2, n3);
    mostrar(prom);

    decimal max := maximo(maximo(n1, n2), n3);
    mostrar(max);

    // Clasificar promedio
    si (prom >= 90.0):
        mostrar("Excelente");
    sino:
        si (prom >= 70.0):
            mostrar("Aprobado");
        sino:
            mostrar("Reprobado");
        fin
    fin
fin
```
