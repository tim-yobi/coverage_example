package another_dir

import org.scalatest.funsuite.AnyFunSuite
import org.scalatest.matchers.should.Matchers

class StringUtilsTest extends AnyFunSuite with Matchers {

  test("reverse should reverse strings correctly") {
    StringUtils.reverse("hello") should be("olleh")
    StringUtils.reverse("world") should be("dlrow")
    StringUtils.reverse("") should be("")
    StringUtils.reverse("a") should be("a")
  }

}
