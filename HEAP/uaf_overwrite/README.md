source : https://dreamhack.io/wargame/challenges/357
### I REVERSE

<img width="501" height="514" alt="image" src="https://github.com/user-attachments/assets/39e28f20-5c34-4b1f-a7fe-99c255e1ed72" />

có 3 hàm 
1. human
2. robot
3. custom
ta kiểm tra custom trước

<img width="492" height="680" alt="image" src="https://github.com/user-attachments/assets/53ded4db-7583-4c86-ad1a-6dfc5fefb747" />

hàm này dùng để malloc(nhập size,size > 0xff) và free(nhập index,index< 10)
nếu nhập các index lớn hơn hoặc bằng 10 thì sẽ không free 

tiếp đến là hàm human 

<img width="493" height="295" alt="image" src="https://github.com/user-attachments/assets/c7aae648-4bb2-44b3-ba87-b266f3fd9604" />

hàm này cho phép malloc(0x20) và ghi thẳng vào chunks + 16 một số int 4 bytes (weight) và ghi vào chunks +24 một số int 8 bytes (age)(do định dạng của age là %ld nên chính là một giá trị 8 bytes) rồi free

cuối cùng là hàm robot 

<img width="305" height="342" alt="image" src="https://github.com/user-attachments/assets/8bc8124f-caef-4534-a749-afbb8c106a61" />

hàm này cho phép malloc(0x20) và ghi thẳng vào chunks + 16 và call (push đia chỉ rip hiện tại và nhảy đến địa chỉ đó) (* qword)robot +3 nghia là có thể trùng ngay với vị trí đã viết age vừa rồi 

### 2 IDEA
đầu tiên ta sẽ leak libc:
A = malloc(0x500)
B = malloc(0x500) + free(idx = 0 --> free thằng A) 

<img width="803" height="405" alt="image" src="https://github.com/user-attachments/assets/150c6c72-a5d2-4ccb-b729-3ca67606495c" />

<img width="812" height="309" alt="image" src="https://github.com/user-attachments/assets/1da47a29-eefa-4c5f-8695-f3580f82d0b2" />

ta có thể thấy rằng sau khi free được A thì bên trong unsofted bin có chứa thằng A vì (chunks A dài > 0x420 ) và fd_pointer và bk_pointer của A đều trỏ vào môt đia chỉ libc được gọi là main arena

C = malloc(0x500)--> lấy chunks A từ unsofted bin để malloc  rồi ---->> leak libc base
sau đó dùng one gadget đến lấy shell
gọi human(weight = một số bất kỳ, age = one_gadget)

<img width="812" height="273" alt="image" src="https://github.com/user-attachments/assets/7c7ddb89-262a-4bbd-81f0-acaab97bd3dd" />

gọi robot(weight = một số bất kỳ, call (*qword)robot + 24 = call one_gadget ----> lấy được shell )
