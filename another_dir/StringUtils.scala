package another_dir

object StringUtils {
  def reverse(str: String): String = {
    str.reverse
  }

  def isPalindrome(str: String): Boolean = {
    val cleaned = str.toLowerCase.replaceAll("[^a-z]", "")
    cleaned == cleaned.reverse
  }

  def countWords(str: String): Int = {
    if (str.trim.isEmpty) 0
    else str.trim.split("\\s+").length
  }

  def capitalize(str: String): String = {
    if (str.isEmpty) str
    else str.head.toUpper + str.tail.toLowerCase
  }
}
