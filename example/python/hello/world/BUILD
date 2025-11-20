py_library(
    name = "hello_world",
    srcs = ["hello_world.py"],
    visibility = ["//visibility:public"],
)

py_library(
    name = "string_utils",
    srcs = ["string_utils.py"],
    visibility = ["//visibility:public"],
)

py_binary(
    name = "hello_world_app",
    srcs = ["hello_world.py"],
    main = "hello_world.py",
    deps = [
        ":hello_world",
        ":string_utils",
    ],
)
