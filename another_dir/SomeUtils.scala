package another_dir

object SomeUtils {

  def anotherFunc(str: String): Boolean = {
    val cleaned = str.toLowerCase.replaceAll("[^a-z]", "")
    cleaned == cleaned.reverse
  }
}
