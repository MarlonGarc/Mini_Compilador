"""
KALX – Nodos del Árbol de Sintaxis Abstracta (AST)

Cada nodo representa una construcción del lenguaje KALX.
El método children() retorna los hijos para renderizar el árbol.
"""


def render_tree(node, prefix="", is_last=True):
    """Renderiza un nodo AST como árbol ASCII."""
    connector = "└── " if is_last else "├── "
    lines = prefix + connector + repr(node) + "\n"
    child_prefix = prefix + ("    " if is_last else "│   ")
    if isinstance(node, Node):
        kids = [c for c in node.children() if c is not None]
        for i, kid in enumerate(kids):
            lines += render_tree(kid, child_prefix, i == len(kids) - 1)
    return lines


class Node:
    """Nodo base del AST."""

    def __repr__(self):
        return self.__class__.__name__

    def children(self):
        return []

    def render(self):
        return repr(self) + "\n" + "".join(
            render_tree(kid, "", i == len(self.children()) - 1)
            for i, kid in enumerate(self.children())
        )


class _Leaf(Node):
    """Nodo hoja etiquetado (sin hijos)."""

    def __init__(self, label):
        self._label = label

    def __repr__(self):
        return self._label

    def children(self):
        return []


# ──────────────────────────────────────────────────────────────────────────────
# NODO RAÍZ
# ──────────────────────────────────────────────────────────────────────────────

class ProgramNode(Node):
    def __init__(self, name, body, lineno=0):
        self.name   = name
        self.body   = body      # list[Node]
        self.lineno = lineno

    def __repr__(self):
        return f"Programa [ kalku '{self.name}' ]"

    def children(self):
        return [_Leaf("▸ bloque:")] + self.body


# ──────────────────────────────────────────────────────────────────────────────
# DECLARACIONES Y ASIGNACIONES
# ──────────────────────────────────────────────────────────────────────────────

class DeclarationNode(Node):
    def __init__(self, tipo, name, value=None, lineno=0):
        self.tipo   = tipo
        self.name   = name
        self.value  = value
        self.lineno = lineno

    def __repr__(self):
        suffix = " := ..." if self.value is not None else ""
        return f"Declaracion [ {self.tipo} {self.name}{suffix} ]"

    def children(self):
        cs = [_Leaf(f"tipo: {self.tipo}"), _Leaf(f"id: {self.name}")]
        if self.value is not None:
            cs.append(self.value)
        return cs


class AssignNode(Node):
    def __init__(self, name, value, lineno=0):
        self.name   = name
        self.value  = value
        self.lineno = lineno

    def __repr__(self):
        return f"Asignacion [ {self.name} := ... ]"

    def children(self):
        return [_Leaf(f"id: {self.name}"), self.value]


# ──────────────────────────────────────────────────────────────────────────────
# ESTRUCTURAS DE CONTROL
# ──────────────────────────────────────────────────────────────────────────────

class IfNode(Node):
    def __init__(self, cond, then_body, else_body=None, lineno=0):
        self.cond      = cond
        self.then_body = then_body
        self.else_body = else_body
        self.lineno    = lineno

    def __repr__(self):
        has_else = " (con sino)" if self.else_body else ""
        return f"Si{has_else}"

    def children(self):
        cs = [_Leaf("▸ condicion:"), self.cond,
              _Leaf("▸ entonces:")] + self.then_body
        if self.else_body:
            cs += [_Leaf("▸ sino:")] + self.else_body
        return cs


class WhileNode(Node):
    def __init__(self, cond, body, lineno=0):
        self.cond   = cond
        self.body   = body
        self.lineno = lineno

    def __repr__(self):
        return "Mientras [ ciclo ]"

    def children(self):
        return [_Leaf("▸ condicion:"), self.cond,
                _Leaf("▸ cuerpo:")] + self.body


class ForNode(Node):
    def __init__(self, tipo, var, desde, hasta, body, lineno=0):
        self.tipo   = tipo
        self.var    = var
        self.desde  = desde   # expresión inicio
        self.hasta  = hasta   # expresión fin
        self.body   = body
        self.lineno = lineno

    def __repr__(self):
        return f"Para [ {self.tipo} {self.var} desde ... hasta ... ]"

    def children(self):
        return [
            _Leaf(f"var: {self.tipo} {self.var}"),
            _Leaf("▸ desde:"), self.desde,
            _Leaf("▸ hasta:"), self.hasta,
            _Leaf("▸ cuerpo:"),
        ] + self.body


# ──────────────────────────────────────────────────────────────────────────────
# FUNCIONES
# ──────────────────────────────────────────────────────────────────────────────

class FuncDefNode(Node):
    def __init__(self, name, params, ret_type, body, lineno=0):
        self.name     = name
        self.params   = params    # list[(tipo_str, nombre_str)]
        self.ret_type = ret_type
        self.body     = body
        self.lineno   = lineno

    def __repr__(self):
        pstr = ", ".join(f"{t} {n}" for t, n in self.params)
        return f"Funcion [ {self.name}({pstr}) -> {self.ret_type} ]"

    def children(self):
        pstr = ", ".join(f"{t} {n}" for t, n in self.params) or "—"
        return [
            _Leaf(f"params: ({pstr})"),
            _Leaf(f"retorna tipo: {self.ret_type}"),
            _Leaf("▸ cuerpo:"),
        ] + self.body


class ReturnNode(Node):
    def __init__(self, value, lineno=0):
        self.value  = value
        self.lineno = lineno

    def __repr__(self):
        return "Retorna"

    def children(self):
        return [self.value]


class FuncCallNode(Node):
    def __init__(self, name, args, lineno=0):
        self.name   = name
        self.args   = args
        self.lineno = lineno

    def __repr__(self):
        return f"LlamadaFuncion [ {self.name}(...) ]"

    def children(self):
        return self.args if self.args else [_Leaf("(sin argumentos)")]


# ──────────────────────────────────────────────────────────────────────────────
# E/S INTEGRADA
# ──────────────────────────────────────────────────────────────────────────────

class PrintNode(Node):
    def __init__(self, value, lineno=0):
        self.value  = value
        self.lineno = lineno

    def __repr__(self):
        return "Mostrar"

    def children(self):
        return [self.value]


class ReadNode(Node):
    def __init__(self, var, lineno=0):
        self.var    = var
        self.lineno = lineno

    def __repr__(self):
        return f"Leer [ '{self.var}' ]"

    def children(self):
        return [_Leaf(f"variable: {self.var}")]


# ──────────────────────────────────────────────────────────────────────────────
# EXPRESIONES
# ──────────────────────────────────────────────────────────────────────────────

class BinOpNode(Node):
    def __init__(self, op, left, right, lineno=0):
        self.op     = op
        self.left   = left
        self.right  = right
        self.lineno = lineno

    def __repr__(self):
        return f"BinOp [ {self.op} ]"

    def children(self):
        return [self.left, self.right]


class UnaryOpNode(Node):
    def __init__(self, op, operand, lineno=0):
        self.op      = op
        self.operand = operand
        self.lineno  = lineno

    def __repr__(self):
        return f"UnaryOp [ {self.op} ]"

    def children(self):
        return [self.operand]


class SqrtNode(Node):
    def __init__(self, expr, lineno=0):
        self.expr   = expr
        self.lineno = lineno

    def __repr__(self):
        return "Raiz [ raiz(...) ]"

    def children(self):
        return [self.expr]


# ──────────────────────────────────────────────────────────────────────────────
# LITERALES E IDENTIFICADORES
# ──────────────────────────────────────────────────────────────────────────────

class IntLitNode(Node):
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Entero [ {self.value} ]"


class FloatLitNode(Node):
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Decimal [ {self.value} ]"


class StringLitNode(Node):
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f'Texto [ "{self.value}" ]'


class BoolLitNode(Node):
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Bool [ {'vero' if self.value else 'falso'} ]"


class IdentNode(Node):
    def __init__(self, name, lineno=0):
        self.name   = name
        self.lineno = lineno

    def __repr__(self):
        return f"ID [ '{self.name}' ]"
