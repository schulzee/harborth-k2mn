// Join the seven deletion relations and check each certificate representative.
// enumerate7.py supplies the binary cycle equations and orbit transformations.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>

using Word = std::uint64_t;
using Lookup = std::array<std::array<Word, 256>, 8>;

struct Transform {
    Word offset;
    Lookup table{};
};

struct MatchingChoice {
    Word mask, bias, first, difference;
};

// Extend a binary linear map from single-bit images to a lookup per byte.
void complete(Lookup& table) {
    for (auto& byte : table) {
        for (int i = 1; i < 256; ++i) {
            if (i & (i - 1)) byte[i] = byte[i & (i - 1)] ^ byte[i & -i];
        }
    }
}

Word apply_map(const Lookup& table, Word x) {
    Word y = 0;
    for (int i = 0; x; ++i, x >>= 8) y ^= table[i][x & 255];
    return y;
}

bool cycle_equations(Word row, Word syndrome, const std::vector<MatchingChoice>& choices) {
    std::array<Word, 64> pivot{};
    for (const auto& choice : choices) {
        if (!(__builtin_parityll(row & choice.mask) ^ choice.bias)) continue;
        syndrome ^= choice.first;
        Word change = choice.difference;
        while (change) {
            int i = 63 - __builtin_clzll(change);
            if (!pivot[i]) {
                pivot[i] = change;
                break;
            }
            change ^= pivot[i];
        }
    }
    while (syndrome) {
        int i = 63 - __builtin_clzll(syndrome);
        if (!pivot[i]) return false;
        syndrome ^= pivot[i];
    }
    return true;
}

Word canonical(Word x, const std::vector<Transform>& group) {
    Word best = x;
    for (const auto& g : group) best = std::min(best, g.offset ^ apply_map(g.table, x));
    return best;
}

int main() {
    std::ifstream input("join.in");
    for (int shape = 0; shape < 8; ++shape) {
        int width;
        Word base;
        input >> width >> base;
        assert(input && width >= 0 && width <= 64);
        Lookup delta{};
        for (int i = 0; i < width; ++i) input >> delta[i/8][1 << (i%8)];
        complete(delta);

        int count;
        input >> count;
        std::vector<MatchingChoice> choices(count);
        for (auto& b : choices) input >> b.mask >> b.bias >> b.first >> b.difference;
        input >> count;
        std::vector<Transform> group(count);
        for (auto& g : group) {
            input >> g.offset;
            for (int i = 0; i < width; ++i) {
                int j;
                input >> j;
                assert(input && j >= 0 && j < width);
                g.table[i/8][1 << (i%8)] = Word(1) << j;
            }
            complete(g.table);
        }

        Word known = 0;
        std::vector<Word> partial{0};
        for (int deletion = 0; deletion < 7; ++deletion) {
            Word mask;
            int n;
            input >> mask >> n;
            assert(input && n > 0);
            std::unordered_map<Word, std::vector<Word>> by_overlap;
            for (int i = 0; i < n; ++i) {
                Word y;
                input >> y;
                assert(input && !(y & ~mask));
                by_overlap[y & known].push_back(y);
            }
            std::vector<Word> next;
            for (Word x : partial) {
                auto compatible = by_overlap.find(x & mask);
                if (compatible != by_overlap.end()) {
                    for (Word y : compatible->second) next.push_back(x | y);
                }
            }
            partial.swap(next);
            known |= mask;
        }

        std::unordered_set<Word> survivors;
        for (Word x : partial) {
            if (cycle_equations(x, base ^ apply_map(delta, x), choices))
                survivors.insert(canonical(x, group));
        }
        auto size = survivors.size();
        std::ifstream rows("rows" + std::to_string(shape));
        assert(rows);
        Word x;
        std::size_t hits = 0;
        while (rows >> x) {
            auto removed = survivors.erase(canonical(x, group));
            assert(removed == 1);
            ++hits;
        }
        assert(rows.eof() && survivors.empty());
        std::cout << shape << " compatible " << partial.size() << " classes " << size
                  << " matched " << hits << " missing " << survivors.size() << '\n';
    }
}
