# Seven-vertex verification (Theorem 11.5)

The inputs are JSON, except for one gzip-compressed JSON Lines atlas. No optimizer or Python packages are needed. Use Python 3.12, a C11 compiler, a C++17 compiler and a little-endian system with 32-bit C `int` and the usual 80-byte flag struct. Allow several GB of RAM and 2 GB of temporary disk space. Run with assertions enabled. From the repository root, use an empty working directory for all generated tables and executables:

```sh
set -eu
release="$PWD/programs/flags7"
(cd "$release" && shasum -a 256 -c SHA256SUMS)
cd "$(mktemp -d)"
run() { nice -n 15 timeout 20m "$@"; }
run python3 -I -B "$release/../flags/enumerate_flags.py"
run python3 -I -B "$release/verify_planarizations.py"
run python3 -I -B "$release/enumerate7.py"
run c++ -std=c++17 -O3 "$release/join.cpp" -o join
run ./join
run python3 -I -B "$release/prepare_rows.py"
for tier in 2 3; do
    run cc -std=c11 -O3 "$release/products$tier.c" -o "products$tier"
    run "./products$tier"
done
run python3 -I -B "$release/verify7.py"
```

`timeout` is the GNU coreutils command. The recorded runs used one core per process. The [recorded outputs](../outputs/flags7/) include the two partition minima lists and the certified fractions. The [six-vertex replay](../flags/) supplies the base atlas, its exhaustive enumerator, the six-vertex product routine and their ordering. The checksum list covers these dependencies.

- **Atlas and exclusions.** Flatten the partition groups of the six-vertex atlas in file order and index from zero. The 41 entries of `excluded6.json` are indices in this order. The planarization checker tests all 41 and two positive controls. Each seven-vertex record is a triple of vertex colours, cyclic neighbour lists and the list of marked two-colour four-sets. Each list uses zero-based labels. The order of records fixes the row indices for the products.
- **Coverage.** The independent join enumerator generates all seven deletion relations from the six-vertex atlas. The C++ step joins them on their shared bits, solves the global binary cycle equations, and canonicalizes every survivor. It consumes each supplied atlas row exactly once by canonical identity. Each of the eight remainders must be empty.
- **Products.** Row preparation derives all deletion indices, objectives and global cut entries from the text geometry. It also packs the same geometry into a temporary input for the two audited C builders. Each builder stores one integer multiplicity per unordered pair of extension coordinates. The six lifted blocks use the ordered counts from the six-vertex routine. In `rooted_keys.json`, each lifted record stores the denominator, root and ordered list of extension keys. Each seven-vertex record stores the tier, type index, denominator, root and ordered extension keys. Hex strings encode the builders’ fixed-length byte keys, which contain colours, cyclic neighbour lists and marks. The verifier compares every key before contraction.
- **Certificate arithmetic.** The two certificate files give the integer scale factors, partition coefficients, cut multipliers, rectangular factors and weighted five-root vectors. Matrix dimensions are the array lengths. The checker computes the Grams, contractions and minima with Python integers, compares both full product streams with the referee’s SHA-256 digests, and uses fractions for the final shape average. The expected counts, digests, minima and bounds are in `expected.json`. The mathematical proof and normalization are in Section 11.4 of the paper.
