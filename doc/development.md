# Ariadne Interval development guide

Configure from the repository root. CMake initializes the pinned dependencies required by the selected targets.

## Tests

Build and run C++ and Python tests in a separate Debug build:

```bash
python -m pip install pytest
cmake -S . -B build-debug -DCMAKE_BUILD_TYPE=Debug -DPYTHON_ENFORCE_TESTS=ON
cmake --build build-debug --parallel --target tests
ctest --test-dir build-debug -LE python --output-on-failure
ctest --test-dir build-debug -L python --output-on-failure
```

## Sanitizers

The Sanitizers workflow runs separate Debug jobs with ThreadSanitizer
(TSan) and AddressSanitizer + UndefinedBehaviorSanitizer (ASan + UBSan)
on Ubuntu/Clang. Python bindings are disabled in these jobs.

## Coverage

Configure a separate Debug build with coverage enabled:

```bash
mkdir build-coverage
cd build-coverage
cmake .. -DCMAKE_BUILD_TYPE=Debug -DCOVERAGE=ON
cmake --build . --parallel --target coverage
```

On Ubuntu coverage is generated with GCC/lcov. On macOS it is generated with AppleClang/LLVM coverage tools. CI uploads the macOS coverage report to Codecov.

## API documentation

Generate hierarchical HTML and XML documentation with the shared Build infrastructure:

```bash
cmake -S . -B build-docs -DBUILD_PYTHON_BINDINGS=OFF -DDOXYFILE_LATEX=OFF
cmake --build build-docs --target doc-html
```

Doxygen, Python 3, BibTeX and Perl are required for documentation with citations. The generated HTML and XML are under `build-docs/docs/`. The selected functional module closure supplies the inputs and bibliographies; test-only dependencies are excluded.
