package hello.utils

import org.scalatest.funsuite.AnyFunSuite
import org.scalatest.matchers.should.Matchers

class HelloWorldTest extends AnyFunSuite with Matchers {

  test("greet should return greeting message") {
    HelloWorld.greet("Alice") should be("Hello, Alice!")
    HelloWorld.greet("Bob") should be("Hello, Bob!")
  }

  test("greetMultiple should greet multiple people") {
    val names = List("Alice", "Bob", "Charlie")
    val expected = List("Hello, Alice!", "Hello, Bob!", "Hello, Charlie!")
    HelloWorld.greetMultiple(names) should be(expected)
  }

  test("calculateSum should sum numbers correctly") {
    HelloWorld.calculateSum(List(1, 2, 3, 4, 5)) should be(15)
    HelloWorld.calculateSum(List()) should be(0)
    HelloWorld.calculateSum(List(10)) should be(10)
  }

  test("isEven should detect even numbers") {
    HelloWorld.isEven(2) should be(true)
    HelloWorld.isEven(4) should be(true)
    HelloWorld.isEven(1) should be(false)
    HelloWorld.isEven(3) should be(false)
    HelloWorld.isEven(0) should be(true)
  }

  test("factorial should calculate correctly") {
    HelloWorld.factorial(0) should be(1)
    HelloWorld.factorial(1) should be(1)
    HelloWorld.factorial(5) should be(120)
    HelloWorld.factorial(3) should be(6)
  }
}
