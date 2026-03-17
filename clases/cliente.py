from clases.persona import Persona

class Cliente(Persona):
    def __init__(self, nombres, apellidos, documento, tipo, categoria, codigo):
        super().__init__(nombres, apellidos, documento, tipo)
        self.categoria = categoria
        self.codigo = codigo

    def __str__(self):
        return super().__str__() + " " + self.categoria + " " + str(self.codigo)

    def generarCodigo(self):
        print("Generando código del cliente")