"""
KALX – Analizador Léxico
Construido con PLY (Python Lex-Yacc)

Lenguaje KALX – Cálculo Matemático Expresivo
Extensión de archivo: .klx
"""
import logging
import ply.lex as lex

_logger = logging.getLogger("kalx.lex")
_logger.setLevel(logging.ERROR)

# ══════════════════════════════════════════════════════════════════════════════
# PALABRAS RESERVADAS DEL LENGUAJE KALX
# Mezcla creativa: español, latín matemático e inventadas
# ══════════════════════════════════════════════════════════════════════════════
reserved: dict = {
    # ── Estructura del programa ──────────────────────────────────────────────
    "kalku":    "KALKU",     # inicio del programa  (de "calcular" abreviado)
    "fin":      "FIN",       # cierra cualquier bloque abierto

    # ── Tipos de datos ───────────────────────────────────────────────────────
    "entero":   "ENTERO",    # número entero  (int)
    "decimal":  "DECIMAL",   # número decimal (float)
    "texto":    "TEXTO",     # cadena de caracteres (string)
    "bool":     "BOOL",      # valor booleano (boolean)

    # ── Literales booleanos ──────────────────────────────────────────────────
    "vero":     "VERO",      # verdadero / true  (latín "verum")
    "falso":    "FALSO",     # falso / false

    # ── Control de flujo ─────────────────────────────────────────────────────
    "si":       "SI",        # condicional  (if)
    "sino":     "SINO",      # alternativa  (else)
    "mientras": "MIENTRAS",  # ciclo mientras (while)
    "para":     "PARA",      # ciclo para     (for)
    "desde":    "DESDE",     # límite inferior del ciclo para  (from)
    "hasta":    "HASTA",     # límite superior del ciclo para  (to/until)

    # ── Funciones ────────────────────────────────────────────────────────────
    "funcion":  "FUNCION",   # definición de función
    "retorna":  "RETORNA",   # retorno de valor (return)

    # ── Entrada / Salida integrada ───────────────────────────────────────────
    "mostrar":  "MOSTRAR",   # imprime en pantalla (print)
    "leer":     "LEER",      # lee entrada estándar (input)

    # ── Operadores lógicos como palabras ─────────────────────────────────────
    "y":        "Y",         # AND lógico
    "o":        "O",         # OR  lógico
    "no":       "NO",        # NOT lógico

    # ── Función matemática integrada ─────────────────────────────────────────
    "raiz":     "RAIZ",      # raíz cuadrada: raiz(expr)
}

# ══════════════════════════════════════════════════════════════════════════════
# LISTA COMPLETA DE TOKENS
# ══════════════════════════════════════════════════════════════════════════════
tokens: tuple = (
    # Identificadores y literales
    "ID", "INT_NUM", "FLOAT_NUM", "STRING",

    # Comparación (2 caracteres primero para mayor prioridad)
    "EQ", "NEQ", "LE", "GE",
    # Comparación (1 carácter)
    "LT", "GT",

    # Aritméticos
    "PLUS", "MINUS", "TIMES", "DIVIDE", "MOD", "POWER",

    # Asignación y flecha de retorno
    "ASSIGN", "ARROW",

    # Delimitadores
    "LPAREN", "RPAREN", "COLON", "SEMICOLON", "COMMA",

) + tuple(reserved.values())


# ══════════════════════════════════════════════════════════════════════════════
# REGLAS DE TOKENS
# Las funciones tienen mayor prioridad que las cadenas en PLY.
# Los patrones más largos deben definirse como funciones.
# ══════════════════════════════════════════════════════════════════════════════

# ── Literales ─────────────────────────────────────────────────────────────────

def t_FLOAT_NUM(t):
    r"""\d+\.\d+"""
    # Expresión regular: uno o más dígitos, punto, uno o más dígitos
    t.value = float(t.value)
    return t


def t_INT_NUM(t):
    r"""\d+"""
    # Expresión regular: uno o más dígitos
    t.value = int(t.value)
    return t


def t_STRING(t):
    r'''"[^"\n]*"'''
    # Expresión regular: comilla, cualquier char excepto comilla/salto, comilla
    t.value = t.value[1:-1]   # elimina las comillas delimitadoras
    return t


def t_ID(t):
    r"""[a-zA-Z_][a-zA-Z_0-9]*"""
    # Expresión regular: letra o _ seguido de letras, _ o dígitos
    t.type = reserved.get(t.value, "ID")   # verifica si es palabra reservada
    return t


# ── Operadores multi-carácter (funciones para mayor prioridad) ────────────────

def t_ASSIGN(t):
    r""":="""
    return t


def t_ARROW(t):
    r"""->"""
    return t


def t_EQ(t):
    r"""=="""
    return t


def t_NEQ(t):
    r"""!="""
    return t


def t_LE(t):
    r"""<="""
    return t


def t_GE(t):
    r""">="""
    return t


# ── Operadores de un carácter (cadenas, menor prioridad) ─────────────────────
t_PLUS      = r"""\+"""
t_MINUS     = r"""-"""
t_TIMES     = r"""\*"""
t_DIVIDE    = r"""/"""
t_MOD       = r"""%"""
t_POWER     = r"""\^"""
t_LT        = r"""<"""
t_GT        = r""">"""
t_LPAREN    = r"""\("""
t_RPAREN    = r"""\)"""
t_COLON     = r""":"""
t_SEMICOLON = r""";"""
t_COMMA     = r""","""


# ── Comentarios (se descartan silenciosamente) ───────────────────────────────

def t_COMMENT_MULTI(t):
    r"""/\*(.|\n)*?\*/"""
    # Expresión regular: /* cualquier contenido incluyendo saltos */
    t.lexer.lineno += t.value.count("\n")
    # no retorna token → comentario ignorado


def t_COMMENT_SINGLE(t):
    r"""//[^\n]*"""
    # Expresión regular: // hasta fin de línea
    pass  # comentario ignorado


def t_newline(t):
    r"""\n+"""
    t.lexer.lineno += len(t.value)


t_ignore = " \t\r"   # espacios, tabulaciones y retornos de carro ignorados


# ══════════════════════════════════════════════════════════════════════════════
# TABLA DE ERRORES LÉXICOS  (lista de dicts)
# ══════════════════════════════════════════════════════════════════════════════
lex_errors: list = []
token_log:  list = []


def t_error(t):
    """Manejador de caracteres no reconocidos."""
    col = _find_col(t.lexer.lexdata, t.lexpos)
    lex_errors.append({
        "tipo":        "Léxico",
        "linea":       t.lexer.lineno,
        "columna":     col,
        "descripcion": f"Carácter no reconocido: '{t.value[0]}'",
        "causa":       "Símbolo no definido en el lenguaje KALX",
    })
    t.lexer.skip(1)   # avanza un carácter y continúa


# ══════════════════════════════════════════════════════════════════════════════
# UTILIDADES INTERNAS
# ══════════════════════════════════════════════════════════════════════════════

def _find_col(source: str, lexpos: int) -> int:
    """Calcula el número de columna (base 1) a partir de la posición absoluta."""
    last_nl = source.rfind("\n", 0, lexpos)
    return lexpos - last_nl   # base 1


# ══════════════════════════════════════════════════════════════════════════════
# API PÚBLICA
# ══════════════════════════════════════════════════════════════════════════════

def reset() -> None:
    """Limpia las tablas de tokens y errores para una nueva ejecución."""
    global lex_errors, token_log
    lex_errors = []
    token_log  = []


def build_lexer(**kw) -> lex.Lexer:
    """Construye y devuelve una instancia del analizador léxico PLY."""
    return lex.lex(errorlog=_logger, **kw)


def tokenize(source: str) -> list:
    """
    Tokeniza el código fuente completo.

    Retorna una lista de dicts:
        lexema, tipo, linea, columna
    y acumula errores en lex_errors.
    """
    reset()
    lx = build_lexer()
    lx.input(source)
    toks = []
    while True:
        tok = lx.token()
        if not tok:
            break
        col = _find_col(lx.lexdata, tok.lexpos)
        toks.append({
            "lexema":  str(tok.value),
            "tipo":    tok.type,
            "linea":   tok.lineno,
            "columna": col,
        })
    token_log.extend(toks)
    return toks
