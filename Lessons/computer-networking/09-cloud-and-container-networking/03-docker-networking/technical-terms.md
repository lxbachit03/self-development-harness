# Technical terms — Docker networking

Bảng này chỉ giải thích thuật ngữ được dùng trong chương. Đây là mô phỏng, không phải cấu hình triển khai.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

| Technical term | Giải thích | Nguồn |
| :-- | :-- | :-- |
| **Container network namespace** | Không gian network riêng của container, gồm interface, IP, route và DNS view. | [Tài liệu chính thức](https://docs.docker.com/engine/network/) |
| **Bridge network** | Mạng phần mềm nối các container cùng network và cô lập với network khác. | [Tài liệu chính thức](https://docs.docker.com/engine/network/drivers/bridge/) |
| **User-defined bridge** | Bridge do người dùng tạo, hỗ trợ DNS resolution giữa container bằng tên. | [Tài liệu chính thức](https://docs.docker.com/engine/network/drivers/bridge/) |
| **Port publishing** | Cơ chế map port trên host tới port của container bằng `-p` hoặc `--publish`. | [Tài liệu chính thức](https://docs.docker.com/engine/network/port-publishing) |
| **NAT/PAT** | Cơ chế Docker dùng để chuyển đổi địa chỉ và port khi publish hoặc cho container đi ra ngoài. | [Tài liệu chính thức](https://docs.docker.com/engine/network/port-publishing) |
| **Host network** | Chế độ container chia sẻ network namespace của host và không có IP riêng. | [Tài liệu chính thức](https://docs.docker.com/engine/network/drivers/host/) |
| **Overlay network** | Network nối nhiều Docker daemons để workload trên nhiều host giao tiếp. | [Tài liệu chính thức](https://docs.docker.com/engine/network/drivers) |
| **Internal network** | Mạng dành cho giao tiếp nội bộ giữa container, không cần external access. | [Tài liệu chính thức](https://docs.docker.com/engine/network/) |
