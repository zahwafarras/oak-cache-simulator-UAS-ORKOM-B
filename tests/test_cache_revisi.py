import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from cache_sim import Cache

def dm():   return Cache(8, 4, ways=1)
def w2(p="LRU"): return Cache(8, 4, ways=2, policy=p)

class TestCache(unittest.TestCase):
    # S1: miss pertama (cold) lalu hit pada alamat sama
    def test_s1_cold_miss_then_hit(self):
        self.assertEqual(dm().run([0, 0]), [False, True])

    # S2 (batas offset): byte 0..3 satu blok; byte 4 blok berikutnya
    def test_s2_block_boundary(self):
        self.assertEqual(dm().run([0, 3, 4]), [False, True, False])

    # S3: direct-mapped, alamat 0 dan 32 berebut index 0 -> semua miss
    def test_s3_dm_conflict(self):
        self.assertEqual(dm().run([0, 32, 0, 32]), [False] * 4)

    # S4: 2-way menampung kedua blok konflik
    def test_s4_2way_resolves_conflict(self):
        self.assertEqual(w2().run([0, 32, 0, 32]), [False, False, True, True])

    # S5: urutan LRU: 0m,32m,0h,64m(buang 32),0h,32m
    def test_s5_lru_order(self):
        c = w2("LRU")
        self.assertEqual(c.run([0, 32, 0, 64, 0, 32]),
                         [False, False, True, False, True, False])
        self.assertEqual(c.eviction_log[0], (8, 0))  # blok 8 (alamat 32) dibuang dari set 0

    # S6: FIFO berbeda dari LRU pada urutan yang sama
    def test_s6_fifo_differs(self):
        self.assertEqual(w2("FIFO").run([0, 32, 0, 64, 0, 32]),
                         [False, False, True, False, False, False])

    # S7 (batas): trace kosong -> tidak ada pembagian nol
    def test_s7_empty_trace(self):
        c = dm(); c.run([])
        self.assertEqual((c.stats.hit_rate, c.stats.miss_rate), (0.0, 0.0))

    # S8 (batas): alamat negatif & konfigurasi tidak valid ditolak
    def test_s8_invalid_inputs(self):
        with self.assertRaises(ValueError): dm().access(-1)
        with self.assertRaises(ValueError): Cache(6, 4, 1)
        with self.assertRaises(ValueError): Cache(8, 4, 16)
        with self.assertRaises(ValueError): Cache(8, 4, 2, policy="MRU")

    # S9 (batas): alamat sangat besar tetap terpecah benar
    def test_s9_large_address(self):
        tag, idx, off = dm().split(2**20 + 7)
        self.assertEqual((tag * 8 + idx) * 4 + off, 2**20 + 7)

    # S10: AMAT = hit_time + miss_rate * penalty
    def test_s10_amat(self):
        c = dm(); c.run([0, 0, 0, 0])    # 1 miss, 3 hit
        self.assertAlmostEqual(c.stats.amat, 1 + 0.25 * 10)

    # S11: fully associative (ways = num_blocks) tidak punya conflict miss
    def test_s11_fully_assoc(self):
        c = Cache(8, 4, ways=8); trace = [4 * i for i in range(8)] * 2
        c.run(trace)
        self.assertEqual(c.stats.misses, 8)

    # S12: thrashing pada 2-way set associative (3 blok berebut set 0 berulang kali)
    def test_s12_thrashing(self):
        c = w2("LRU")
        # 8 sets * 4 bytes = 32 bytes per set stride -> alamat 0, 32, 64 sama-sama ke set 0
        thrash = [0, 32, 64] * 5
        results = c.run(thrash)
        self.assertEqual(results, [False] * len(thrash))
        self.assertEqual(c.stats.hit_rate, 0.0)
        self.assertGreater(len(c.eviction_log), 0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
