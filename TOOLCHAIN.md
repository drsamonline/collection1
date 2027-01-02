# The Rust and C toolchains, installed 2027-01-02

`static.rust-lang.org` is not on the sandbox's egress allowlist, so `rustup` cannot run. Two hosts that
are allowed carry the same tools: `conda.anaconda.org` (conda-forge) and `pypi.org` (ziglang).

| Tool | Where it came from | Version | Path |
|---|---|---|---|
| rustc | conda-forge `rust-1.99.1-h6344a40_1.conda` (linux-64, 203 MB) | 1.99.1 | `/scratch/work/toolchain/rx/bin/rustc` |
| cargo | the same package | 1.99.1 | `/scratch/work/toolchain/rx/bin/cargo` |
| the std library | conda-forge `rust-std-x86_64-unknown-linux-gnu-1.99.1-h480d76f_1.conda` (noarch, 41 MB) — a separate package | 1.99.1 | `rx/lib/rustlib/x86_64-unknown-linux-gnu/` |
| the C compiler and linker | `pip install ziglang` — Zig 0.17.1, used as `zig cc` | 0.17.1 | `/scratch/work/toolchain/bin/{cc,gcc,clang,c++,g++,clang++,ar}` |

## The commands

```sh
cd /scratch/work/toolchain
curl -sL -o rust.conda https://conda.anaconda.org/conda-forge/linux-64/rust-1.99.1-h6344a40_1.conda
mkdir rx && cd rx && unzip -q ../rust.conda && for f in *.tar.zst; do tar --zstd -xf "$f"; done
cd .. && curl -sL -o rust-std.conda \
  https://conda.anaconda.org/conda-forge/noarch/rust-std-x86_64-unknown-linux-gnu-1.99.1-h480d76f_1.conda
mkdir stdx && cd stdx && unzip -q ../rust-std.conda && for f in *.tar.zst; do tar --zstd -xf "$f"; done
cp -r lib/rustlib/x86_64-unknown-linux-gnu ../rx/lib/rustlib/
pip install ziglang
```

Then each wrapper in `/scratch/work/toolchain/bin` is `#!/bin/sh` + `exec <zig> cc "$@"` (and `c++`, `ar`).

```sh
export PATH=/scratch/work/toolchain/rx/bin:/scratch/work/toolchain/bin:$PATH
cargo test --manifest-path cli/Cargo.toml
```

## What it proved

`cargo test --manifest-path cli/Cargo.toml` in `ClinicDesk` built and passed with the Zig linker:
`test result: ok. 3 passed; 0 failed`. A one-line C program compiled with the `cc` wrapper and ran.

## What is still true

- The toolchain lives in `/scratch/work`, which does not carry between turns. The recipe above rebuilds
  it in about three minutes.
- The six Rust tasks and the two C tasks are no longer blocked by the machine. `claims` in the Rust
  repositories now fails for a different reason: their READMEs state no "N passed" count, so there is
  nothing for the gate to compare.

## cmake and ninja, 2027-01-02

`pip install cmake ninja` — cmake 4.5.2 and ninja come from PyPI, which is on the allowlist. With the
Zig `cc` wrapper as the C and C++ compiler:

```sh
export PATH=/scratch/work/toolchain/rx/bin:/scratch/work/toolchain/bin:/scratch/.local/bin:$PATH
cmake -S . -B build -G Ninja -DCMAKE_C_COMPILER=$(which cc)
cmake --build build
ctest --test-dir build --output-on-failure
```

`ziptastic` (C/C++) configured, built (331 targets) and **38 of 38 tests passed** that way.
