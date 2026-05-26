# KALX Compilador v1.0

Mini-compilador para el lenguaje **KALX** — Cálculo Matemático Expresivo.  
Proyecto Individual — Curso Compiladores, Universidad Mariano Gálvez 2026.

## Instalación rápida

```bash
# Instalar dependencia
pip install ply

# o desde el archivo de requisitos
pip install -r requirements.txt
```

## Uso

### Modo 1: Interfaz Gráfica (GUI) — Recomendado para usuarios

```bash
# Abrir la interfaz gráfica
python compilador.py
```

**Características de la GUI:**
- 📝 **Editor integrado** — escriba código KALX directamente
- 📂 **Botones de ejemplos** — carga los 5 ejemplos válidos y los 5 con errores
- ▶ **Botón Compilar** — compila el código en tiempo real
- 🗑 **Botón Limpiar** — borra el editor y los resultados
- 📊 **Panel de resultados** con 6 pestañas:
  - **Tokens**: tabla de lexemas, tipos, línea, columna
  - **Símbolos**: variables y funciones declaradas
  - **Árbol**: árbol de derivación sintáctico (AST)
  - **Errores Léxicos**: caracteres/lexemas inválidos
  - **Errores Sintácticos**: errores de gramática
  - **Resumen**: estadísticas de compilación

**Funciones adicionales:**
- 📂 **Abrir**: carga archivos `.klx` existentes
- 💾 **Guardar**: guarda el código actual
- ⌨️ **Ctrl+Enter**: atajo para compilar rápidamente
- **?** **Ayuda**: muestra guía de uso

### Modo 2: Línea de Comandos — Para scripts y pruebas

```bash
python compilador.py <archivo.klx>
```

## Ejemplos incluidos

### Con GUI
Simplemente abra la GUI (`python compilador.py`) y haga clic en los botones de ejemplos.

### Con línea de comandos

```bash
# Programas válidos
python compilador.py tests/validos/test1.klx   # aritmética
python compilador.py tests/validos/test2.klx   # condicionales
python compilador.py tests/validos/test3.klx   # ciclo mientras
python compilador.py tests/validos/test4.klx   # ciclo para
python compilador.py tests/validos/test5.klx   # funciones

# Programas con errores
python compilador.py tests/errores/error1.klx  # falta ;
python compilador.py tests/errores/error2.klx  # char inválido
python compilador.py tests/errores/error3.klx  # ) sin cerrar
python compilador.py tests/errores/error4.klx  # expr sin cerrar
python compilador.py tests/errores/error5.klx  # errores mixtos
```

## Salida del compilador

```
=================================================================
   KALX COMPILADOR  v1.0
   Lenguaje de Cálculo Matemático Expresivo
   Extensión: .klx  |  Herramienta: Python + PLY
=================================================================

  Archivo : tests/validos/test1.klx

=================================================================
  1. ANÁLISIS LÉXICO
=================================================================

TABLA DE TOKENS:
  # │ Lexema     │ Tipo de Token │ Línea │ Col
  ──┼────────────┼───────────────┼───────┼────
  1 │ kalku      │ KALKU         │ 1     │ 1
  2 │ Aritmetica │ ID            │ 1     │ 7
  ...

TABLA DE SÍMBOLOS:
  Nombre   │ Tipo    │ Valor │ Línea │ Clase
  ─────────┼─────────┼───────┼───────┼──────
  a        │ entero  │ 10    │ 4     │ variable
  ...

ÁRBOL DE DERIVACIÓN:
─────────────────────────────────────────────────────────────────
Programa [ kalku 'Aritmetica' ]
└── ▸ bloque:
    ├── Declaracion [ entero a := ... ]
    ...

=================================================================
  RESULTADO: ✓  Programa KALX VÁLIDO
=================================================================
```

## Documentación

| Archivo | Contenido |
|---------|-----------|
| `MANUAL_USUARIO.md` | Cómo escribir programas en KALX |
| `DOCUMENTO_TECNICO.md` | Gramática, tokens, árboles de derivación y diseño del compilador |

## Estructura del proyecto

```
mini-compilador/
├── compilador.py          ← entrada principal (CLI y GUI)
├── gui_compilador.py      ← interfaz gráfica interactiva
├── requirements.txt
├── kalx/
│   ├── ast_nodes.py       ← nodos del AST
│   ├── lexer.py           ← analizador léxico (PLY)
│   └── parser.py          ← analizador sintáctico (PLY)
├── tests/
│   ├── validos/           ← 5 programas válidos
│   └── errores/           ← 5 programas con errores
├── MANUAL_USUARIO.md
└── DOCUMENTO_TECNICO.md
```
# Mini_Compilador
