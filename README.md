# Ariadne Interval

[![Format](https://github.com/ariadne-cps/interval/actions/workflows/format.yml/badge.svg)](https://github.com/ariadne-cps/interval/actions/workflows/format.yml)
[![macOS Status](https://github.com/ariadne-cps/interval/actions/workflows/macos.yml/badge.svg)](https://github.com/ariadne-cps/interval/actions/workflows/macos.yml)
[![Ubuntu Status](https://github.com/ariadne-cps/interval/actions/workflows/ubuntu.yml/badge.svg)](https://github.com/ariadne-cps/interval/actions/workflows/ubuntu.yml)
[![Windows Status](https://github.com/ariadne-cps/interval/actions/workflows/win.yml/badge.svg)](https://github.com/ariadne-cps/interval/actions/workflows/win.yml)
[![Sanitizers Status](https://github.com/ariadne-cps/interval/actions/workflows/sanitizers.yml/badge.svg)](https://github.com/ariadne-cps/interval/actions/workflows/sanitizers.yml)
[![Coverage Status](https://github.com/ariadne-cps/interval/actions/workflows/coverage.yml/badge.svg)](https://github.com/ariadne-cps/interval/actions/workflows/coverage.yml)
[![codecov](https://codecov.io/gh/ariadne-cps/interval/branch/main/graph/badge.svg)](https://codecov.io/gh/ariadne-cps/interval)

Ariadne Interval is the standalone C++20 interval layer used by Ariadne. It provides generic interval types over the numeric abstractions supplied by Ariadne Numeric, together with interval predicates, arithmetic, elementary functions and conversions used by the higher-level Ariadne libraries.
Although independently maintained and usable, this repository is also part of the [Ariadne repository structure](https://github.com/ariadne-cps/ariadne/blob/main/doc/structure.md).

## Features

- Generic geometric intervals over exact, approximate and validated endpoint types.
- Dyadic, decimal, rational and real interval types.
- Exact, lower, upper and approximate floating-point interval types in both double and multiple precision.
- Containment, disjointness, refinement, hull, intersection and splitting operations.
- Validated elementary arithmetic and functions for DP and MP upper intervals.
- Optional standalone Python bindings (`pyariadne_interval`) for the registered interval types and operations.

## Dependencies

- A C++20 compiler, CMake and Git are required.
- [Ariadne Numeric](https://github.com/ariadne-cps/numeric) supplies the production numeric types and arithmetic.
- [Ariadne Build](https://github.com/ariadne-cps/build) supplies shared CMake infrastructure; [Ariadne Testing](https://github.com/ariadne-cps/testing) is a test-only dependency.
- Python 3.11 or later with development headers is required for optional Python bindings.
- Doxygen, Python 3, BibTeX and Perl are required for generating the API documentation with citations.

## Build

```bash
git clone https://github.com/ariadne-cps/interval.git
cd interval
cmake -S . -B build-release -DCMAKE_BUILD_TYPE=Release
cmake --build build-release --parallel --target ariadne-interval bindings
cmake --install build-release --prefix install
```

For a C++-only build, configure with `-DBUILD_PYTHON_BINDINGS=OFF` and omit the `bindings` target. CMake initializes the pinned dependencies needed by the selected targets; recursive submodule cloning is unnecessary.

To build and run the standalone C++ tutorial against the installation:

```bash
cmake -S tutorial -B build-tutorial -DCMAKE_PREFIX_PATH="$PWD/install"
cmake --build build-tutorial --parallel
./build-tutorial/tutorial_interval
```

See the [tutorial guide](tutorial/README) and the [development guide](doc/development.md) for tests, sanitizers, coverage and Doxygen generation.

Generate the hierarchical documentation with:

```bash
cmake -S . -B build-docs -DBUILD_PYTHON_BINDINGS=OFF -DDOXYFILE_LATEX=OFF
cmake --build build-docs --target doc-html
```

Open `build-docs/docs/html/index.html` and select **Manuals** to access
background chapters from Numeric and Foundation in the same documentation
as the Interval API reference. The recovered historical chapters are not
current API specifications.

## Scientific methods and attribution

The classical endpoint representation, set operations and interval extensions follow standard interval analysis (Moore, Kearfott and Cloud, 2009). Validated arithmetic and directed rounding are implemented in Numeric and delegated to it here. Ariadne's geometric interval square root encloses both inverse branches of squaring; it is not the principal-root interval extension. See the [elementary operator design](doc/elementary_operator_design.md), the Doxygen comments and [module bibliography](doc/references.bib).

## Contribution guidelines

If you would like to contribute to Interval, please contact the developer:

- Luca Geretti <luca.geretti@univr.it>


Interval is released under the GNU General Public License v3.0.
