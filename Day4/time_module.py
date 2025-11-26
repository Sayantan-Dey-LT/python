#time module
import time

#1
##print(time.time()) #prints seconds from jan1,1970

#2
##start = time.time()
##for i in range(100000000):
##    pass
##end = time.time()
##print(end-start)

#3
##for i in range(10):
##    print(".")
##    time.sleep(0.8)

#4
#time.ctime(secs)
#converts a time expresss in seconds singce the epoch into a human read
#able string
print(time.ctime(1))





