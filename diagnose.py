import inspect
import linecache
import src.create_chunks as m

print("module", m)
print("file", m.__file__)
for i in range(1, 16):
    print(i, linecache.getline(m.__file__, i).rstrip())
