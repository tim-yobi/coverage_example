load("@rules_scala//scala:scala.bzl", "scala_repl", "setup_scala_toolchain")
load("@rules_scala//testing:testing.bzl", "setup_scala_testing_toolchain")
load("@rules_scala//twitter_scrooge/toolchain:toolchain.bzl", "setup_scrooge_toolchain")

config_setting(
    name = "is_linux",
    constraint_values = ["@platforms//os:linux"],
)

config_setting(
    name = "is_mac",
    constraint_values = ["@platforms//os:macos"],
)

genrule(
    name = "_generate_jvm_deps",
    outs = ["generate_jvm_deps.sh"],
    cmd = """
        echo -e '#!/bin/bash' > $@
        echo -e 'cd $$BUILD_WORKSPACE_DIRECTORY' >> $@
        echo -e 'REPIN=1 bazel run @maven//:pin' >> $@
        chmod +x $@
    """,
)

sh_binary(
    name = "generate_jvm_deps",
    srcs = [":generate_jvm_deps.sh"],
    visibility = ["//visibility:public"],
)

scala_repl(
    name = "repl",
    visibility = ["//visibility:public"],
    deps = [
        # List your Scala dependencies here
    ],
)

setup_scala_toolchain(
    name = "prod_toolchain",
    dependency_mode = "plus-one",
    dependency_tracking_method = "ast-plus",
    enable_semanticdb = False,
    parser_combinators_deps = [
        "@maven//:org_scala_lang_modules_scala_parser_combinators_2_13",
    ],
    scala_compile_classpath = [
        "@maven//:org_scala_lang_scala_compiler",
        "@maven//:org_scala_lang_scala_library",
        "@maven//:org_scala_lang_scala_reflect",
    ],
    scala_library_classpath = [
        "@maven//:org_scala_lang_scala_library",
        "@maven//:org_scala_lang_scala_reflect",
    ],
    scala_macro_classpath = [
        "@maven//:org_scala_lang_scala_library",
        "@maven//:org_scala_lang_scala_reflect",
    ],
    scala_xml_deps = [
        "@maven//:org_scala_lang_modules_scala_xml_2_13",
    ],
    # Can set other compiler flags here
    # Warn on unused, etc.
    #    scalacopts = [
    #        "-deprecation",
    #        "-quickfix:any",
    #        "-Xlint",
    #    ],
    strict_deps_mode = "off",
    unused_dependency_checker_mode = "off",
    visibility = ["//visibility:public"],
)

setup_scala_testing_toolchain(
    name = "prod_testing_toolchain",
    junit_classpath = [
        "@maven//:junit_junit",
        "@maven//:org_hamcrest_hamcrest_core",
    ],
    scalatest_classpath = [
        "@maven//:org_scalactic_scalactic_2_13",
        "@maven//:org_scalatest_scalatest_2_13",
        "@maven//:org_scalatest_scalatest_compatible",
        "@maven//:org_scalatest_scalatest_core_2_13",
        "@maven//:org_scalatest_scalatest_featurespec_2_13",
        "@maven//:org_scalatest_scalatest_flatspec_2_13",
        "@maven//:org_scalatest_scalatest_freespec_2_13",
        "@maven//:org_scalatest_scalatest_funspec_2_13",
        "@maven//:org_scalatest_scalatest_funsuite_2_13",
        "@maven//:org_scalatest_scalatest_matchers_core_2_13",
        "@maven//:org_scalatest_scalatest_mustmatchers_2_13",
        "@maven//:org_scalatest_scalatest_shouldmatchers_2_13",
        "@maven//:org_scalatest_scalatest_wordspec_2_13",
    ],
    specs2_classpath = [
        "@maven//:org_specs2_specs2_core_2_13",
        "@maven//:org_specs2_specs2_common_2_13",
        "@maven//:org_specs2_specs2_matcher_2_13",
        "@maven//:org_specs2_specs2_fp_2_13",
    ],
    specs2_junit_classpath = [
        "@maven//:org_specs2_specs2_junit_2_13",
    ],
)
