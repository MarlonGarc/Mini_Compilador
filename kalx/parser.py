"""
KALX – Analizador Sintáctico
Construido con PLY (Python Lex-Yacc)

Gramática LALR(1) para el lenguaje KALX.
Construye el AST y la tabla de símbolos durante el análisis.
"""
import logging
import ply.yacc as yacc

from kalx.lexer import tokens, build_lexer   # PLY requiere 'tokens' en este módulo
from kalx.ast_nodes import (
    ProgramNode, DeclarationNode, AssignNode,
    IfNode, WhileNode, ForNode,
    FuncDefNode, ReturnNode, FuncCallNode,
    PrintNode, ReadNode,
    BinOpNode, UnaryOpNode, SqrtNode,
    IntLitNode, FloatLitNode, StringLitNode, BoolLitNode, IdentNode,
)

_logger = logging.getLogger("kalx.parser")
_logger.setLevel(logging.ERROR)

# ══════════════════════════════════════════════════════════════════════════════
# ESTADO GLOBAL  (se limpia con reset() antes de cada análisis)
# ══════════════════════════════════════════════════════════════════════════════
symbol_table:  list = []   # tabla de símbolos
syntax_errors: list = []   # tabla de errores sintácticos
_source: str = ""           # código fuente actual (para calcular columnas)


# ══════════════════════════════════════════════════════════════════════════════
# PRECEDENCIA DE OPERADORES  (de menor a mayor prioridad)
# ══════════════════════════════════════════════════════════════════════════════
precedence = (
    ("left",  "O"),
    ("left",  "Y"),
    ("right", "NO"),
    ("left",  "EQ", "NEQ"),
    ("left",  "LT", "GT", "LE", "GE"),
    ("left",  "PLUS", "MINUS"),
    ("left",  "TIMES", "DIVIDE", "MOD"),
    ("right", "POWER"),
    ("right", "UMINUS"),
)


# ══════════════════════════════════════════════════════════════════════════════
# GRAMÁTICA  –  REGLAS BNF
# ══════════════════════════════════════════════════════════════════════════════

# ── Programa ──────────────────────────────────────────────────────────────────

def p_programa(p):
    """programa : KALKU ID COLON bloque FIN"""
    p[0] = ProgramNode(p[2], p[4], p.lineno(1))


# ── Bloque de instrucciones ───────────────────────────────────────────────────

def p_bloque_lista(p):
    """bloque : bloque instruccion"""
    p[0] = p[1] + [p[2]]


def p_bloque_vacio(p):
    """bloque : empty"""
    p[0] = []


def p_empty(p):
    """empty :"""
    p[0] = None


# ── Instrucciones ─────────────────────────────────────────────────────────────

def p_instr_declaracion(p):
    """instruccion : declaracion"""
    p[0] = p[1]


def p_instr_asignacion(p):
    """instruccion : asignacion"""
    p[0] = p[1]


def p_instr_si(p):
    """instruccion : si_stmt"""
    p[0] = p[1]


def p_instr_mientras(p):
    """instruccion : mientras_stmt"""
    p[0] = p[1]


def p_instr_para(p):
    """instruccion : para_stmt"""
    p[0] = p[1]


def p_instr_funcion(p):
    """instruccion : funcion_def"""
    p[0] = p[1]


def p_instr_retorna(p):
    """instruccion : retorna_stmt"""
    p[0] = p[1]


def p_instr_mostrar(p):
    """instruccion : mostrar_stmt"""
    p[0] = p[1]


def p_instr_leer(p):
    """instruccion : leer_stmt"""
    p[0] = p[1]


def p_instr_llamada(p):
    """instruccion : func_call SEMICOLON"""
    p[0] = p[1]


# ── Tipos de datos ────────────────────────────────────────────────────────────

def p_tipo(p):
    """tipo : ENTERO
            | DECIMAL
            | TEXTO
            | BOOL"""
    p[0] = p[1]


# ── Declaración de variables ──────────────────────────────────────────────────

def p_declaracion_con_valor(p):
    """declaracion : tipo ID ASSIGN expresion SEMICOLON"""
    _add_symbol(p[2], p[1], p[4], p.lineno(2), _col(p.lexpos(2)))
    p[0] = DeclarationNode(p[1], p[2], p[4], p.lineno(2))


def p_declaracion_sin_valor(p):
    """declaracion : tipo ID SEMICOLON"""
    _add_symbol(p[2], p[1], None, p.lineno(2), _col(p.lexpos(2)))
    p[0] = DeclarationNode(p[1], p[2], None, p.lineno(2))


# ── Asignación ────────────────────────────────────────────────────────────────

def p_asignacion(p):
    """asignacion : ID ASSIGN expresion SEMICOLON"""
    p[0] = AssignNode(p[1], p[3], p.lineno(1))


# ── Condicional si / sino ─────────────────────────────────────────────────────

def p_si_con_sino(p):
    """si_stmt : SI LPAREN expresion RPAREN COLON bloque SINO COLON bloque FIN"""
    p[0] = IfNode(p[3], p[6], p[9], p.lineno(1))


def p_si_sin_sino(p):
    """si_stmt : SI LPAREN expresion RPAREN COLON bloque FIN"""
    p[0] = IfNode(p[3], p[6], None, p.lineno(1))


# ── Ciclo mientras ────────────────────────────────────────────────────────────

def p_mientras_stmt(p):
    """mientras_stmt : MIENTRAS LPAREN expresion RPAREN COLON bloque FIN"""
    p[0] = WhileNode(p[3], p[6], p.lineno(1))


# ── Ciclo para  (sintaxis: para tipo id desde expr hasta expr : bloque fin) ──

def p_para_stmt(p):
    """para_stmt : PARA tipo ID DESDE expresion HASTA expresion COLON bloque FIN"""
    _add_symbol(p[3], p[2], p[5], p.lineno(3), _col(p.lexpos(3)))
    p[0] = ForNode(p[2], p[3], p[5], p[7], p[9], p.lineno(1))


# ── Definición de función ─────────────────────────────────────────────────────

def p_funcion_con_params(p):
    """funcion_def : FUNCION ID LPAREN params RPAREN ARROW tipo COLON bloque FIN"""
    _add_symbol(p[2], f"funcion->{p[7]}", None,
                p.lineno(2), _col(p.lexpos(2)), kind="funcion")
    p[0] = FuncDefNode(p[2], p[4], p[7], p[9], p.lineno(1))


def p_funcion_sin_params(p):
    """funcion_def : FUNCION ID LPAREN RPAREN ARROW tipo COLON bloque FIN"""
    _add_symbol(p[2], f"funcion->{p[6]}", None,
                p.lineno(2), _col(p.lexpos(2)), kind="funcion")
    p[0] = FuncDefNode(p[2], [], p[6], p[8], p.lineno(1))


def p_params_multiple(p):
    """params : params COMMA tipo ID"""
    p[0] = p[1] + [(p[3], p[4])]


def p_params_uno(p):
    """params : tipo ID"""
    p[0] = [(p[1], p[2])]


# ── Retorna ───────────────────────────────────────────────────────────────────

def p_retorna_stmt(p):
    """retorna_stmt : RETORNA expresion SEMICOLON"""
    p[0] = ReturnNode(p[2], p.lineno(1))


# ── Mostrar (print) ───────────────────────────────────────────────────────────

def p_mostrar_stmt(p):
    """mostrar_stmt : MOSTRAR LPAREN expresion RPAREN SEMICOLON"""
    p[0] = PrintNode(p[3], p.lineno(1))


# ── Leer (input) ──────────────────────────────────────────────────────────────

def p_leer_stmt(p):
    """leer_stmt : LEER LPAREN ID RPAREN SEMICOLON"""
    p[0] = ReadNode(p[3], p.lineno(1))


# ── Llamada a función ─────────────────────────────────────────────────────────

def p_func_call_con_args(p):
    """func_call : ID LPAREN args RPAREN"""
    p[0] = FuncCallNode(p[1], p[3], p.lineno(1))


def p_func_call_sin_args(p):
    """func_call : ID LPAREN RPAREN"""
    p[0] = FuncCallNode(p[1], [], p.lineno(1))


def p_args_multiple(p):
    """args : args COMMA expresion"""
    p[0] = p[1] + [p[3]]


def p_args_uno(p):
    """args : expresion"""
    p[0] = [p[1]]


# ══════════════════════════════════════════════════════════════════════════════
# EXPRESIONES  (precedencia controlada por la tabla precedence)
# ══════════════════════════════════════════════════════════════════════════════

def p_expr_binop(p):
    """expresion : expresion PLUS   expresion
                 | expresion MINUS  expresion
                 | expresion TIMES  expresion
                 | expresion DIVIDE expresion
                 | expresion MOD    expresion
                 | expresion POWER  expresion
                 | expresion EQ     expresion
                 | expresion NEQ    expresion
                 | expresion LT     expresion
                 | expresion GT     expresion
                 | expresion LE     expresion
                 | expresion GE     expresion
                 | expresion Y      expresion
                 | expresion O      expresion"""
    p[0] = BinOpNode(p[2], p[1], p[3], p.lineno(2))


def p_expr_no(p):
    """expresion : NO expresion"""
    p[0] = UnaryOpNode("no", p[2], p.lineno(1))


def p_expr_uminus(p):
    """expresion : MINUS expresion %prec UMINUS"""
    p[0] = UnaryOpNode("-", p[2], p.lineno(1))


def p_expr_grupo(p):
    """expresion : LPAREN expresion RPAREN"""
    p[0] = p[2]


def p_expr_int(p):
    """expresion : INT_NUM"""
    p[0] = IntLitNode(p[1])


def p_expr_float(p):
    """expresion : FLOAT_NUM"""
    p[0] = FloatLitNode(p[1])


def p_expr_string(p):
    """expresion : STRING"""
    p[0] = StringLitNode(p[1])


def p_expr_vero(p):
    """expresion : VERO"""
    p[0] = BoolLitNode(True)


def p_expr_falso(p):
    """expresion : FALSO"""
    p[0] = BoolLitNode(False)


def p_expr_id(p):
    """expresion : ID"""
    p[0] = IdentNode(p[1], p.lineno(1))


def p_expr_llamada(p):
    """expresion : func_call"""
    p[0] = p[1]


def p_expr_raiz(p):
    """expresion : RAIZ LPAREN expresion RPAREN"""
    p[0] = SqrtNode(p[3], p.lineno(1))


# ══════════════════════════════════════════════════════════════════════════════
# MANEJADOR DE ERRORES SINTÁCTICOS
# ══════════════════════════════════════════════════════════════════════════════

def p_error(p):
    if p:
        syntax_errors.append({
            "tipo":        "Sintáctico",
            "linea":       p.lineno,
            "columna":     _col(p.lexpos) if p.lexpos is not None else "?",
            "descripcion": f"Token inesperado: '{p.value}' (tipo: {p.type})",
            "causa":       "Estructura inválida o token fuera de lugar en el programa",
        })
    else:
        syntax_errors.append({
            "tipo":        "Sintáctico",
            "linea":       "—",
            "columna":     "—",
            "descripcion": "Fin de archivo inesperado",
            "causa":       "El programa está incompleto; probablemente falta un 'fin'",
        })


# ══════════════════════════════════════════════════════════════════════════════
# UTILIDADES INTERNAS
# ══════════════════════════════════════════════════════════════════════════════

def _col(lexpos) -> int:
    """Convierte posición absoluta a número de columna (base 1)."""
    if not _source or lexpos is None:
        return 0
    last_nl = _source.rfind("\n", 0, lexpos)
    return lexpos - last_nl


def _add_symbol(name: str, tipo: str, valor_node, linea: int, col: int,
                kind: str = "variable") -> None:
    """Registra un símbolo en la tabla; evita duplicados por nombre."""
    for s in symbol_table:
        if s["nombre"] == name:
            return
    # Extrae valor literal si es posible
    val = "—"
    if valor_node is not None:
        if hasattr(valor_node, "value"):
            val = str(valor_node.value)
        else:
            val = str(valor_node)
    symbol_table.append({
        "nombre":  name,
        "tipo":    tipo,
        "valor":   val,
        "linea":   linea,
        "columna": col,
        "clase":   kind,
    })


# ══════════════════════════════════════════════════════════════════════════════
# API PÚBLICA
# ══════════════════════════════════════════════════════════════════════════════

def reset() -> None:
    """Limpia el estado para una nueva ejecución."""
    global symbol_table, syntax_errors, _source
    symbol_table  = []
    syntax_errors = []
    _source       = ""


def build_parser(**kw):
    """Construye y devuelve el parser PLY (sin generar archivos en disco)."""
    return yacc.yacc(debug=False, write_tables=0, errorlog=_logger, **kw)


def parse(source: str, parser=None, lexer=None):
    """
    Analiza sintácticamente el código fuente.

    Retorna el nodo raíz del AST o None si hay errores críticos.
    Los errores se acumulan en syntax_errors.
    """
    global _source
    reset()
    _source = source
    if parser is None:
        parser = build_parser()
    if lexer is None:
        lexer = build_lexer()
    try:
        return parser.parse(source, lexer=lexer)
    except Exception:
        return None
