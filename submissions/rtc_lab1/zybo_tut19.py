# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 140
$comment Determine runtime jitter of for-loop with profiler register
"""
import time
from regBlockEMU import RegBlock  

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200
ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    
def profiler(n):
    return ip['bridge'].get_u32(profiler_addr+n)        

# get profiler register value, timetick in multiples of clk cycles = 10ns
timestamp = []
for i in range(10):
    timestamp.append(profiler(0))
    time.sleep(0.1)
print(timestamp)
#delta is the timespamp itself because register resets on every read
delta_us = [t/100 for t in timestamp[1:]] #First elemnet  is ignored, previous read could be anytime
print(f' delta timestamps in usec:{delta_us}')
max = max(delta_us)
min = min(delta_us)
avg = sum(delta_us)/len(delta_us)
print(f"Average = {avg}\n")
print(f"Max = {max}\n")
print(f"Min = {min}\n")
print(f"Jitter = {max-min}\n")

#===================================================
#  TODO: 1) Determine the runtime jitter of the for-loop
#        
#
"""
 delta timestamps in usec:[100197.78, 100161.34, 100159.32, 100168.04, 100160.21, 100156.17, 100153.42, 100171.52, 100169.13]
Average = 100166.32555555557

Max = 100197.78

Min = 100153.42

Jitter = 44.36000000000058

"""
cnt = 0
while True:
    ip['core'].set_u32(0x5,cnt)
    cnt += 1

    time.sleep(0.001)