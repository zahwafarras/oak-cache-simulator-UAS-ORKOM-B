"""Simulator cache sederhana (read-only, tanpa data; hanya tag/status).
Mendukung Direct-Mapped (ways=1) dan N-way Set Associative (LRU / FIFO)."""
from dataclasses import dataclass, field


def _is_pow2(n: int) -> bool:
    return n > 0 and (n & (n - 1)) == 0


@dataclass
class Stats:
    accesses: int = 0
    hits: int = 0
    misses: int = 0
    compulsory: int = 0   # miss pertama kali blok diakses
    evictions: int = 0    # blok valid yang dibuang
    hit_time: float = 1.0
    miss_penalty: float = 10.0

    @property
    def hit_rate(self) -> float:
        return self.hits / self.accesses if self.accesses else 0.0

    @property
    def miss_rate(self) -> float:
        return self.misses / self.accesses if self.accesses else 0.0

    @property
    def non_compulsory(self) -> int:
        return self.misses - self.compulsory

    @property
    def amat(self) -> float:
        # AMAT = hit time + miss rate x miss penalty (satuan: siklus model)
        return self.hit_time + self.miss_rate * self.miss_penalty


class Cache:
    def __init__(self, num_blocks=8, block_size=4, ways=1, policy="LRU",
                 hit_time=1.0, miss_penalty=10.0, indexing="modulo"):
        if not (_is_pow2(num_blocks) and _is_pow2(block_size) and _is_pow2(ways)):
            raise ValueError("num_blocks, block_size, ways harus pangkat dua")
        if ways > num_blocks:
            raise ValueError("ways tidak boleh melebihi num_blocks")
        if policy not in ("LRU", "FIFO"):
            raise ValueError("policy harus LRU atau FIFO")
        if indexing not in ("modulo", "xor_fold"):
            raise ValueError("indexing harus modulo atau xor_fold")
        if hit_time < 0 or miss_penalty < 0:
            raise ValueError("latensi tidak boleh negatif")
        self.indexing = indexing
        self.num_blocks, self.block_size, self.ways = num_blocks, block_size, ways
        self.num_sets = num_blocks // ways
        self.policy = policy
        # tiap set = list tag; indeks 0 = paling lama (LRU/FIFO victim)
        self.sets = [[] for _ in range(self.num_sets)]
        self.seen = set()
        self.stats = Stats(hit_time=hit_time, miss_penalty=miss_penalty)
        self.eviction_log = []  # (alamat_blok_dibuang, index_set)

    def _fold(self, tag):
        # XOR semua kelompok bit tag selebar bit indeks.
        if self.indexing == "modulo" or self.num_sets == 1:
            return 0
        mask = self.num_sets - 1
        bits = self.num_sets.bit_length() - 1
        result = 0
        while tag:
            result ^= tag & mask
            tag >>= bits
        return result

    def split(self, addr: int):
        """Pecah alamat byte menjadi (tag, index, offset)."""
        if addr < 0:
            raise ValueError("alamat tidak boleh negatif")
        block = addr // self.block_size
        tag, index = divmod(block, self.num_sets)
        return tag, index ^ self._fold(tag), addr % self.block_size

    def access(self, addr: int) -> bool:
        tag, index, _ = self.split(addr)
        block = addr // self.block_size
        s, st = self.sets[index], self.stats
        st.accesses += 1
        if tag in s:
            st.hits += 1
            if self.policy == "LRU":      # FIFO tidak mengubah urutan saat hit
                s.remove(tag)
                s.append(tag)
            return True
        st.misses += 1
        if block not in self.seen:
            st.compulsory += 1
            self.seen.add(block)
        if len(s) >= self.ways:
            victim = s.pop(0)
            st.evictions += 1
            self.eviction_log.append((victim * self.num_sets + (index ^ self._fold(victim)), index))
        s.append(tag)
        return False

    def run(self, trace):
        return [self.access(a) for a in trace]

    @property
    def tag_comparators(self) -> int:
        return self.ways  # biaya relatif: pembanding tag paralel per akses


def load_trace(path):
    with open(path) as f:
        return [int(x) for x in f.read().split()]
