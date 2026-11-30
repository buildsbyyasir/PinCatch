// Exact-file duplicate detector for downloaded pin media.
// It hashes file bytes and size; it does not perform perceptual/image-similarity matching.
// Build: g++ -std=c++20 -O2 -Wall -Wextra -pedantic media_deduplicator.cpp -o media_deduplicator
// Run:   ./media_deduplicator image-a.jpg image-b.jpg image-c.png
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>

struct Fingerprint { std::uint64_t hash = 14695981039346656037ULL; std::uint64_t size = 0; };
static bool fingerprint(const std::string& path, Fingerprint& out) {
    std::ifstream file(path, std::ios::binary);
    if (!file) return false;
    char block[8192];
    while (file) {
        file.read(block, sizeof(block));
        const auto count = file.gcount();
        for (std::streamsize i = 0; i < count; ++i) {
            out.hash ^= static_cast<unsigned char>(block[i]);
            out.hash *= 1099511628211ULL;
        }
        out.size += static_cast<std::uint64_t>(count);
    }
    return !file.bad();
}
int main(int argc, char** argv) {
    if (argc < 2) { std::cerr << "Usage: media_deduplicator <file> [file ...]\n"; return 2; }
    std::unordered_map<std::string, std::string> firstSeen;
    bool hadError = false;
    for (int i = 1; i < argc; ++i) {
        Fingerprint fp;
        if (!fingerprint(argv[i], fp)) {
            std::cerr << "Cannot read: " << argv[i] << '\n'; hadError = true; continue;
        }
        const std::string key = std::to_string(fp.size) + ":" + std::to_string(fp.hash);
        const auto [it, inserted] = firstSeen.emplace(key, argv[i]);
        if (inserted) std::cout << "Unique: " << argv[i] << '\n';
        else std::cout << "Duplicate: " << argv[i] << " matches " << it->second << '\n';
    }
    return hadError ? 1 : 0;
}
