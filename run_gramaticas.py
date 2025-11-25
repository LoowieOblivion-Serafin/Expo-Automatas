from gramaticas import Gramatica

def main():
    g = Gramatica(101)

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

    for i in range(20):
        print(g.generar())

if __name__ == "__main__":
    main()

