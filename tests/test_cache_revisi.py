import unittest
from cache_sim import Cache

class TestRevision(unittest.TestCase):
    def test_thrashing_before(self):
        c = Cache(ways=2)
        self.assertEqual(c.run([0,32,64]*5), [False]*15)
        self.assertEqual(c.stats.evictions, 13)
    def test_four_way_loop3(self):
        c = Cache(ways=4)
        self.assertEqual(c.run([0,32,64]*2), [False]*3+[True]*3)
    def test_xor_loop3(self):
        c = Cache(ways=2,indexing="xor_fold")
        self.assertEqual([c.split(a)[1] for a in (0,32,64)], [0,2,1])
        self.assertEqual(c.run([0,32,64]*2), [False]*3+[True]*3)
    def test_xor_collision_and_eviction(self):
        c = Cache(ways=2,indexing="xor_fold")
        self.assertEqual(c.run([0,20,40,0]), [False]*4)
        self.assertEqual(c.eviction_log, [(0,0),(5,0)])
    def test_address_reconstruction(self):
        for ways in (1,2,4,8):
            c = Cache(ways=ways,indexing="xor_fold")
            for addr in (*range(1024),2**40+3):
                tag,idx,off = c.split(addr)
                self.assertEqual((tag*c.num_sets+(idx^c._fold(tag)))*4+off,addr)
    def test_accounting_and_capacity(self):
        for kwargs in ({"ways":4},{"ways":2,"indexing":"xor_fold"}):
            c = Cache(**kwargs)
            c.run([0,32,64,0,4,128,0]*100)
            s=c.stats
            self.assertEqual(s.accesses,s.hits+s.misses)
            self.assertEqual(s.misses,s.compulsory+s.non_compulsory)
            self.assertEqual(s.evictions,len(c.eviction_log))
            self.assertTrue(all(len(v)<=c.ways for v in c.sets))
            self.assertLessEqual(sum(map(len,c.sets)),8)
    def test_invalid_indexing(self):
        with self.assertRaises(ValueError): Cache(indexing="bad")
        with self.assertRaises(ValueError): Cache(hit_time=-1)
    def test_xor_single_set(self):
        c=Cache(ways=8,indexing="xor_fold")
        self.assertEqual(c.run([0,32,0]),[False,False,True])
    def test_same_block(self):
        c=Cache(ways=2,indexing="xor_fold")
        self.assertEqual(c.run([32,33,35,36]),[False,True,True,False])
    def test_against_reference_model(self):
        import random
        for ways in (1,2,4,8):
            for policy in ("LRU","FIFO"):
                for indexing in ("modulo","xor_fold"):
                    c=Cache(ways=ways,policy=policy,indexing=indexing)
                    sets=[[] for _ in range(8//ways)]
                    rng=random.Random(601)
                    for _ in range(10000):
                        a=rng.randrange(4096); block=a//4
                        tag,idx=divmod(block,len(sets))
                        if indexing=="xor_fold" and len(sets)>1:
                            while tag:
                                tag,digit=divmod(tag,len(sets)); idx ^= digit
                        s=sets[idx]; hit=block in s
                        if hit and policy=="LRU": s.remove(block); s.append(block)
                        elif not hit:
                            if len(s)==ways: s.pop(0)
                            s.append(block)
                        self.assertEqual(c.access(a),hit)
