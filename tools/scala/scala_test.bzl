load("@rules_scala//scala:scala.bzl", original_scala_test = "scala_test")
load(":jvm_flags.bzl", fixed_jvm_flags = "jvm_flags")

def scala_test(name, jvm_flags = None, **kwargs):
    """
    Set to accomodate JDK17 at runtime.
    These are apparently cargo-culted far and wide,
    from Databricks cluster configs to random StackOverflow posts.
    """
    original_scala_test(
        name = name,
        jvm_flags = (jvm_flags or []) + fixed_jvm_flags,
        **kwargs
    )
