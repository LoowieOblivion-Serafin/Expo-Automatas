from gramaticas import Gramatica

def configurar_historia(g):
    """Configuración original de la gramática de historias."""
    g.regla("Inicio", ("Historia",))

    g.regla("Historia", ("Frase",))
    g.regla("Historia", ("Frase", "y", "Historia"))
    g.regla("Historia", ("Frase", "sino", "Historia"))

    g.regla("Frase", ("Articulo", "Sustantivo", "Verbo", "Articulo", "Sustantivo"))

    g.regla("Articulo", ("el",))
    g.regla("Articulo", ("la",))
    g.regla("Articulo", ("al",))

    g.regla("Sustantivo", ("gato",))
    g.regla("Sustantivo", ("niño",))
    g.regla("Sustantivo", ("perro",))
    g.regla("Sustantivo", ("niña",))

    g.regla("Verbo", ("perseguía",))
    g.regla("Verbo", ("besaba",))

def configurar_aritmetica(g):
    """Gramática para expresiones matemáticas (Recursiva)."""
    g.regla("Inicio", ("E",))

    g.regla("E", ("T",))
    g.regla("E", ("T", "+", "E")) 
    g.regla("E", ("T", "-", "E"))

    g.regla("T", ("(", "E", ")"))
    g.regla("T", ("N",))

    g.regla("N", ("D",))
    g.regla("N", ("D", "N"))

    for i in range(10):
        g.regla("D", (str(i),))

def configurar_automata_bb(g):
    """Gramática que simula un autómata que acepta cadenas con 'bb'."""
    g.regla("Inicio", ("A",))

    # Estado A: buscando la primera 'b'
    g.regla("A", ("a", "A"))
    g.regla("A", ("b", "B"))

    # Estado B: ya tenemos una 'b', buscamos la segunda
    g.regla("B", ("a", "A")) # Se rompe la racha
    g.regla("B", ("b", "C")) # Éxito: bb
    g.regla("B", ("b",))     # Éxito y fin de cadena

    # Estado C: Estado de aceptación (ya tenemos 'bb')
    g.regla("C", ("a", "C"))
    g.regla("C", ("b", "C"))
    g.regla("C", ("a",))
    g.regla("C", ("b",))

def main():
    print("\n #-#-# Historias: #-#-#")
    g_hist = Gramatica(semilla=101)
    configurar_historia(g_hist)
    for _ in range(5):
        print(g_hist.generar())

    print("\n #-#-# Expresiones Aritméticas: #-#-#")
    g_arit = Gramatica(semilla=500)
    configurar_aritmetica(g_arit)
    for _ in range(5):
        try:
            print(f"Expr: {g_arit.generar().replace(' ', '')}")
        except RecursionError:
            print("Expr: (Límite de recursión alcanzado, reintentando...)")

    print("\n #-#-# Cadenas con 'bb': #-#-#")
    g_bb = Gramatica(semilla=123)
    configurar_automata_bb(g_bb)

    for _ in range(5):
        try:
            print(f"Cadena: {g_bb.generar().replace(' ', '')}")
        except RecursionError:
            print("Cadena: (Límite de recursión alcanzado)")

if __name__ == "__main__":
    main()
