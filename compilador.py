#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KALX Compilador v1.0
====================
Mini-compilador para el lenguaje KALX.

Uso:
    python compilador.py <archivo.klx>

Etapas:
    1. Análisis léxico   – tokeniza y detecta errores léxicos
    2. Análisis sintáctico – construye el AST y detecta errores sintácticos

Salida:
    · Tabla de tokens
    · Tabla de símbolos
    · Árbol de derivación
    · Tabla de errores léxicos
    · Tabla de errores sintácticos
"""

import sys
import os
import tkinter as tk

# Fuerza UTF-8 en la consola Windows para mostrar el árbol correctamente
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import kalx.lexer  as lex_mod
import kalx.parser as par_mod
from kalx.ast_nodes import Node, render_tree


# ══════════════════════════════════════════════════════════════════════════════
# FORMATEO DE SALIDA
# ══════════════════════════════════════════════════════════════════════════════

SEP  = "=" * 65
DASH = "─" * 65


def _banner() -> None:
    print(SEP)
    print("   KALX COMPILADOR  v1.0")
    print("   Lenguaje de Cálculo Matemático Expresivo")
    print("   Extensión: .klx  |  Herramienta: Python + PLY")
    print(SEP)


def _section(title: str) -> None:
    print(f"\n{SEP}")
    print(f"  {title}")
    print(SEP)


def _print_table(headers: list, rows: list, title: str = "") -> None:
    """Imprime una tabla con bordes simples."""
    if not rows:
        if title:
            print(f"\n{title}")
        print("  (sin entradas)")
        return

    widths = [len(str(h)) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(str(cell)))

    fmt   = "  " + " | ".join(f"{{:<{w}}}" for w in widths)
    sep_r = "  " + "-+-".join("-" * w for w in widths)

    if title:
        print(f"\n{title}")
    print(fmt.format(*headers))
    print(sep_r)
    for row in rows:
        print(fmt.format(*[str(c) for c in row]))


def _print_tree(node, prefix: str = "", is_last: bool = True) -> None:
    """Imprime el árbol de derivación AST en la consola."""
    connector = "+-- " if is_last else "+-- "
    label = repr(node) if isinstance(node, Node) else str(node)
    print(prefix + connector + label)
    child_pref = prefix + ("    " if is_last else "|   ")
    if isinstance(node, Node):
        kids = [c for c in node.children() if c is not None]
        for i, kid in enumerate(kids):
            _print_tree(kid, child_pref, i == len(kids) - 1)


# ══════════════════════════════════════════════════════════════════════════════
# FUNCIÓN PRINCIPAL
# ══════════════════════════════════════════════════════════════════════════════

def main() -> None:
    # Si no hay argumentos, lanzar la GUI
    if len(sys.argv) == 1:
        try:
            from gui_compilador import KALXCompiladoGUI
            root = tk.Tk()
            app = KALXCompiladoGUI(root)
            root.mainloop()
            return
        except ImportError:
            print("Error: No se pudo importar la GUI. Asegúrese de que gui_compilador.py está presente.")
            sys.exit(1)
    
    # Si hay argumentos, usar el modo línea de comandos
    if len(sys.argv) != 2:
        print("Uso: python compilador.py <archivo.klx>")
        sys.exit(1)

    filepath = sys.argv[1]
    if not os.path.exists(filepath):
        print(f"Error: el archivo '{filepath}' no existe.")
        sys.exit(1)

    with open(filepath, encoding="utf-8") as f:
        source = f.read()

    _banner()
    print(f"\n  Archivo : {filepath}")
    print(f"  Tamaño  : {len(source)} caracteres  |  "
          f"{source.count(chr(10)) + 1} líneas")

    # ── 1. ANÁLISIS LÉXICO ────────────────────────────────────────────────────
    _section("1. ANÁLISIS LÉXICO")

    lex_mod.reset()
    tokens = lex_mod.tokenize(source)

    # Tabla de tokens
    _print_table(
        ["#", "Lexema", "Tipo de Token", "Línea", "Col"],
        [(i + 1, t["lexema"], t["tipo"], t["linea"], t["columna"])
         for i, t in enumerate(tokens)],
        title="TABLA DE TOKENS:",
    )

    # Errores léxicos
    print(f"\nERRORES LÉXICOS:")
    if lex_mod.lex_errors:
        _print_table(
            ["Tipo", "Línea", "Col", "Descripción", "Causa"],
            [(e["tipo"], e["linea"], e["columna"],
              e["descripcion"], e["causa"])
             for e in lex_mod.lex_errors],
        )
    else:
        print("  ✓ Sin errores léxicos")

    # ── 2. ANÁLISIS SINTÁCTICO ────────────────────────────────────────────────
    _section("2. ANÁLISIS SINTÁCTICO")

    lexer  = lex_mod.build_lexer()
    parser = par_mod.build_parser()

    ast = par_mod.parse(source, parser=parser, lexer=lexer)

    # Tabla de símbolos
    print("\nTABLA DE SÍMBOLOS:")
    if par_mod.symbol_table:
        _print_table(
            ["Nombre", "Tipo", "Valor Inicial", "Línea", "Col", "Clase"],
            [(s["nombre"], s["tipo"], s["valor"],
              s["linea"], s["columna"], s["clase"])
             for s in par_mod.symbol_table],
        )
    else:
        print("  (sin símbolos registrados)")

    # Árbol de derivación
    print(f"\nÁRBOL DE DERIVACIÓN:")
    print(DASH)
    if ast is not None:
        print(repr(ast))
        child_prefix = ""
        kids = [c for c in ast.children() if c is not None]
        for i, kid in enumerate(kids):
            _print_tree(kid, child_prefix, i == len(kids) - 1)
    else:
        print("  (árbol no disponible — existen errores sintácticos)")

    # Errores sintácticos
    print(f"\nERRORES SINTÁCTICOS:")
    if par_mod.syntax_errors:
        _print_table(
            ["Tipo", "Línea", "Col", "Descripción", "Causa"],
            [(e["tipo"], e["linea"], e["columna"],
              e["descripcion"], e["causa"])
             for e in par_mod.syntax_errors],
        )
    else:
        print("  ✓ Sin errores sintácticos")

    # ── RESUMEN ───────────────────────────────────────────────────────────────
    total_lex = len(lex_mod.lex_errors)
    total_syn = len(par_mod.syntax_errors)
    total     = total_lex + total_syn

    print(f"\n{SEP}")
    if total == 0:
        print("  RESULTADO: ✓  Programa KALX VÁLIDO")
    else:
        print(f"  RESULTADO: ✗  Se encontraron {total} error(es)  "
              f"[léxicos: {total_lex}  |  sintácticos: {total_syn}]")
    print(SEP + "\n")

    sys.exit(0 if total == 0 else 1)


if __name__ == "__main__":
    main()
