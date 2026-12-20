"""Membuat file workload deterministik (seed tetap) di folder workloads/."""
import random
from pathlib import Path
Path("workloads").mkdir(exist_ok=True)

def save(name, trace):
    with open(f"workloads/{name}.txt", "w") as f:
        f.write("\n".join(map(str, trace)) + "\n")

# 1. Sekuensial: byte 0..511 berurutan (spatial locality)
save("sequential", list(range(512)))

# 2. Acak: 1000 alamat acak di ruang 256 byte (64 blok), seed=42
rnd = random.Random(42)
save("random", [rnd.randrange(256) for _ in range(1000)])

# 3. Ping-pong konflik: array A (base 0) dan B (base 32) diakses selang-seling,
#    sehingga blok A[i] dan B[i] berebut indeks yang sama di direct-mapped (8 blok x 4 B)
save("thrash", [a for _ in range(100) for i in range(4) for a in (4 * i, 32 + 4 * i)])

# 4. Loop-3: 3 blok konflik (0, 32, 64) diakses siklik -> kasus sulit untuk LRU 2-way
save("loop3", [a for _ in range(200) for a in (0, 32, 64)])

# 5. Hot-cold: blok "panas" 0 sering diakses, blok "dingin" mengalir lewat set yang sama
hc = []
for k in range(1, 201):
    hc += [0, 32 * (k + 1), 0]   # 0 = hot; 32*(k+1) = blok dingin unik, set sama
save("hotcold", hc)
