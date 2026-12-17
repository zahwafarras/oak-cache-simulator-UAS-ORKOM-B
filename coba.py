from cache_sim import Cache

dm = Cache(8, 4, ways=1)
w2 = Cache(8, 4, ways=2, policy="LRU")

trace = [0, 32, 0, 32]
print("DM   :", dm.run(trace))
print("2-way:", w2.run(trace))
