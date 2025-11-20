1. generate coverage
```shell
bazel coverage --cache_test_results=no --combined_report=lcov --instrumentation_filter="//" //...
```
2. generate report.
```shell
genhtml --branch-coverage --ignore-errors format,empty,corrupt,mismatch,inconsistent --output genhtml "$(bazel info output_path)/_coverage/_coverage_report.dat"
```


When you run `bazel test //...`:
```
$ bazel test //...
WARNING: Build options --collect_code_coverage and --instrumentation_filter have changed, discarding analysis cache (this can be expensive, see https://bazel.build/advanced/performance/iteration-speed).
INFO: Analyzed 44 targets (1 packages loaded, 6581 targets configured).
INFO: Found 34 targets and 10 test targets...
INFO: Elapsed time: 1.492s, Critical Path: 1.28s
INFO: 55 processes: 1180 action cache hit, 43 internal, 12 darwin-sandbox.
INFO: Build completed successfully, 55 total actions
//another/utils/tests:hello_world_test                                   PASSED in 0.8s
//another/utils/tests:string_utils_test                                  PASSED in 0.7s
//another_dir/tests:hello_world_test                                     PASSED in 1.0s
//another_dir/tests:string_utils_test                                    PASSED in 0.7s
//example/test/python/hello/world:test_hello_world                       PASSED in 0.8s
//example/test/python/hello/world:test_string_utils                      PASSED in 0.8s
//example/test/scala/hello/world:hello_world_test                        PASSED in 0.9s
//example/test/scala/hello/world:string_utils_test                       PASSED in 1.1s
//example/test/scala/utils:hello_world_test                              PASSED in 1.0s
//example/test/scala/utils:string_utils_test                             PASSED in 0.8s
```

Yet coverage report is only generated for
```
another_dir/	
example/python/hello/world/			
example/scala/hello/world/
```
but not for `another/`

Note the pacakge and path misalignment in the ones without coverage report generated.