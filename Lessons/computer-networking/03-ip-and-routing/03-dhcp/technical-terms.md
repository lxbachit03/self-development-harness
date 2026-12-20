# Technical terms — DHCP

[Quay lại nhóm](../README.md) · [Technical terms toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| :-- | :-- | :-- |
| **DHCP (Dynamic Host Configuration Protocol)** | Framework truyền tham số cấu hình và cấp network address cho host. | [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) |
| **DHCP client** | Host yêu cầu initialization parameters và network address từ DHCP server. | [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) |
| **DHCP server** | Host cấp address và gửi configuration parameters cho client. | [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) |
| **DHCPDISCOVER** | Message client dùng để tìm DHCP server. | [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) |
| **DHCPOFFER** | Message server dùng để đề nghị address và parameters. | [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) |
| **DHCPREQUEST** | Message client dùng để yêu cầu một offer hoặc gia hạn lease. | [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) |
| **DHCPACK** | Message server xác nhận configuration và lease cho client. | [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) |
| **Lease** | Khoảng thời gian client được phép dùng network address được cấp. | [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) |
| **DHCP relay agent** | Agent chuyển DHCP message giữa client network và server network. | [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) |
| **DHCP option** | Tham số cấu hình như subnet mask, router hoặc domain name server. | [RFC 2132](https://www.rfc-editor.org/rfc/rfc2132.html) |
