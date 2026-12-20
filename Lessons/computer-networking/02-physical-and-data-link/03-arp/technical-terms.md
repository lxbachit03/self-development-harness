# Technical terms — ARP

[Quay lại nhóm](../README.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| :-- | :-- | :-- |
| **ARP (Address Resolution Protocol)** | Giao thức tìm Ethernet address tương ứng với protocol address trên Ethernet. | [RFC 826](https://www.rfc-editor.org/info/rfc826/) |
| **Protocol address** | Địa chỉ của giao thức lớp mạng được ARP đem đi ánh xạ, thường là IPv4 address. | [RFC 826](https://www.rfc-editor.org/info/rfc826/) |
| **ARP request** | Thông điệp hỏi trong LAN xem interface nào sở hữu protocol address cần tìm. | [RFC 826](https://www.rfc-editor.org/info/rfc826/) |
| **ARP reply** | Thông điệp trả lời chứa protocol address và Ethernet address tương ứng. | [RFC 826](https://www.rfc-editor.org/info/rfc826/) |
| **ARP cache** | Bảng tạm lưu mapping protocol address với Ethernet address để tránh hỏi lại mọi packet. | [RFC 826](https://www.rfc-editor.org/info/rfc826/) |
| **Address conflict** | Tình huống hai host cùng dùng một IPv4 address trên cùng liên kết, làm mapping không rõ ràng. | [RFC 5227](https://www.rfc-editor.org/info/rfc5227/) |
