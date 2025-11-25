class Aleatorio:
    def __init__(self, semilla):
        self.semilla = semilla
        self.a = 16807
        self.b = 2147483647

    def siguiente(self):
        self.semilla = (self.a * self.semilla) % self.b
        return self.semilla

    def elegir(self, limite):
        return self.siguiente() % limite

class Regla:
    def __init__(self, izquierda, derecha):
        self.left = izquierda
        self.right = derecha
        self.cont = 1

    def __repr__(self):
        return f"{self.cont} {self.left} -> " + " ".join(self.right)

class Gramatica:
    def __init__(self, semilla):
        self.aleatorio = Aleatorio(semilla)
        self.reglas = {}

    def regla(self, izquierda, derecha):
        nueva = Regla(izquierda, derecha)
        if izquierda not in self.reglas:
            self.reglas[izquierda] = (nueva,)
        else:
            self.reglas[izquierda] += (nueva,)

    def generar(self):
        if "Inicio" not in self.reglas:
            raise Exception("No hay regla para 'Inicio'")
        else:
            return self.generando(("Inicio",))

    def generando(self, strings):
        resultado = ""
        for s in strings:
            if s not in self.reglas:
                resultado += s + " "
            else:
                expansion = self.seleccionar(s)
                nueva = self.generando(expansion)
                resultado += nueva

        return resultado

    def seleccionar(self, left):
        reglas = self.reglas[left]
        total = sum(r.cont for r in reglas)

        indice = self.aleatorio.elegir(total)
        elegido = None
        for r in reglas:
            indice -= r.cont
            if indice <= 0:
                elegido = r
                break

        for r in reglas:
            if r is not elegido:
                r.cont += 1

        return elegido.right
