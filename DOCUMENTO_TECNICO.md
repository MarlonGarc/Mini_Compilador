# Documento Técnico — KALX Compilador v1.0

**Universidad Mariano Gálvez de Guatemala**  
Ingeniería en Sistemas de Información y Ciencias de la Computación  
Curso: Compiladores — Campus Jutiapa, 2026  

---

## 1. Diseño del Lenguaje

### 1.1 Nombre del Lenguaje: KALX

El nombre **KALX** proviene de:

| Parte | Origen | Significado |
|-------|--------|-------------|
| **KAL** | Español "calcular" (abreviado) | Origen matemático del lenguaje |
| **X** | Variable matemática clásica | Representa la incógnita / expresión |

**KALX** = Cálculo Matemático Expresivo.  
Extensión de archivo: `.klx`

### 1.2 Contexto de Uso

KALX fue diseñado para estudiantes de matemáticas y ciencias que necesitan un lenguaje simple para:
- Cálculos aritméticos básicos y avanzados
- Algoritmos matemáticos (factoriales, series, raíces)
- Enseñanza de conceptos de programación estructurada

Las palabras reservadas mezclan:
- **Español natural** — `entero`, `decimal`, `texto`, `si`, `sino`, `mientras`, `para`, `desde`, `hasta`, `mostrar`, `leer`, `funcion`, `retorna`, `fin`
- **Latín matemático** — `vero` (de *verum* = verdadero), `kalku` (de *calculus*)
- **Internacional** — `bool`, `raiz`

### 1.3 Palabras Reservadas (22 en total)

| # | Palabra | Token | Categoría | Descripción |
|---|---------|-------|-----------|-------------|
| 1 | `kalku` | KALKU | Estructura | Inicio del programa |
| 2 | `fin` | FIN | Estructura | Fin de bloque |
| 3 | `entero` | ENTERO | Tipo | Número entero (int) |
| 4 | `decimal` | DECIMAL | Tipo | Número decimal (float) |
| 5 | `texto` | TEXTO | Tipo | Cadena de texto (string) |
| 6 | `bool` | BOOL | Tipo | Valor booleano |
| 7 | `vero` | VERO | Literal | Verdadero / true |
| 8 | `falso` | FALSO | Literal | Falso / false |
| 9 | `si` | SI | Control | Condicional if |
| 10 | `sino` | SINO | Control | Alternativa else |
| 11 | `mientras` | MIENTRAS | Control | Ciclo while |
| 12 | `para` | PARA | Control | Ciclo for |
| 13 | `desde` | DESDE | Control | Límite inferior del for |
| 14 | `hasta` | HASTA | Control | Límite superior del for |
| 15 | `funcion` | FUNCION | Función | Definición de función |
| 16 | `retorna` | RETORNA | Función | Valor de retorno |
| 17 | `mostrar` | MOSTRAR | E/S | Imprimir en pantalla |
| 18 | `leer` | LEER | E/S | Leer desde teclado |
| 19 | `y` | Y | Lógico | AND lógico |
| 20 | `o` | O | Lógico | OR lógico |
| 21 | `no` | NO | Lógico | NOT lógico |
| 22 | `raiz` | RAIZ | Matemático | Raíz cuadrada integrada |

### 1.4 Tipos de Datos y Operaciones Permitidas

| Tipo | Literales Válidos | Operaciones |
|------|-------------------|-------------|
| `entero` | `0`, `42`, `-7` | `+ - * / % ^` y comparaciones |
| `decimal` | `3.14`, `0.5`, `-1.0` | `+ - * / % ^`, `raiz()` |
| `texto` | `"Hola"`, `""` | Asignación y `mostrar` |
| `bool` | `vero`, `falso` | `y`, `o`, `no`, comparaciones |

### 1.5 Símbolos Permitidos

| Símbolo | Token | Uso |
|---------|-------|-----|
| `:=` | ASSIGN | Asignación |
| `+` | PLUS | Suma |
| `-` | MINUS | Resta / negación |
| `*` | TIMES | Multiplicación |
| `/` | DIVIDE | División |
| `%` | MOD | Módulo |
| `^` | POWER | Potencia |
| `==` | EQ | Igualdad |
| `!=` | NEQ | Desigualdad |
| `<` | LT | Menor que |
| `>` | GT | Mayor que |
| `<=` | LE | Menor o igual |
| `>=` | GE | Mayor o igual |
| `(` | LPAREN | Paréntesis apertura |
| `)` | RPAREN | Paréntesis cierre |
| `:` | COLON | Separador de bloque |
| `;` | SEMICOLON | Fin de instrucción |
| `,` | COMMA | Separador de parámetros |
| `->` | ARROW | Tipo de retorno de función |
| `//` | — | Comentario de línea (ignorado) |
| `/* */` | — | Comentario multilínea (ignorado) |

---

## 2. Herramientas Utilizadas

### 2.1 Lenguaje de Implementación: Python 3.8+

Python fue elegido por:
- Sintaxis clara y legible
- Amplio soporte de bibliotecas para compiladores
- Fácil manipulación de cadenas y listas para las tablas

### 2.2 Herramienta de Análisis: PLY (Python Lex-Yacc) v3.11+

PLY es un generador de compiladores para Python basado en los clásicos Lex y Yacc de Unix. Provee:
- `ply.lex` — generador de analizadores léxicos mediante expresiones regulares
- `ply.yacc` — generador de parsers LALR(1) mediante gramáticas BNF

**Instalación:** `pip install ply`

### 2.3 Estructura del Proyecto

```
mini-compilador/
├── compilador.py           ← punto de entrada principal
├── requirements.txt        ← dependencias (ply>=3.11)
├── kalx/
│   ├── __init__.py
│   ├── ast_nodes.py        ← clases de nodos del AST
│   ├── lexer.py            ← analizador léxico PLY
│   └── parser.py           ← analizador sintáctico PLY
├── tests/
│   ├── validos/
│   │   ├── test1.klx       ← operaciones aritméticas
│   │   ├── test2.klx       ← condicionales
│   │   ├── test3.klx       ← ciclo mientras
│   │   ├── test4.klx       ← ciclo para
│   │   └── test5.klx       ← funciones
│   └── errores/
│       ├── error1.klx      ← falta punto y coma
│       ├── error2.klx      ← caracteres inválidos
│       ├── error3.klx      ← paréntesis sin cerrar en si
│       ├── error4.klx      ← paréntesis sin cerrar en expresión
│       └── error5.klx      ← múltiples errores
├── MANUAL_USUARIO.md
└── DOCUMENTO_TECNICO.md
```

---

## 3. Análisis Léxico

### 3.1 Expresiones Regulares por Token

| Token | Expresión Regular | Descripción |
|-------|-------------------|-------------|
| `FLOAT_NUM` | `\d+\.\d+` | Uno o más dígitos, punto, uno o más dígitos |
| `INT_NUM` | `\d+` | Uno o más dígitos |
| `STRING` | `"[^"\n]*"` | Comilla, cualquier char excepto `"` y newline, comilla |
| `ID` | `[a-zA-Z_][a-zA-Z_0-9]*` | Letra o `_`, seguido de letras/dígitos/`_` |
| `ASSIGN` | `:=` | Dos caracteres fijos |
| `ARROW` | `->` | Dos caracteres fijos |
| `EQ` | `==` | Dos caracteres fijos |
| `NEQ` | `!=` | Dos caracteres fijos |
| `LE` | `<=` | Dos caracteres fijos |
| `GE` | `>=` | Dos caracteres fijos |
| `PLUS` | `\+` | Carácter `+` (escapado) |
| `MINUS` | `-` | Carácter `-` |
| `TIMES` | `\*` | Carácter `*` (escapado) |
| `DIVIDE` | `/` | Carácter `/` |
| `MOD` | `%` | Carácter `%` |
| `POWER` | `\^` | Carácter `^` (escapado) |
| `LT` | `<` | Carácter `<` |
| `GT` | `>` | Carácter `>` |
| `LPAREN` | `\(` | Carácter `(` (escapado) |
| `RPAREN` | `\)` | Carácter `)` (escapado) |
| `COLON` | `:` | Carácter `:` |
| `SEMICOLON` | `;` | Carácter `;` |
| `COMMA` | `,` | Carácter `,` |
| Comentario línea | `//[^\n]*` | `//` hasta fin de línea (descartado) |
| Comentario multi | `/\*(.|\n)*?\*/` | `/*` hasta `*/` (descartado) |
| Ignorados | `[ \t\r]` | Espacios, tabs, retorno de carro |

> **Nota de prioridad en PLY:** Los tokens definidos como funciones Python tienen mayor prioridad que los definidos como cadenas. Los tokens de más de un carácter (`==`, `!=`, `:=`, `->`, `<=`, `>=`) se definen como funciones para evitar ambigüedad con sus partes individuales.

### 3.2 Flujo del Analizador Léxico

```
Código fuente (.klx)
        │
        ▼
┌───────────────────┐
│   PLY lex.lex()   │  ← construye el autómata finito
└───────────────────┘
        │
        ▼  (carácter por carácter)
┌───────────────────────────────────────────────────┐
│  ¿Coincide con alguna expresión regular?          │
│                                                   │
│  SÍ → emite Token(tipo, valor, línea, columna)    │
│  NO → registra error léxico y avanza              │
└───────────────────────────────────────────────────┘
        │
        ▼
┌────────────────────┐    ┌───────────────────────┐
│   Lista de Tokens  │    │  Tabla de Errores     │
│   (token_log)      │    │  Léxicos (lex_errors) │
└────────────────────┘    └───────────────────────┘
```

### 3.3 Estructura de la Tabla de Símbolos

La tabla de símbolos se construye durante el **análisis sintáctico** cuando se detectan declaraciones (`tipo ID := expr;`) y definiciones de funciones.

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `nombre` | str | Nombre del identificador |
| `tipo` | str | Tipo de dato (`entero`, `decimal`, `texto`, `bool`, `funcion->tipo`) |
| `valor` | str | Valor inicial (si se declaró con asignación) |
| `linea` | int | Línea de declaración en el código fuente |
| `columna` | int | Columna de inicio del identificador |
| `clase` | str | `variable` o `funcion` |

**Ejemplo de tabla para test5.klx:**

| Nombre | Tipo | Valor | Línea | Col | Clase |
|--------|------|-------|-------|-----|-------|
| maximo | funcion->entero | — | 4 | 13 | funcion |
| esPar | funcion->bool | — | 10 | 13 | funcion |
| areaCirculo | funcion->decimal | — | 14 | 13 | funcion |
| x | entero | 15 | 20 | 12 | variable |
| y | entero | 42 | 21 | 12 | variable |
| max | entero | — | 22 | 12 | variable |
| par | bool | — | 25 | 10 | variable |
| area | decimal | — | 28 | 13 | variable |

### 3.4 Estructura de la Tabla de Errores Léxicos

| Campo | Descripción |
|-------|-------------|
| `tipo` | `"Léxico"` |
| `linea` | Número de línea donde ocurre el error |
| `columna` | Número de columna (base 1) |
| `descripcion` | Carácter o lexema no reconocido |
| `causa` | Explicación del por qué es un error |

---

## 4. Análisis Sintáctico

### 4.1 Gramática EBNF del Lenguaje KALX

```ebnf
programa       ::= 'kalku' ID ':' bloque 'fin'

bloque         ::= { instruccion }

instruccion    ::= declaracion
                 | asignacion
                 | si_stmt
                 | mientras_stmt
                 | para_stmt
                 | funcion_def
                 | retorna_stmt
                 | mostrar_stmt
                 | leer_stmt
                 | func_call ';'

tipo           ::= 'entero' | 'decimal' | 'texto' | 'bool'

declaracion    ::= tipo ID ':=' expresion ';'
                 | tipo ID ';'

asignacion     ::= ID ':=' expresion ';'

si_stmt        ::= 'si' '(' expresion ')' ':' bloque 'fin'
                 | 'si' '(' expresion ')' ':' bloque 'sino' ':' bloque 'fin'

mientras_stmt  ::= 'mientras' '(' expresion ')' ':' bloque 'fin'

para_stmt      ::= 'para' tipo ID 'desde' expresion 'hasta' expresion ':' bloque 'fin'

funcion_def    ::= 'funcion' ID '(' params ')' '->' tipo ':' bloque 'fin'
                 | 'funcion' ID '(' ')' '->' tipo ':' bloque 'fin'

params         ::= tipo ID { ',' tipo ID }

retorna_stmt   ::= 'retorna' expresion ';'

mostrar_stmt   ::= 'mostrar' '(' expresion ')' ';'

leer_stmt      ::= 'leer' '(' ID ')' ';'

func_call      ::= ID '(' args ')'
                 | ID '(' ')'

args           ::= expresion { ',' expresion }

expresion      ::= expresion ('+' | '-' | '*' | '/' | '%' | '^') expresion
                 | expresion ('==' | '!=' | '<' | '>' | '<=' | '>=') expresion
                 | expresion ('y' | 'o') expresion
                 | 'no' expresion
                 | '-' expresion
                 | '(' expresion ')'
                 | INT_NUM
                 | FLOAT_NUM
                 | STRING
                 | 'vero' | 'falso'
                 | ID
                 | func_call
                 | 'raiz' '(' expresion ')'
```

### 4.2 Precedencia de Operadores (de menor a mayor)

| Nivel | Operadores | Asociatividad |
|-------|-----------|---------------|
| 1 (más baja) | `o` | izquierda |
| 2 | `y` | izquierda |
| 3 | `no` | derecha (unario) |
| 4 | `==` `!=` | izquierda |
| 5 | `<` `>` `<=` `>=` | izquierda |
| 6 | `+` `-` | izquierda |
| 7 | `*` `/` `%` | izquierda |
| 8 | `^` | derecha |
| 9 (más alta) | `-` (unario) | derecha |

---

## 5. Árboles de Derivación

### Árbol 1: test1.klx — Operaciones Aritméticas

**Entrada (fragmento):**
```kalx
kalku Aritmetica:
    entero a := 10;
    entero suma := a + b;
    mostrar(suma);
fin
```

**Árbol de Derivación:**
```
Programa [ kalku 'Aritmetica' ]
└── ▸ bloque:
    ├── Declaracion [ entero a := ... ]
    │   ├── tipo: entero
    │   ├── id: a
    │   └── Entero [ 10 ]
    ├── Declaracion [ entero suma := ... ]
    │   ├── tipo: entero
    │   ├── id: suma
    │   └── BinOp [ + ]
    │       ├── ID [ 'a' ]
    │       └── ID [ 'b' ]
    └── Mostrar
        └── ID [ 'suma' ]
```

**Tabla de tokens (fragmento):**

| # | Lexema | Tipo | Línea | Col |
|---|--------|------|-------|-----|
| 1 | kalku | KALKU | 1 | 1 |
| 2 | Aritmetica | ID | 1 | 7 |
| 3 | : | COLON | 1 | 17 |
| 4 | entero | ENTERO | 2 | 5 |
| 5 | a | ID | 2 | 12 |
| 6 | := | ASSIGN | 2 | 14 |
| 7 | 10 | INT_NUM | 2 | 17 |
| 8 | ; | SEMICOLON | 2 | 19 |
| … | … | … | … | … |

---

### Árbol 2: test2.klx — Condicional si/sino

**Entrada (fragmento):**
```kalx
kalku Condicional:
    entero x := 100;
    entero y := 200;
    entero mayor := 0;
    si (x > y):
        mayor := x;
    sino:
        mayor := y;
    fin
fin
```

**Árbol de Derivación:**
```
Programa [ kalku 'Condicional' ]
└── ▸ bloque:
    ├── Declaracion [ entero x := ... ]
    │   ├── tipo: entero
    │   ├── id: x
    │   └── Entero [ 100 ]
    ├── Declaracion [ entero y := ... ]
    │   ├── tipo: entero
    │   ├── id: y
    │   └── Entero [ 200 ]
    ├── Declaracion [ entero mayor := ... ]
    │   ├── tipo: entero
    │   ├── id: mayor
    │   └── Entero [ 0 ]
    └── Si (con sino)
        ├── ▸ condicion:
        │   └── BinOp [ > ]
        │       ├── ID [ 'x' ]
        │       └── ID [ 'y' ]
        ├── ▸ entonces:
        │   └── Asignacion [ mayor := ... ]
        │       ├── id: mayor
        │       └── ID [ 'x' ]
        ├── ▸ sino:
        │   └── Asignacion [ mayor := ... ]
        │       ├── id: mayor
        │       └── ID [ 'y' ]
        └── (fin)
```

---

### Árbol 3: test3.klx — Ciclo mientras

**Entrada:**
```kalx
kalku SumaNatural:
    entero i := 1;
    entero total := 0;
    mientras (i <= 100):
        total := total + i;
        i := i + 1;
    fin
    mostrar(total);
fin
```

**Árbol de Derivación:**
```
Programa [ kalku 'SumaNatural' ]
└── ▸ bloque:
    ├── Declaracion [ entero i := ... ]
    │   └── Entero [ 1 ]
    ├── Declaracion [ entero total := ... ]
    │   └── Entero [ 0 ]
    ├── Mientras [ ciclo ]
    │   ├── ▸ condicion:
    │   │   └── BinOp [ <= ]
    │   │       ├── ID [ 'i' ]
    │   │       └── Entero [ 100 ]
    │   ├── ▸ cuerpo:
    │   ├── Asignacion [ total := ... ]
    │   │   └── BinOp [ + ]
    │   │       ├── ID [ 'total' ]
    │   │       └── ID [ 'i' ]
    │   └── Asignacion [ i := ... ]
    │       └── BinOp [ + ]
    │           ├── ID [ 'i' ]
    │           └── Entero [ 1 ]
    └── Mostrar
        └── ID [ 'total' ]
```

---

### Árbol 4: test4.klx — Ciclo para (factorial)

**Entrada:**
```kalx
kalku Factorial:
    entero factorial := 1;
    para entero i desde 1 hasta 5:
        factorial := factorial * i;
    fin
    mostrar(factorial);
fin
```

**Árbol de Derivación:**
```
Programa [ kalku 'Factorial' ]
└── ▸ bloque:
    ├── Declaracion [ entero factorial := ... ]
    │   └── Entero [ 1 ]
    ├── Para [ entero i desde ... hasta ... ]
    │   ├── var: entero i
    │   ├── ▸ desde:
    │   │   └── Entero [ 1 ]
    │   ├── ▸ hasta:
    │   │   └── Entero [ 5 ]
    │   ├── ▸ cuerpo:
    │   └── Asignacion [ factorial := ... ]
    │       └── BinOp [ * ]
    │           ├── ID [ 'factorial' ]
    │           └── ID [ 'i' ]
    └── Mostrar
        └── ID [ 'factorial' ]
```

---

### Árbol 5: test5.klx — Funciones

**Entrada (función maximo):**
```kalx
funcion maximo(entero a, entero b) -> entero:
    si (a >= b):
        retorna a;
    sino:
        retorna b;
    fin
fin
```

**Árbol de Derivación:**
```
Programa [ kalku 'Funciones' ]
└── ▸ bloque:
    ├── Funcion [ maximo(entero a, entero b) -> entero ]
    │   ├── params: (entero a, entero b)
    │   ├── retorna tipo: entero
    │   ├── ▸ cuerpo:
    │   └── Si (con sino)
    │       ├── ▸ condicion:
    │       │   └── BinOp [ >= ]
    │       │       ├── ID [ 'a' ]
    │       │       └── ID [ 'b' ]
    │       ├── ▸ entonces:
    │       │   └── Retorna
    │       │       └── ID [ 'a' ]
    │       └── ▸ sino:
    │           └── Retorna
    │               └── ID [ 'b' ]
    └── ...
```

---

## 6. Identificación de Errores Sintácticos

### Ejemplos de errores y sus causas

| Error | Token inesperado | Causa | Solución |
|-------|-----------------|-------|----------|
| Falta `;` | `entero` (siguiente declaración) | La declaración anterior no terminó | Agregar `;` al final de la línea |
| Falta `)` en `si` | `:` (colon) | La condición no fue cerrada | Cerrar con `)` antes de `:` |
| Falta `)` en expresión | `;` (semicolon) | La expresión agrupada no fue cerrada | Agregar `)` antes de `;` |
| Fin de archivo | EOF | Falta `fin` para un bloque | Revisar todos los bloques abiertos |
| Tipo desconocido | Identificador como `integer` | Palabra no reservada en posición de tipo | Usar `entero`, `decimal`, `texto` o `bool` |

---

## 7. Implementación del Compilador

### 7.1 Flujo General

```
                    ┌─────────────────────────────────────┐
                    │        compilador.py (main)          │
                    └──────────────┬──────────────────────┘
                                   │
                    ┌──────────────▼──────────────────────┐
                    │       kalx/lexer.py                  │
                    │  tokenize(source) → lista de tokens  │
                    │  lex_errors → tabla errores léxicos  │
                    └──────────────┬──────────────────────┘
                                   │ tokens
                    ┌──────────────▼──────────────────────┐
                    │       kalx/parser.py                 │
                    │  parse(source) → AST (ProgramNode)   │
                    │  symbol_table → tabla de símbolos    │
                    │  syntax_errors → errores sintácticos │
                    └──────────────┬──────────────────────┘
                                   │ AST
                    ┌──────────────▼──────────────────────┐
                    │    Presentación de resultados        │
                    │    (tablas + árbol ASCII)            │
                    └─────────────────────────────────────┘
```

### 7.2 Flujo del Análisis Léxico (`kalx/lexer.py`)

1. `lex.lex()` compila las expresiones regulares de los tokens.
2. `lx.input(source)` carga el código fuente.
3. `lx.token()` es llamado repetidamente; en cada llamada:
   - Intenta hacer coincidir el prefijo del texto restante con alguna regex.
   - Si hay coincidencia → emite el token, avanza el cursor.
   - Si no hay coincidencia → llama a `t_error()` que registra el error y avanza 1 carácter.
4. Los comentarios (`t_COMMENT_SINGLE`, `t_COMMENT_MULTI`) coinciden pero no retornan token → se descartan.
5. Los saltos de línea (`t_newline`) actualizan `t.lexer.lineno`.

### 7.3 Flujo del Análisis Sintáctico (`kalx/parser.py`)

1. `yacc.yacc()` construye las tablas LALR(1) a partir de las reglas `p_*`.
2. `parser.parse(source, lexer=lx)` inicia el análisis:
   - El parser solicita tokens al lexer según necesite.
   - Sigue el algoritmo **shift-reduce**: apila tokens y símbolos no terminales hasta que puede aplicar una reducción.
   - Cada reducción ejecuta la función `p_*` correspondiente, que construye el nodo AST.
   - Al declarar variables o funciones, se llama a `_add_symbol()` para registrar en `symbol_table`.
3. Si hay un error → `p_error()` registra en `syntax_errors` y el parser intenta recuperarse.

### 7.4 Construcción de la Tabla de Símbolos

La tabla de símbolos se llena durante la reducción de las reglas:

| Regla | Acción |
|-------|--------|
| `declaracion : tipo ID ASSIGN expresion SEMICOLON` | Agrega variable con tipo y valor inicial |
| `declaracion : tipo ID SEMICOLON` | Agrega variable con tipo, sin valor |
| `para_stmt : PARA tipo ID DESDE ...` | Agrega variable de control del for |
| `funcion_def : FUNCION ID ...` | Agrega función con tipo de retorno |

### 7.5 Manejo de Errores

**Errores léxicos:** al encontrar un carácter no reconocido, `t_error` lo registra en la lista `lex_errors` y llama a `t.lexer.skip(1)` para continuar con el siguiente carácter. Esto permite detectar múltiples errores léxicos en un solo análisis.

**Errores sintácticos:** PLY llama a `p_error(p)` cuando ninguna regla puede aplicarse al token actual. El error se registra en `syntax_errors` con el token y su posición. PLY luego intenta recuperarse consumiendo tokens hasta encontrar uno que pueda continuar el análisis.

### 7.6 Justificación de la Gramática

| Decisión | Justificación |
|----------|---------------|
| `:=` para asignación | Evita ambigüedad con `==` de comparación |
| `fin` como cierre de bloque | No requiere llaves `{}`, más legible para principiantes |
| `para ... desde ... hasta ...` | Sintaxis descriptiva; evita conflictos LALR con C-style for |
| Operadores lógicos como palabras (`y`, `o`, `no`) | Mayor legibilidad en expresiones matemáticas |
| `->` para tipo de retorno | Convención moderna clara; `funcion f() -> entero:` |
| Gramática LALR(1) | Compatible con PLY; eficiente O(n) en tiempo y espacio |

---

## 8. Pruebas

### 8.1 Programas Válidos

| Archivo | Descripción | Resultado Esperado |
|---------|-------------|-------------------|
| `tests/validos/test1.klx` | Operaciones aritméticas: `+`, `-`, `*`, `/`, `%`, `^`, `raiz()` | 0 errores, 7 mostrar |
| `tests/validos/test2.klx` | Condicionales `si/sino`, comparaciones, lógico `y` | 0 errores, árbol con IfNode |
| `tests/validos/test3.klx` | Ciclo `mientras`, suma de 1 a 100 = 5050 | 0 errores, WhileNode |
| `tests/validos/test4.klx` | Ciclo `para desde-hasta`, factorial 5! = 120 | 0 errores, ForNode |
| `tests/validos/test5.klx` | Tres funciones: `maximo`, `esPar`, `areaCirculo` | 0 errores, 3 FuncDefNode |

### 8.2 Programas con Errores

| Archivo | Tipo de Error | Descripción | Token Inesperado |
|---------|--------------|-------------|-----------------|
| `tests/errores/error1.klx` | Sintáctico | Falta `;` en declaración de `x` | `entero` (siguiente línea) |
| `tests/errores/error2.klx` | Léxico | Caracteres `@` y `#` no permitidos | Carácter no reconocido |
| `tests/errores/error3.klx` | Sintáctico | Falta `)` en condición de `si` | `:` (COLON) |
| `tests/errores/error4.klx` | Sintáctico | Paréntesis sin cerrar en expresión | `;` (SEMICOLON) |
| `tests/errores/error5.klx` | Léxico + Sintáctico | `$`, tipo `integer`, `si` sin `()` | Múltiples |

### 8.3 Tabla de Errores — Registro Esperado para error2.klx

| Tipo | Línea | Col | Descripción | Causa |
|------|-------|-----|-------------|-------|
| Léxico | 5 | 20 | Carácter no reconocido: `@` | Símbolo no definido en KALX |
| Léxico | 6 | 23 | Carácter no reconocido: `#` | Símbolo no definido en KALX |

---

## 9. Conclusiones

1. **El lenguaje KALX** cumple su propósito de ser simple, expresivo y orientado a cálculos matemáticos. Las 22 palabras reservadas en español/latín hacen el código más natural para estudiantes hispanoablantes.

2. **PLY** demostró ser una herramienta robusta para construir analizadores léxicos y sintácticos en Python. La separación entre `lex` y `yacc` facilita el mantenimiento y la depuración.

3. **La gramática LALR(1)** resultó libre de conflictos gracias a decisiones de diseño conscientes: uso de `desde/hasta` en lugar de for-style C, bloques terminados con `fin`, y operadores lógicos como palabras clave.

4. **La tabla de símbolos** captura correctamente variables (con tipo y valor inicial) y funciones (con tipo de retorno), ofreciendo información útil para futuros análisis semánticos.

5. **El manejo de errores** es tolerante a fallos: el lexer salta caracteres inválidos y el parser intenta continuar tras un error sintáctico, permitiendo detectar múltiples errores en una sola pasada.

6. Como trabajo futuro, el compilador podría extenderse con análisis semántico (verificación de tipos), generación de código intermedio, y soporte para más tipos matemáticos (matrices, complejos).
