# Technical terms — NAT và PAT

[Nhóm chủ đề](../README.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **NAT (Network Address Translation)** | Cơ chế ánh xạ địa chỉ IP giữa một realm private và một realm dùng địa chỉ globally unique. | [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html) |
| **Basic NAT** | Dạng NAT chỉ dịch địa chỉ IP, thường ánh xạ một địa chỉ local sang một địa chỉ global. | [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html#section-2.1) |
| **NAPT (Network Address Port Translation)** | Dạng dịch cả địa chỉ IP và transport identifier như TCP/UDP port hoặc ICMP query ID. | [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html) |
| **PAT (Port Address Translation)** | Tên thường dùng cho NAPT khi nhiều kết nối phân biệt nhau bằng public port dùng chung một public address. | [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html) |
| **Private address** | Địa chỉ thuộc realm nội bộ, không được dùng trực tiếp như địa chỉ globally unique trên Internet. | [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html) |
| **Mapping state** | Bản ghi giữ quan hệ giữa địa chỉ/port phía private và địa chỉ/port phía public trong thời gian kết nối. | [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html#section-2) |
| **Static mapping** | Mapping được cấu hình cố định để một host hoặc service private có thể nhận kết nối inbound đã định trước. | [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html#section-2.1) |
