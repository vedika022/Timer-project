import time

# time.sleep(3)

my_time = int(input('Enter Time in Seconds : '))

for x in range(my_time,0,-1) :
    print(x)
    time.sleep(1)

print('Times Up !!')