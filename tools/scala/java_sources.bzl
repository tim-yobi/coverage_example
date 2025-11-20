load("@@rules_java+//java/private:java_info.bzl", "JavaInfo")

def _srcjar_aspect_impl(target, ctx):
    """
    Usage Example:

    # Build srcjars for everything in this target's path
    bazel build yobi_access_layer/src/main/thrift/yobi/yobi_access_layer:thrift \
        --aspects tools/scala/java_sources.bzl%srcjar_aspect \
        --output_groups=srcjars

    # Nuclear option
    bazel build //... \
        --aspects tools/scala/java_sources.bzl%srcjar_aspect \
        --output_groups=srcjars

    TODO: Consider not crawling deps and only creating source jars for the requested direct target(s)?
    """

    # Initialize an empty list to hold source jar files.
    srcjars = depset()

    for dep in ctx.rule.attr.deps:
        if hasattr(dep, "output_groups") and "srcjars" in dep.output_groups:
            srcjars = depset(transitive = [srcjars, dep.output_groups["srcjars"]])

    # Check if the target provides JavaInfo.
    if JavaInfo in target:
        java_info = target[JavaInfo]
        srcjars = depset(transitive = [srcjars, depset(java_info.source_jars)])

    # Return a structure with an output group called "srcjars".
    return struct(
        output_groups = {"srcjars": srcjars},
    )

srcjar_aspect = aspect(
    implementation = _srcjar_aspect_impl,
    required_providers = [JavaInfo],
    # Propagate along everything to build all srcjars along the way
    attr_aspects = ["*"],
)
