#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GUI KALX Compilador v1.0
=========================
Interfaz gráfica interactiva para compilar archivos KALX.

Características:
  • Editor de código integrado
  • Carga de ejemplos predefinidos
  • Compilación en tiempo real
  • Visualización de tokens, símbolos, árbol, errores
  • Panel de información completo
"""

import sys
import os
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
from pathlib import Path
import io
import traceback

# Fuerza UTF-8 en Windows
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

# Importar módulos del compilador
try:
    import kalx.lexer as lex_mod
    import kalx.parser as par_mod
    from kalx.ast_nodes import Node
except ImportError as e:
    print(f"Error: No se pudieron importar los módulos del compilador: {e}")
    sys.exit(1)


class KALXCompiladoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("KALX Compilador v1.0 - Editor Interactivo")
        self.root.geometry("1600x900")
        self.root.configure(bg="#f0f0f0")
        
        # Obtener la ruta base del proyecto
        self.base_path = Path(__file__).parent
        
        # Rutas de ejemplos
        validos_path = self.base_path / "tests" / "validos"
        errores_path = self.base_path / "tests" / "errores"
        
        self.ejemplos_validos = sorted(list(validos_path.glob("*.klx"))) if validos_path.exists() else []
        self.ejemplos_errores = sorted(list(errores_path.glob("*.klx"))) if errores_path.exists() else []
        
        # Variables de compilación
        self.last_tokens = []
        self.last_symbols = []
        self.last_ast = None
        self.last_lex_errors = []
        self.last_syn_errors = []
        self.current_file = None
        
        # Crear UI
        self._create_ui()
        
        # Mostrar información de bienvenida
        self.status_var.set("✓ Listo para compilar. Escriba código o cargue un ejemplo.")
        
    def _create_ui(self):
        """Crear interfaz de usuario"""
        # ═══ BARRA DE MENÚ SUPERIOR ═══
        menu_frame = ttk.Frame(self.root)
        menu_frame.pack(fill=tk.X, padx=5, pady=(5, 0))
        
        ttk.Button(menu_frame, text="📂 Abrir", command=self._abrir_archivo).pack(side=tk.LEFT, padx=2)
        ttk.Button(menu_frame, text="💾 Guardar", command=self._guardar_archivo).pack(side=tk.LEFT, padx=2)
        ttk.Separator(menu_frame, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=5)
        ttk.Button(menu_frame, text="? Ayuda", command=self._mostrar_ayuda).pack(side=tk.LEFT, padx=2)
        
        # ═══ PANEL PRINCIPAL ═══
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # ═══ PANEL IZQUIERDO (Editor + Botones) ═══
        left_frame = ttk.Frame(main_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        # Label para editor
        editor_label = ttk.Label(left_frame, text="📝 EDITOR DE CÓDIGO KALX", 
                                font=("Arial", 11, "bold"))
        editor_label.pack(pady=(0, 5))
        
        # Editor de texto con números de línea simulados
        editor_container = ttk.Frame(left_frame)
        editor_container.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Editor de texto
        self.editor = scrolledtext.ScrolledText(editor_container, height=20, width=50, 
                                                font=("Courier New", 10), wrap=tk.WORD,
                                                bg="white", fg="black")
        self.editor.pack(fill=tk.BOTH, expand=True)
        
        # Bind Ctrl+Enter para compilar rápidamente
        self.editor.bind("<Control-Return>", lambda e: self._compilar())
        
        # ═══ PANEL DE EJEMPLOS ═══
        examples_frame = ttk.LabelFrame(left_frame, text="📂 EJEMPLOS", padding=5)
        examples_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Ejemplos válidos
        if self.ejemplos_validos:
            ttk.Label(examples_frame, text="✓ Válidos:", 
                     font=("Arial", 9, "bold")).pack(anchor=tk.W, pady=(0, 3))
            valid_frame = ttk.Frame(examples_frame)
            valid_frame.pack(fill=tk.X, padx=10, pady=(0, 5))
            
            for ejemplo in self.ejemplos_validos[:5]:  # Limitar a 5 botones
                btn = ttk.Button(valid_frame, text=ejemplo.stem, 
                               command=lambda e=ejemplo: self._cargar_ejemplo(e))
                btn.pack(side=tk.LEFT, padx=2)
        
        # Ejemplos con errores
        if self.ejemplos_errores:
            ttk.Label(examples_frame, text="✗ Con Errores:", 
                     font=("Arial", 9, "bold")).pack(anchor=tk.W, pady=(0, 3))
            error_frame = ttk.Frame(examples_frame)
            error_frame.pack(fill=tk.X, padx=10)
            
            for ejemplo in self.ejemplos_errores[:5]:  # Limitar a 5 botones
                btn = ttk.Button(error_frame, text=ejemplo.stem, 
                               command=lambda e=ejemplo: self._cargar_ejemplo(e))
                btn.pack(side=tk.LEFT, padx=2)
        
        # ═══ PANEL DE CONTROLES ═══
        controls_frame = ttk.Frame(left_frame)
        controls_frame.pack(fill=tk.X, pady=(0, 5))
        
        self.compile_btn = ttk.Button(controls_frame, text="▶ COMPILAR", 
                                     command=self._compilar)
        self.compile_btn.pack(side=tk.LEFT, padx=2, fill=tk.X, expand=True)
        
        clear_btn = ttk.Button(controls_frame, text="🗑 LIMPIAR", 
                              command=self._limpiar)
        clear_btn.pack(side=tk.LEFT, padx=2, fill=tk.X, expand=True)
        
        # Status bar
        self.status_var = tk.StringVar(value="Listo")
        status_bar = ttk.Label(left_frame, textvariable=self.status_var, relief=tk.SUNKEN, 
                              font=("Arial", 9))
        status_bar.pack(fill=tk.X, pady=(5, 0))
        
        # ═══ PANEL DERECHO (Resultados) ═══
        right_frame = ttk.Frame(main_frame, width=400)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        right_label = ttk.Label(right_frame, text="📊 RESULTADOS DE COMPILACIÓN", 
                               font=("Arial", 11, "bold"))
        right_label.pack(pady=(0, 5))
        
        # Tabs para diferentes vistas
        self.notebook = ttk.Notebook(right_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Tab 1: Tabla de Tokens
        self.tokens_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.tokens_frame, text="📋 Tokens")
        self.tokens_text = scrolledtext.ScrolledText(self.tokens_frame, font=("Courier New", 9), 
                                                     height=20, width=40, bg="white", fg="black")
        self.tokens_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Tab 2: Tabla de Símbolos
        self.symbols_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.symbols_frame, text="🔤 Símbolos")
        self.symbols_text = scrolledtext.ScrolledText(self.symbols_frame, font=("Courier New", 9), 
                                                      height=20, width=40, bg="white", fg="black")
        self.symbols_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Tab 3: Árbol de Derivación
        self.tree_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.tree_frame, text="🌳 Árbol")
        self.tree_text = scrolledtext.ScrolledText(self.tree_frame, font=("Courier New", 9), 
                                                   height=20, width=40, bg="white", fg="black")
        self.tree_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Tab 4: Errores Léxicos
        self.lex_errors_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.lex_errors_frame, text="❌ Errores Léxicos")
        self.lex_errors_text = scrolledtext.ScrolledText(self.lex_errors_frame, font=("Courier New", 9), 
                                                         height=20, width=40, bg="white", fg="black")
        self.lex_errors_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Tab 5: Errores Sintácticos
        self.syn_errors_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.syn_errors_frame, text="❌ Errores Sintácticos")
        self.syn_errors_text = scrolledtext.ScrolledText(self.syn_errors_frame, font=("Courier New", 9), 
                                                         height=20, width=40, bg="white", fg="black")
        self.syn_errors_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Tab 6: Resumen
        self.summary_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.summary_frame, text="📊 Resumen")
        self.summary_text = scrolledtext.ScrolledText(self.summary_frame, font=("Courier New", 10), 
                                                      height=20, width=40, bg="white", fg="black")
        self.summary_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
    def _cargar_ejemplo(self, filepath):
        """Cargar un archivo de ejemplo en el editor"""
        try:
            with open(filepath, encoding="utf-8") as f:
                contenido = f.read()
            self.editor.delete(1.0, tk.END)
            self.editor.insert(1.0, contenido)
            self.current_file = filepath
            self.status_var.set(f"✓ Ejemplo cargado: {filepath.name}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar el archivo:\n{e}")
            self.status_var.set("✗ Error al cargar archivo")
    
    def _abrir_archivo(self):
        """Abrir un archivo .klx"""
        filepath = filedialog.askopenfilename(
            title="Abrir archivo KALX",
            filetypes=[("Archivos KALX", "*.klx"), ("Todos", "*.*")],
            initialdir=self.base_path
        )
        if filepath:
            try:
                with open(filepath, encoding="utf-8") as f:
                    contenido = f.read()
                self.editor.delete(1.0, tk.END)
                self.editor.insert(1.0, contenido)
                self.current_file = Path(filepath)
                self.status_var.set(f"✓ Archivo abierto: {Path(filepath).name}")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")
                self.status_var.set("✗ Error al abrir archivo")
    
    def _guardar_archivo(self):
        """Guardar el código en un archivo"""
        if self.current_file is None:
            filepath = filedialog.asksaveasfilename(
                title="Guardar archivo KALX",
                filetypes=[("Archivos KALX", "*.klx"), ("Todos", "*.*")],
                initialdir=self.base_path,
                defaultextension=".klx"
            )
            if not filepath:
                return
            self.current_file = Path(filepath)
        
        try:
            with open(self.current_file, "w", encoding="utf-8") as f:
                f.write(self.editor.get(1.0, tk.END))
            messagebox.showinfo("Éxito", f"Archivo guardado: {self.current_file.name}")
            self.status_var.set(f"✓ Archivo guardado: {self.current_file.name}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")
            self.status_var.set("✗ Error al guardar archivo")
    
    def _mostrar_ayuda(self):
        """Mostrar ventana de ayuda"""
        ayuda_text = """╔═══════════════════════════════════════════════════════════╗
║          KALX COMPILADOR v1.0 - GUÍA DE AYUDA            ║
╚═══════════════════════════════════════════════════════════╝

📝 EDITOR:
  • Escriba código KALX directamente en el editor
  • Presione Ctrl+Enter para compilar rápidamente
  • Use el botón "COMPILAR" o el menú para compilar

📂 EJEMPLOS:
  • Haga clic en los botones de ejemplos para cargarlos
  • Los ejemplos válidos demuestran la sintaxis correcta
  • Los ejemplos con errores muestran problemas comunes

🔧 FUNCIONES:
  • 📂 Abrir: Abre un archivo .klx existente
  • 💾 Guardar: Guarda el código actual
  • ▶ COMPILAR: Compila el código
  • 🗑 LIMPIAR: Borra el editor y los resultados

📊 RESULTADOS:
  • 📋 Tokens: Lista de tokens identificados
  • 🔤 Símbolos: Variables y funciones declaradas
  • 🌳 Árbol: Árbol de derivación sintáctico
  • ❌ Errores Léxicos: Errores en caracteres/lexemas
  • ❌ Errores Sintácticos: Errores en la gramática
  • 📊 Resumen: Estadísticas de compilación

⌨️ ATAJOS:
  • Ctrl+Enter: Compilar rápidamente

ℹ️ INFORMACIÓN:
  Para más detalles, consulte el MANUAL_USUARIO.md
"""
        info_window = tk.Toplevel(self.root)
        info_window.title("Ayuda - KALX Compilador")
        info_window.geometry("700x500")
        
        text_widget = scrolledtext.ScrolledText(info_window, font=("Courier New", 9), 
                                               bg="white", fg="black")
        text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        text_widget.insert(1.0, ayuda_text)
        text_widget.config(state=tk.DISABLED)
    
    def _compilar(self):
        """Compilar el código en el editor"""
        source = self.editor.get(1.0, tk.END).strip()
        
        if not source:
            messagebox.showwarning("Advertencia", "El editor está vacío")
            return
        
        try:
            self.status_var.set("Compilando...")
            self.root.update()
            
            # ─── ANÁLISIS LÉXICO ───
            lex_mod.reset()
            self.last_tokens = lex_mod.tokenize(source)
            self.last_lex_errors = lex_mod.lex_errors
            
            # ─── ANÁLISIS SINTÁCTICO ───
            lexer = lex_mod.build_lexer()
            parser = par_mod.build_parser()
            self.last_ast = par_mod.parse(source, parser=parser, lexer=lexer)
            self.last_symbols = par_mod.symbol_table
            self.last_syn_errors = par_mod.syntax_errors
            
            # ─── MOSTRAR RESULTADOS ───
            self._mostrar_tokens()
            self._mostrar_simbolos()
            self._mostrar_arbol()
            self._mostrar_errores_lexicos()
            self._mostrar_errores_sintacticos()
            self._mostrar_resumen()
            
            self.status_var.set("✓ Compilación completada")
            
        except Exception as e:
            self.status_var.set("✗ Error durante compilación")
            messagebox.showerror("Error de Compilación", str(e))
    
    def _mostrar_tokens(self):
        """Mostrar tabla de tokens"""
        self.tokens_text.config(state=tk.NORMAL)
        self.tokens_text.delete(1.0, tk.END)
        
        if not self.last_tokens:
            self.tokens_text.insert(tk.END, "(sin tokens)")
            self.tokens_text.config(state=tk.DISABLED)
            return
        
        # Encabezados
        header = f"{'#':<4} {'Lexema':<15} {'Tipo':<15} {'Línea':<6} {'Col':<6}\n"
        header += "─" * 50 + "\n"
        self.tokens_text.insert(tk.END, header)
        
        # Filas
        for i, token in enumerate(self.last_tokens, 1):
            row = f"{i:<4} {token['lexema']:<15} {token['tipo']:<15} {token['linea']:<6} {token['columna']:<6}\n"
            self.tokens_text.insert(tk.END, row)
        
        self.tokens_text.config(state=tk.DISABLED)
    
    def _mostrar_simbolos(self):
        """Mostrar tabla de símbolos"""
        self.symbols_text.config(state=tk.NORMAL)
        self.symbols_text.delete(1.0, tk.END)
        
        if not self.last_symbols:
            self.symbols_text.insert(tk.END, "(sin símbolos)")
            self.symbols_text.config(state=tk.DISABLED)
            return
        
        # Encabezados
        header = f"{'Nombre':<12} {'Tipo':<10} {'Valor':<12} {'Línea':<6} {'Col':<6} {'Clase':<10}\n"
        header += "─" * 60 + "\n"
        self.symbols_text.insert(tk.END, header)
        
        # Filas
        for sym in self.last_symbols:
            row = f"{sym['nombre']:<12} {sym['tipo']:<10} {str(sym['valor']):<12} {sym['linea']:<6} {sym['columna']:<6} {sym['clase']:<10}\n"
            self.symbols_text.insert(tk.END, row)
        
        self.symbols_text.config(state=tk.DISABLED)
    
    def _mostrar_arbol(self):
        """Mostrar árbol de derivación"""
        self.tree_text.config(state=tk.NORMAL)
        self.tree_text.delete(1.0, tk.END)
        
        if self.last_ast is None:
            self.tree_text.insert(tk.END, "(árbol no disponible — existen errores sintácticos)")
            self.tree_text.config(state=tk.DISABLED)
            return
        
        # Mostrar raíz
        self.tree_text.insert(tk.END, repr(self.last_ast) + "\n\n")
        
        # Mostrar árbol
        self._print_tree_recursive(self.last_ast, "", True)
        self.tree_text.config(state=tk.DISABLED)
    
    def _print_tree_recursive(self, node, prefix="", is_last=True):
        """Imprimir árbol recursivamente en el widget"""
        connector = "+-- " if is_last else "+-- "
        label = repr(node) if isinstance(node, Node) else str(node)
        self.tree_text.insert(tk.END, prefix + connector + label + "\n")
        
        child_pref = prefix + ("    " if is_last else "|   ")
        if isinstance(node, Node):
            kids = [c for c in node.children() if c is not None]
            for i, kid in enumerate(kids):
                self._print_tree_recursive(kid, child_pref, i == len(kids) - 1)
    
    def _mostrar_errores_lexicos(self):
        """Mostrar errores léxicos"""
        self.lex_errors_text.config(state=tk.NORMAL)
        self.lex_errors_text.delete(1.0, tk.END)
        
        if not self.last_lex_errors:
            self.lex_errors_text.insert(tk.END, "✓ Sin errores léxicos")
            self.lex_errors_text.config(state=tk.DISABLED)
            return
        
        # Encabezados
        header = f"{'Tipo':<12} {'Línea':<6} {'Col':<6} {'Descripción':<25} {'Causa':<20}\n"
        header += "─" * 75 + "\n"
        self.lex_errors_text.insert(tk.END, header)
        
        # Filas
        for err in self.last_lex_errors:
            row = f"{err['tipo']:<12} {err['linea']:<6} {err['columna']:<6} {err['descripcion']:<25} {err['causa']:<20}\n"
            self.lex_errors_text.insert(tk.END, row)
        
        self.lex_errors_text.config(state=tk.DISABLED)
    
    def _mostrar_errores_sintacticos(self):
        """Mostrar errores sintácticos"""
        self.syn_errors_text.config(state=tk.NORMAL)
        self.syn_errors_text.delete(1.0, tk.END)
        
        if not self.last_syn_errors:
            self.syn_errors_text.insert(tk.END, "✓ Sin errores sintácticos")
            self.syn_errors_text.config(state=tk.DISABLED)
            return
        
        # Encabezados
        header = f"{'Tipo':<12} {'Línea':<6} {'Col':<6} {'Descripción':<25} {'Causa':<20}\n"
        header += "─" * 75 + "\n"
        self.syn_errors_text.insert(tk.END, header)
        
        # Filas
        for err in self.last_syn_errors:
            row = f"{err['tipo']:<12} {err['linea']:<6} {err['columna']:<6} {err['descripcion']:<25} {err['causa']:<20}\n"
            self.syn_errors_text.insert(tk.END, row)
        
        self.syn_errors_text.config(state=tk.DISABLED)
    
    def _mostrar_resumen(self):
        """Mostrar resumen de compilación"""
        self.summary_text.config(state=tk.NORMAL)
        self.summary_text.delete(1.0, tk.END)
        
        total_lex = len(self.last_lex_errors)
        total_syn = len(self.last_syn_errors)
        total = total_lex + total_syn
        
        summary = f"""
╔══════════════════════════════════════╗
║     RESUMEN DE COMPILACIÓN           ║
╚══════════════════════════════════════╝

📊 ESTADÍSTICAS:
  • Tokens encontrados:        {len(self.last_tokens)}
  • Símbolos registrados:      {len(self.last_symbols)}
  
⚠️  ERRORES:
  • Errores léxicos:           {total_lex}
  • Errores sintácticos:       {total_syn}
  • TOTAL:                     {total}

{'✓ VÁLIDO' if total == 0 else '✗ INVÁLIDO'}
"""
        self.summary_text.insert(tk.END, summary)
        self.summary_text.config(state=tk.DISABLED)
    
    def _limpiar(self):
        """Limpiar editor y resultados"""
        self.editor.delete(1.0, tk.END)
        self.tokens_text.config(state=tk.NORMAL)
        self.tokens_text.delete(1.0, tk.END)
        self.symbols_text.config(state=tk.NORMAL)
        self.symbols_text.delete(1.0, tk.END)
        self.tree_text.config(state=tk.NORMAL)
        self.tree_text.delete(1.0, tk.END)
        self.lex_errors_text.config(state=tk.NORMAL)
        self.lex_errors_text.delete(1.0, tk.END)
        self.syn_errors_text.config(state=tk.NORMAL)
        self.syn_errors_text.delete(1.0, tk.END)
        self.summary_text.config(state=tk.NORMAL)
        self.summary_text.delete(1.0, tk.END)
        self.status_var.set("Limpio")


if __name__ == "__main__":
    root = tk.Tk()
    app = KALXCompiladoGUI(root)
    root.mainloop()
