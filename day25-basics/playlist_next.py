songs=["song1","song2","song3","song4","song5"]
player=iter(songs)
print(next(player))
print(next(player))
print(next(player))
print(next(player))
print(next(player))
try:
    print(next(player))
except StopIteration:
    print("palylist is finished")