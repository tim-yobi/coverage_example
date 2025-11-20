package hello.utils

object SomeUtils {

  def anotherFunc(str: String): Boolean = {
    val cleaned = str.toLowerCase.replaceAll("[^a-z]", "")
    cleaned == cleaned.reverse
  }
}
