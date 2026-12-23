### 1 REVERSE 
___________________________________________________________________________________________________________________________________________________________________________________________

<img width="351" height="289" alt="Screenshot from 2026-12-20 23-18-02" src="https://github.com/user-attachments/assets/d47de102-aaba-400d-9ef5-3eaa0b8fa8ae" />

- Ta thấy hàm sys_read cho phép ta nhập 0x200 bytes vào buffer  --> buffer overflow

- Đọc asm của hàm start ta thấy được :

<img width="479" height="397" alt="image" src="https://github.com/user-attachments/assets/8dc8ecb2-186c-45fe-948f-fc1628f9121d" />

- Ngay sau hàm sys_write tại vị trí start + 0x46 cho phép lấy dữ liệu lần lượt tai các giả trị tại lần lượt vị trí rbp-0x13,rbp-0x37,rbp-0x83,rbp-0xcc để truyền vào các thanh ghi rdi,rsi,rdx,ax
  
- Sau đó chương trình sẽ chạy syscall (nếu như rax không phải là 0x3b)

----> Nghĩa là ở đây ta có thể nhập payload vao để thao túng các thanh ghi bằng cách đặt đúng giá trị cần để chạy syscall 
### 2 IDEA
___________________________________________________________________________________________________________________________________________________________________________________________
- Hướng đi của ta sẽ là ghi shellcode vào một vùng rwx section,thế nhưng lại không có môt vùng nào như vậy

<img width="805" height="274" alt="image" src="https://github.com/user-attachments/assets/a0981dc4-2f32-4a84-9a6a-d471177a2696" />
  
- Vậy nên ta sẽ sẽ mprotect cho một section-> ghi shell code vào trong vùng đó -> ghi đè rip ,thực thi shellcode 

#### Bước 1: mprotect(0x400000,0x10,7)
- Ta nhập payload vào buffer như sau :

      payload = b'A'*0x34
      payload += b'\x0a\x00'
      payload = payload.ljust(0x7d)
      payload += p64(0x7)
      payload = payload.ljust(0xc9) 
      payload += p64(0x10)
      payload = payload.ljust(0xed)
      payload += p64(0x400000)
      payload = payload.ljust(0x100,b'B')
      payload += p64(0x400b00)
      payload += p64(0x000000000040100b) 


  <img width="660" height="638" alt="Screenshot from 2026-12-23 16-17-42" src="https://github.com/user-attachments/assets/2dd4f0e1-7cc2-4eab-b925-6d38f5232fcb" />

  
- Với buffer như vậy thì chương trình sẽ lấy rdi = 0x400000, rsi = 0x10, rdx = 7, ax = 0x0a và thực thi mprotect(0x400000,0x10,7)

NOTE : 
- rdi bắt buộc phải là địa chỉ đầu tiên của một vùng địa chỉ thì 
- Đăt rsi = 0x10 không phải vì chỉ cần thực thi một vùng 0x10 bytes, mà là nếu để vậy thì khi mprotect vẫn có thể cấp quyền write và execute cho cả page

<img width="1296" height="154" alt="image" src="https://github.com/user-attachments/assets/77292173-464d-46f8-b08d-259d5122a3f3" />
 
#### Bước 2:
- Sau khi đã có một vùng rwx section, ta sẽ chọn 0x400a00 là nơi ghi shell code
- Nhìn vào trong sys_read ta thấy

  <img width="540" height="92" alt="image" src="https://github.com/user-attachments/assets/0254240d-3f54-4db9-ba3a-fff86b3e476e" />

- rsi = rbp-0x100 vậy nên trước đó trong pay load bước 1 ta đã phải ghi đè rbp thành 0x400b00 rồi
  
  <img width="490" height="474" alt="image" src="https://github.com/user-attachments/assets/9944608f-0a2a-477b-99f8-5c020394850a" />

- Tiến hành nhập shellcode vao địa chỉ 0x400a00

<img width="724" height="310" alt="image" src="https://github.com/user-attachments/assets/3a619823-29a5-4e86-a52c-cee1ef72a5e1" />

- Đồng thời ghi b'/bin/sh' lên địa chỉ 0x400a40 

<img width="724" height="310" alt="image" src="https://github.com/user-attachments/assets/7a162275-f856-4645-bfde-39ead6aa7ed9" />

- Và overwrite rip mới để nhảy đến 0x400a00 để thực thi shell code 

<img width="644" height="280" alt="image" src="https://github.com/user-attachments/assets/cb780a5a-14cf-4f02-ad33-af40f391f146" />


YAY , ta đã có shell !!!
<img width="986" height="146" alt="image" src="https://github.com/user-attachments/assets/1979f416-b3fd-4dcc-a9c2-253b57de225e" />

