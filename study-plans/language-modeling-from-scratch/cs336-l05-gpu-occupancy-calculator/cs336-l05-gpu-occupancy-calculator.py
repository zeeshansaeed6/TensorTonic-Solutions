def gpu_occupancy(threads_per_block,registers_per_thread,shared_mem_per_block,max_threads_per_sm,max_warps_per_sm,max_blocks_per_sm,max_registers_per_sm,max_shared_mem_per_sm,warp_size=32):
    w=(threads_per_block+warp_size-1)//warp_size
    t=w*warp_size
    limits=[max_blocks_per_sm,max_threads_per_sm//t,max_warps_per_sm//w]
    if registers_per_thread:
        limits.append(max_registers_per_sm//(registers_per_thread*t))
    if shared_mem_per_block:
        limits.append(max_shared_mem_per_sm//shared_mem_per_block)
    b=min(limits)
    return {'blocks_per_sm':b,'resident_warps':b*w,'occupancy':b*w/max_warps_per_sm}