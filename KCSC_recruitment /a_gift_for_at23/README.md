### 1 FIND BUG

- Hàm main:

<img width="569" height="121" alt="image" src="https://github.com/user-attachments/assets/e41c3c5d-9e0c-4c4d-b429-32a83a5393e5" />

- Hàm gift:

<img width="576" height="504" alt="image" src="https://github.com/user-attachments/assets/adfab913-baa1-4701-bf32-220f041dd07c" />

- Ta có bug buffer overflow 
- Ở đây luồng ghi đè sẽ cho phép nhập 2 :
  + Lần 1 là có thể ghi đè thoải mái khi v1 nằm ở [rbp - 0x28] == 0, sau đó sẽ là  ++v1
  + Lần 2 khi v1 đã >=1 thì sẽ thoát khỏi vòng lặp và quay lại main đồng thời kiểm tra canary

- Checksec ta thấy 

<img width="811" height="204" alt="image" src="https://github.com/user-attachments/assets/d5f272ad-784d-4318-aac0-41597acf2f5c" />

### 2 Idea 
Ta sẽ đi leak lần lượt canary , exe, stack, libc -> syscall thực thi system("/bin/sh")
Bước 1 :
- Leak canary : 

<img width="1296" height="325" alt="image" src="https://github.com/user-attachments/assets/d5274ea2-9e5b-4525-aa2e-78729a90f252" />

- Loop trở về main với việc ghi đè 1 byte vào rip 

<img width="1296" height="285" alt="image" src="https://github.com/user-attachments/assets/0a81d7a0-aa24-477e-a8d1-b8b66e165c5a" />

chương trình sẽ tiếp tục chạy lại về main
Bước 2 :
- Leak exe :

<img width="1296" height="265" alt="image" src="https://github.com/user-attachments/assets/798ea502-0265-4a95-98c5-86410a294fad" />
<img width="803" height="194" alt="image" src="https://github.com/user-attachments/assets/ee07d8df-776f-45be-b11f-605b153544c4" />

- Loop trở về main với việc ghi đè 1 byte vào rip 

<img width="939" height="286" alt="image" src="https://github.com/user-attachments/assets/feca433e-19fd-4214-a249-e5a71766c4d9" />

chương trình sẽ tiếp tục chạy lại về main
Bước 3 :
- Leak stack :

  <img width="959" height="521" alt="image" src="https://github.com/user-attachments/assets/2a77a87d-4bcc-42c0-ad32-a4ba72f06779" />
  <img width="811" height="163" alt="image" src="https://github.com/user-attachments/assets/d8eb2ac3-0963-4064-8733-9c8c6062c130" />

- Stack pivot về một vùng địa chỉ gần với nơi có libc trên stack 

  <img width="1350" height="521" alt="image" src="https://github.com/user-attachments/assets/398fe3f2-58e4-4a77-9fda-81f9fc3fbe49" />

  <img width="1354" height="593" alt="image" src="https://github.com/user-attachments/assets/d3ccb723-513f-43b9-bcd6-087474de3088" />

  <img width="1066" height="990" alt="image" src="https://github.com/user-attachments/assets/4fe653e0-6fb8-456a-9d52-083e0569a0ff" />

 - Read để loop tiếp về main

  <img width="1093" height="256" alt="image" src="https://github.com/user-attachments/assets/6ad4b3cf-3b1a-40d4-b6b0-f922929942d9" />

Bước 4 :
- leak libc :

  <img width="1110" height="300" alt="image" src="https://github.com/user-attachments/assets/042b3587-c4d7-491b-a574-e30b79d637d8" />
  <img width="809" height="200" alt="image" src="https://github.com/user-attachments/assets/c9c9348c-39c9-4a7f-862d-d46042f37ddf" />

- nhập tiếp để pop rax vào một địa chỉ exe rồi loop về read

  <img width="852" height="240" alt="image" src="https://github.com/user-attachments/assets/7611dbc7-2ef6-4c32-adc1-525e7d8957b4" />
  <img width="852" height="240" alt="image" src="https://github.com/user-attachments/assets/fa5c3315-11f6-4f95-af0c-3d372ec530c4" />

- nhâp vào lần lượt pop rsi(cho bằng 0), pop rdi(cho bằng địa chỉ chứa /bin/sh), pop rax(0x3b)

  <img width="852" height="371" alt="image" src="https://github.com/user-attachments/assets/a99bca7a-bd94-4246-8d92-d83dfc38ccf8" />

- Chay tiếp và ta sẽ thực thi được /bin/sh
- YAYYYYYYYYYY ta đã có shell (cô ấy :(( )
  <img width="809" height="371" alt="image" src="https://github.com/user-attachments/assets/271858ed-9816-465d-976e-662e9bf0253e" />

   
