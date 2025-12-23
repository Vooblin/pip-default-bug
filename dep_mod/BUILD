load("@bazel_skylib//rules:common_settings.bzl", "string_flag")
load("@python_deps//:requirements.bzl", "requirement")
load("@rules_python//python:pip.bzl", "compile_pip_requirements")
load("@rules_python//python:py_binary.bzl", "py_binary")

compile_pip_requirements(
    name = "requirements_a",
    src = "requirements.in",
    requirements_txt = "requirements_lock_a.txt",
)

compile_pip_requirements(
    name = "requirements_b",
    src = "requirements.in",
    requirements_txt = "requirements_lock_b.txt",
)

string_flag(
    name = "plat_flag",
    build_setting_default = "a",
    values = [
        "a",
        "b",
    ],
)

config_setting(
    name = "a",
    flag_values = {":plat_flag": "a"},
)

config_setting(
    name = "b",
    flag_values = {":plat_flag": "b"},
)

py_binary(
    name = "dep",
    srcs = ["dep.py"],
    deps = [requirement("requests")],
    visibility = ["//visibility:public"],
)
