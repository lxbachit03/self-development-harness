# Technical terms — Routing protocols và BGP

[Nhóm chủ đề](../README.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **Static route** | Route do người quản trị cấu hình trực tiếp, không được học bằng việc trao đổi dynamic routing protocol. | [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html#section-5.2) |
| **Dynamic routing** | Cách router học và cập nhật reachability từ các thông tin được trao đổi bởi routing protocol. | [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html#section-7.1) |
| **Longest-prefix match** | Quy tắc chọn route có prefix khớp destination cụ thể nhất trong các route khả dụng. | [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632.html#section-5) |
| **Prefix** | Biểu diễn một tập destination IP bằng network prefix và độ dài prefix, như `10.2.0.0/16`. | [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632.html) |
| **Next hop** | Router hoặc interface kế tiếp mà forwarding decision chọn để chuyển packet tới destination. | [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html#section-5.2.4) |
| **Autonomous System (AS)** | Một miền quản trị có chính sách routing chung trên Internet. | [RFC 4271](https://www.rfc-editor.org/rfc/rfc4271.html#section-1) |
| **AS path** | Danh sách AS mà reachability information đã đi qua, dùng để xây graph và tránh routing loop ở cấp AS. | [RFC 4271](https://www.rfc-editor.org/rfc/rfc4271.html#section-1) |
| **BGP (Border Gateway Protocol)** | Inter-Autonomous System routing protocol trao đổi network reachability information và hỗ trợ quyết định theo policy. | [RFC 4271](https://www.rfc-editor.org/rfc/rfc4271.html) |
| **Routing policy** | Quy tắc của miền quản trị dùng để chấp nhận, ưu tiên, lọc hoặc quảng bá route. | [RFC 4271](https://www.rfc-editor.org/rfc/rfc4271.html#section-3) |
