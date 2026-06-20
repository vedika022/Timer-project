import time

# time.sleep(3)

my_time = int(input('Enter Time in Seconds : '))

for x in range(my_time,0,-1) :
    seconds = x % 60
    minutes = int(x / 60) % 60
    hours = int(x / 3600)
    print(f"{hours :02}:{minutes :02}:{seconds :02}")
    time.sleep(1)

print('Times Up !!')