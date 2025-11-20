load("@rules_scala//scala:scala.bzl", "scala_test")

scala_test(
    name = "hello_world_test",
    srcs = ["HelloWorldTest.scala"],
    deps = [
        "//another_dir:hello_world",
        "//another_dir:some_utils",
        "@maven//:org_scalatest_scalatest_funsuite_2_13",
        "@maven//:org_scalatest_scalatest_matchers_core_2_13",
        "@maven//:org_scalatest_scalatest_shouldmatchers_2_13",
    ],
)

scala_test(
    name = "string_utils_test",
    srcs = ["StringUtilsTest.scala"],
    deps = [
        "//another_dir:string_utils",
        "@maven//:org_scalatest_scalatest_funsuite_2_13",
        "@maven//:org_scalatest_scalatest_matchers_core_2_13",
        "@maven//:org_scalatest_scalatest_shouldmatchers_2_13",
    ],
)
