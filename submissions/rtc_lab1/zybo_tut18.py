# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 130
$comment RegBlock example with dma bridge - reading profiler time stamps
"""
import time

from regBlockEMU import RegBlock 

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}

ip = dict()

for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    
print(ip)     

ip['bridge'].set_u32(0x1,0x12345678)

# get profiler register value, timetick in multiples of clk cycles = 10ns
reg_addr = 0x200


timestamps = []
for i in range(10):
    timestamps.append(ip['bridge'].get_u32(reg_addr))
    time.sleep(0.1)
# sleep time is 100ms --> explain the actual measured timestamps!!!

print(timestamps)

# convert timestamps to ms
# timestamp is given in 10ns steps
print('List of timestamps from profiler register 0x200 in IP-core "dma_axi_bridge":')
for item in timestamps:
    print('{} ms'.format(item/100000))

"""delta = []
for i in range(len(timestamps)-1):
    print(i,timestamps[i])
    delta.append(timestamps[i+1]-timestamps[i])"""
#delta is the timespamp itself because register resets on every read
delta_us = [t/100 for t in timestamps[1:]] #First elemnet  is ignored, previous read could be anytime
print(f' delta timestamps in usec:{delta_us}')
max = max(delta_us)
min = min(delta_us)
avg = sum(delta_us)/len(delta_us)
print(f"Average = {avg}\n")
print(f"Max = {max}\n")
print(f"Min = {min}\n")


#=============================================================================================
#
#  TODO:  determine the min, max and average delta times of the for-loop iterations in usec 
"""
 delta timestamps in usec:[100214.25, 100162.11, 100156.42, 100172.86, 100168.14, 100172.26, 100167.38, 100163.25, 100158.18]
Average = 100170.53888888887

Max = 100214.25

Min = 100156.42

delta is the timestamp itself because register resets on every read. time.sleep(0.1)
guarantees only the minimum time between two reads, the scheduler could delay giving this process to the CPU 
depending on the number of other processes running in the background.
"""
while True:
    time.sleep(1)