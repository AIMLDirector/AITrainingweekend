import time
import os
print(time.time())
print(time.ctime())

start = time.time()
time.sleep(5)
end = time.time()
print("Elapsed time:", end - start, "seconds")


print(time.strftime("%Y-%m-%d %H:%M", time.localtime()))