# Technical terms — Subnetting và CIDR

[Quay lại nhóm](../README.md) · [Technical terms toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| :-- | :-- | :-- |
| **CIDR (Classless Inter-domain Routing)** | Cách biểu diễn và phân bổ block địa chỉ bằng prefix length linh hoạt. | [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632.html) |
| **Prefix length** | Số bit đầu của địa chỉ dùng để nhận diện network block. | [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632.html) |
| **Network prefix** | Phần địa chỉ chung cho các host thuộc một block. | [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632.html) |
| **Host bits** | Phần còn lại của địa chỉ dành cho các host trong block. | [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632.html) |
| **Route aggregation** | Gom các block phù hợp thành ít route hơn để giảm routing table. | [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632.html) |
| **Longest-prefix match** | Chọn route có prefix dài nhất trong các route cùng khớp destination. | [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632.html) |
| **Subnet mask** | Mặt nạ chọn các bit của prefix. Với IPv4, `/26` tương ứng `255.255.255.192`. | [RFC 1878](https://www.rfc-editor.org/rfc/rfc1878.html) |
| **Broadcast address** | Địa chỉ có toàn bộ bit host bằng 1 trên subnet IPv4 thông thường. Ví dụ `192.0.2.63` cho mạng `192.0.2.0/26`. | [RFC 1878](https://www.rfc-editor.org/rfc/rfc1878.html) |
| **Default gateway** | Router được dùng làm bước tiếp theo khi tra bảng định tuyến và tuyến mặc định là tuyến phù hợp nhất. | [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html) |
