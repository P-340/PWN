### 1 REVERSE
ta có một hàm pwnme bị lỗi buffer overflow

<img width="1286" height="513" alt="image" src="https://github.com/user-attachments/assets/710d5775-50e2-4d4c-9453-81ba8906ca2e" />

ở đây ta thấy có func print_file(a1) sẽ print ra file chứa trong đia chỉ của rdi 

<img width="509" height="478" alt="image" src="https://github.com/user-attachments/assets/c99b89e7-480c-4329-ae27-5bb1e0827275" />

### 2 EXPLOIT
các gadget quan trọng 
0x0000000000400628 : mov qword ptr [r14], r15 ; ret ---> vứt name file flag\x00 vào một vùng nhớ bss không bị ảnh hưởng bởi aslr
0x0000000000400690 : pop r14 ; pop r15 ; ret  --> truyen vao r14 r15 dữ liệu 
0x0000000000400693 : pop rdi ; ret --> chuyen dia chi chứa flag vào rdi
cuối cùng là nhảy đến print_file là ta có flag roa


