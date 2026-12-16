# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 150
$comment Determine min/max/average times to access pmod pins
"""
import time
from regBlockEMU import RegBlock 

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200
ip = dict()

# create memory mappings for the 2 ip-cores
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    
def profiler(n):
    return ip['bridge'].get_u32(profiler_addr+n)        

#===================================================
#  TODO: 1) for 1000 write operations to the pmod, determine min, max and average times
#        2) print the results
#
pmod_addr =0x0F  # ????? get pmod_o address from register table
cnt = 0
delta_list = []
while True:
    profiler(0)                        # dummy read from profiler register
    ip['core'].set_u32(pmod_addr,cnt)  # write couter value to PMOD
    deltatime = profiler(0)            # time difference since dummy read
    delta_list.append(deltatime)
    cnt += 1
    if (cnt % 1000) == 0:
        min_time = min(delta_list)
        max_time = max(delta_list)
        avg_time = sum(delta_list)/len(delta_list)
        print(f"Min = {min_time/100:.2f} us  Max = {max_time/100:.2f} us  Avg = {avg_time/100:.2f} us")#100 because 1 tick = 10ns
        delta_list = []


    time.sleep(0.001)

    """
Min = 22.63 us  Max = 57.76 us  Avg = 23.89 us
Min = 21.76 us  Max = 52.29 us  Avg = 23.26 us
Min = 21.64 us  Max = 31.56 us  Avg = 23.24 us
Min = 21.54 us  Max = 43.05 us  Avg = 23.40 us
Min = 21.93 us  Max = 59.61 us  Avg = 23.37 us
    """