load("@rules_scala//scala:scala.bzl", "scala_binary", "scala_library")

package(default_visibility = ["//visibility:public"])

scala_library(
    name = "hello_world",
    srcs = ["HelloWorld.scala"],
)

scala_library(
    name = "string_utils",
    srcs = ["StringUtils.scala"],
)

scala_library(
    name = "some_utils",
    srcs = ["SomeUtils.scala"],
)

scala_binary(
    name = "hello_world_app",
    main_class = "hello.world.HelloWorld",
    deps = [
        ":hello_world",
        ":some_utils",
    ],
)
