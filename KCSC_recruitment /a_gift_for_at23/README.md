### 1 FIND BUG
____________________________________________________________________________________________________________________________________________________________________________
- Chúng ta có hàm main:

<img width="569" height="121" alt="image" src="https://github.com/user-attachments/assets/e41c3c5d-9e0c-4c4d-b429-32a83a5393e5" />

- Va hàm gift:

<img width="437" height="384" alt="image" src="https://github.com/user-attachments/assets/56dcd36d-4b0b-42d4-b8e9-02d6907eb8d4" />


---> bug buffer overflow 
- Ở đây bên trong hàm gift có một biến v1=0, vòng lặp sẽ kiểm tra v1 <= 1 ---> nghĩa là có thể nhập payload 2 lần:
  + Lần 1 là có thể ghi đè thoải mái khi v1 nằm ở [rbp - 0x28] == 0 nên ta có thể tận dụng lân này để đi leak các đia chỉ 
  + Lần 2 khi v1 =1 thì sẽ thoát khỏi vòng lặp và quay lại main đồng thời kiểm tra canary --> loop về main 

- Checksec ta thấy :

<img width="811" height="204" alt="image" src="https://github.com/user-attachments/assets/d5f272ad-784d-4318-aac0-41597acf2f5c" />

### 2 IDEA
____________________________________________________________________________________________________________________________________________________________________________

- Hướng đi của ta sẽ là leak được libc để thực thi system("/bin/sh")
- Nhưng khi nhìn lại bên trong stack thi bên trong phạm vi có thể leak không hề có một địa chỉ libc nào

   <img width="489" height="357" alt="image" src="https://github.com/user-attachments/assets/b245f0e9-4e54-4f0c-8c58-644fcd389ee5" />

- Vậy nên ta sẽ phải stack pivot cho nó đến gần với vùng stack có địa chị libc để trong vòng 0x40 có thể leak được libc
- Đầu tiên mình sẽ leak Canary

Bước 1 :
- Leak canary :

<img width="837" height="208" alt="image" src="https://github.com/user-attachments/assets/4b3d2f6d-4d5a-498d-b893-f5f6e3221934" />

- Ghi đè 1 byte của địa chỉ rip đang trỏ đến là địa chỉ ngay sau hàm gift, Thay đổi địa chỉ trỏ đến sau hàm gift thành địa chỉ main

<img width="717" height="154" alt="image" src="https://github.com/user-attachments/assets/665965bd-299f-4abe-bdcd-0aaf8d38f66c" />

chương trình sẽ tiếp tục chạy lại về main
Bước 2 :
- Ở ta cần leak thêm exe để chút nữa ta loop lại về hàm read của gift ở bên trong dễ hơn 
- Nhập payload để Leak exe :
- 
<img width="1296" height="265" alt="image" src="https://github.com/user-attachments/assets/798ea502-0265-4a95-98c5-86410a294fad" />
<img width="803" height="194" alt="image" src="https://github.com/user-attachments/assets/ee07d8df-776f-45be-b11f-605b153544c4" />

-  tiếp tục Loop trở về main với việc ghi đè 1 byte vào rip 

<img width="939" height="286" alt="image" src="https://github.com/user-attachments/assets/feca433e-19fd-4214-a249-e5a71766c4d9" />

chương trình sẽ tiếp tục chạy lại về main
Bước 3 :
- Tiếp theo ta Leak nốt stack để stack pivot :

  <img width="959" height="521" alt="image" src="https://github.com/user-attachments/assets/2a77a87d-4bcc-42c0-ad32-a4ba72f06779" />
  <img width="811" height="163" alt="image" src="https://github.com/user-attachments/assets/d8eb2ac3-0963-4064-8733-9c8c6062c130" />

- Stack pivot về một vùng địa chỉ gần với nơi có libc trên stack 

  <img width="1350" height="521" alt="image" src="https://github.com/user-attachments/assets/398fe3f2-58e4-4a77-9fda-81f9fc3fbe49" />

  <img width="1354" height="593" alt="image" src="https://github.com/user-attachments/assets/d3ccb723-513f-43b9-bcd6-087474de3088" />

  <img width="1066" height="990" alt="image" src="https://github.com/user-attachments/assets/4fe653e0-6fb8-456a-9d52-083e0569a0ff" />

 - Read để loop tiếp về main

  <img width="1093" height="256" alt="image" src="https://github.com/user-attachments/assets/6ad4b3cf-3b1a-40d4-b6b0-f922929942d9" />

Bước 4 :
- Sau khi stack pivot xong ta đã có thể leak được libc :

  <img width="1110" height="300" alt="image" src="https://github.com/user-attachments/assets/042b3587-c4d7-491b-a574-e30b79d637d8" />
  <img width="809" height="200" alt="image" src="https://github.com/user-attachments/assets/c9c9348c-39c9-4a7f-862d-d46042f37ddf" />

- nhập tiếp để pop rax vào một địa chỉ exe rồi loop về read

  <img width="852" height="240" alt="image" src="https://github.com/user-attachments/assets/7611dbc7-2ef6-4c32-adc1-525e7d8957b4" />
  <img width="852" height="240" alt="image" src="https://github.com/user-attachments/assets/fa5c3315-11f6-4f95-af0c-3d372ec530c4" />

- nhâp vào lần lượt pop rsi(cho bằng 0), pop rdi(cho bằng địa chỉ chứa /bin/sh), pop rax(0x3b)

  <img width="852" height="371" alt="image" src="https://github.com/user-attachments/assets/a99bca7a-bd94-4246-8d92-d83dfc38ccf8" />

- Chay tiếp và ta sẽ thực thi được /bin/sh
-__- YAYYYYYYYYYY ta đã có shell (cô ấy :(( )
  <img width="809" height="371" alt="image" src="https://github.com/user-attachments/assets/271858ed-9816-465d-976e-662e9bf0253e" />
