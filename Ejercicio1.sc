val lista1: List[Int] = List(1, 2, 3, 4, 5 ,6 ,7, 28, 496)

lista1.map(e => e % 2 == 0)
lista1.filter(e => e % 2 == 0)

def primo(n: Int): Boolean = {
  if (n < 2) false
  else if (n == 2) true
  else {
    val divisores: List[Int] = (2 to n -1).filter(e => n % e == 0).toList
    divisores.isEmpty
  }
}
primo(11)

lista1.map(e => primo(e))

def esPefecto(x: Int): Int = {
  val divisores: List[Int] = (1 until x).filter(e => x % e == 0).toList
  divisores.sum
}

val perfectos: List[Int] = lista1.filter(e => esPefecto(e) == e)

// Funciones de Orden superior
val multiplicar: Int => Int = (n: Int) => n * n
def area(a: Int => Int, x: Int): Int = a(x)

area(multiplicar, 5)

def poneralias(edad: Int, sexo: String): String = {
  if (edad > 18 && sexo == "F") "Sra."
  else if (edad > 18 && sexo == "M") "Sr."
  else "Joven"
}

def nombrar( nombre: String, edad: Int, sexo: String, enca: (Int, String) => String): String = {
val encabezado: String = enca(edad, sexo)
  "Hola, " + encabezado + nombre
}
nombrar("Luis", 19, "M", poneralias)

def sumador(x: Int): Int => Int = {
  (y: Int) => x + y
}

def multiplicador(x: Int): Int => Int = {
  (y: Int) => x * y
}

sumador(3)(5)
multiplicador(3)(5)

def operar(f: Int => (Int => Int), a: Int , b: Int): Int = {
  val operando1: Int => Int = f(a)
  operando1(b)
}

operar(sumador, 5, 2)
operar(multiplicador, 5, 2)