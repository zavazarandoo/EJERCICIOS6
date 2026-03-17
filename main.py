from clases.cliente import Cliente
from clases.empleadoo import Empleado
from clases.persona import Persona
def main():
    c = Cliente("Iñaki", "Zarandona", "4123", "Cliente", "ROJO", 1000)
    print(c)
    c.generarCodigo()

    print("**********")

    e = Empleado("Lucas", "Sanchez", "339", "Empleado", "Tiempo completo", 15000)
    print(e)
    e.calcularSueldo()

if __name__ == "__main__":
    main()