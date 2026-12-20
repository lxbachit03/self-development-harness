# Technical terms — Sockets and ports

[Glossary nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **Socket** | Handle mà process dùng để gửi, nhận hoặc chờ giao tiếp mạng. | [POSIX socket](https://pubs.opengroup.org/onlinepubs/9699919799/functions/socket.html) |
| **Port** | Số logic giúp transport phân biệt endpoint hoặc dịch vụ trên cùng một host. | [POSIX socket](https://pubs.opengroup.org/onlinepubs/9699919799/functions/socket.html) |
| **bind** | Gắn socket với local address và port được chọn. | [POSIX bind](https://pubs.opengroup.org/onlinepubs/9699919799/functions/bind.html) |
| **listen** | Đặt connection-mode socket vào trạng thái chờ connection request. | [POSIX listen](https://pubs.opengroup.org/onlinepubs/9699919799/functions/listen.html) |
| **accept** | Lấy một connection đang chờ và trả về socket mới dành cho connection đó. | [POSIX accept](https://pubs.opengroup.org/onlinepubs/9699919799/functions/accept.html) |
| **connect** | Yêu cầu socket client tạo connection tới peer address. | [POSIX connect](https://pubs.opengroup.org/onlinepubs/9699919799/functions/connect.html) |
| **Ephemeral port** | Cổng tạm mà hệ điều hành thường chọn khi ứng dụng mở kết nối đi mà chưa chỉ định cổng nguồn. | [RFC 6056](https://www.rfc-editor.org/rfc/rfc6056.html) |
