# Sockets and ports

[Mở bài tương tác](sockets-and-ports.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Giải thích được socket là điểm cuối API của ứng dụng, port dùng để phân biệt
dịch vụ, và chuỗi gọi cơ bản của server `socket → bind → listen → accept` so
với client `socket → connect`.

## Nguồn và phạm vi

Nguồn chính là [POSIX socket](https://pubs.opengroup.org/onlinepubs/9699919799/functions/socket.html),
[bind](https://pubs.opengroup.org/onlinepubs/9699919799/functions/bind.html),
[listen](https://pubs.opengroup.org/onlinepubs/9699919799/functions/listen.html),
[accept](https://pubs.opengroup.org/onlinepubs/9699919799/functions/accept.html)
và [connect](https://pubs.opengroup.org/onlinepubs/9699919799/functions/connect.html),
đọc ngày 20-12-2026. Bài mô tả API và ranh giới ứng dụng–transport, không dạy
triển khai một web framework cụ thể.

## Ý chính

- Socket là handle để chương trình giao tiếp qua một address family và kiểu transport.
- `bind` gắn socket server với local address/port; `listen` đưa socket vào trạng thái chờ kết nối.
- `accept` tạo socket kết nối mới cho client, giữ socket listening để nhận client tiếp theo.
- Client dùng `connect`; port và địa chỉ cùng xác định endpoint của flow.

## Thực hành 45 phút

Vẽ hai process và bốn socket. Đánh dấu socket listening, socket connection,
local/remote address và port. Viết thứ tự gọi API cho server và client, rồi giải
thích vì sao `accept` không thay thế socket listening.

## Hoàn tất khi

Bạn phân biệt được port với socket, listening socket với connected socket, và
giải thích được client nào đi vào socket nào trên server.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary nhóm](../technical-terms.md).

[Nhóm chủ đề](../README.md)

## Ví dụ đối chiếu

Vẽ hai kết nối TCP đồng thời từ cùng một IP máy khách đến cùng IP máy chủ ở cổng 443. Gán hai cổng nguồn ví dụ 51001 và 51002. Khi phản hồi trở về, thông tin nào giúp hệ điều hành giao dữ liệu cho đúng socket?

- **Ephemeral port** — Cổng tạm mà hệ điều hành thường chọn khi ứng dụng mở kết nối đi mà chưa chỉ định cổng nguồn. [RFC 6056](https://www.rfc-editor.org/rfc/rfc6056.html)
