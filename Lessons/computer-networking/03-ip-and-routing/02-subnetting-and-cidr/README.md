# Subnetting và CIDR

[Mục lục Computer Networking](../../README.md) · [Nhóm IP và routing](../README.md) · [Technical terms](technical-terms.md)

## Mục tiêu

Bạn sẽ đọc CIDR notation, phân biệt network prefix với host bits và giải thích route aggregation cùng longest-prefix match.

## Nguồn và phạm vi

IETF RFC 4632, đọc ngày 20-12-2026. Nội dung tập trung vào classless addressing, prefix length, allocation, aggregation và route selection.

## Khái niệm chính

- CIDR biểu diễn một block bằng địa chỉ và prefix length, thay cho class A, B hoặc C.
- Prefix xác định phần mạng. Phần còn lại là không gian host trong block.
- Aggregation gom các prefix phù hợp để giảm thông tin định tuyến.

## Thực hành

Cho block 192.0.2.0/24, chia thành bốn /26 rồi vẽ prefix, host space và một route summary. Giải thích route nào được chọn khi có /24 và một /26 cụ thể.

## Học tương tác

Bài tương tác nằm trong [lesson-data.json](lesson-data.json) và [02-subnetting-and-cidr.html](02-subnetting-and-cidr.html).

## Ví dụ đối chiếu

Tự tính subnet của `192.0.2.70/26` trước. IPv4 còn 32 − 26 = 6 bit host nên mỗi khối có 64 địa chỉ. Bốn khối bắt đầu tại .0, .64, .128 và .192. Địa chỉ .70 thuộc mạng .64, có broadcast .127 và dải host .65–.126. Nếu máy đích là .130, hãy tra bảng định tuyến để chọn bước kế tiếp. Đừng áp dụng công thức trừ hai địa chỉ máy móc cho [liên kết điểm nối điểm /31](https://www.rfc-editor.org/rfc/rfc3021.html).

- **Subnet mask** — Mặt nạ chọn các bit của prefix. Với IPv4, `/26` tương ứng `255.255.255.192`. [RFC 1878](https://www.rfc-editor.org/rfc/rfc1878.html)
- **Broadcast address** — Địa chỉ có toàn bộ bit host bằng 1 trên subnet IPv4 thông thường. Ví dụ `192.0.2.63` cho mạng `192.0.2.0/26`. [RFC 1878](https://www.rfc-editor.org/rfc/rfc1878.html)
- **Default gateway** — Router được dùng làm bước tiếp theo khi tra bảng định tuyến và tuyến mặc định là tuyến phù hợp nhất. [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html)
