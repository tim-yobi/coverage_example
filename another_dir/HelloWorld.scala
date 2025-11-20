package another_dir

object HelloWorld {
  def greet(name: String): String = {
    s"Hello, $name!"
  }

  def greetMultiple(names: List[String]): List[String] = {
    names.map(greet)
  }

  def calculateSum(numbers: List[Int]): Int = {
    numbers.sum
  }

  def isEven(number: Int): Boolean = {
    number % 2 == 0
  }

  def factorial(n: Int): Long = {
    if (n <= 1) 1L
    else n * factorial(n - 1)
  }

  def main(args: Array[String]): Unit = {
    println(greet("World"))
    println(greetMultiple(List("Alice", "Bob", "Charlie")))
    println(s"Sum of 1,2,3,4,5: ${calculateSum(List(1, 2, 3, 4, 5))}")
    println(s"Is 4 even? ${isEven(4)}")
    println(s"Is 5 even? ${isEven(5)}")
    println(s"5! = ${factorial(5)}")
  }
}
