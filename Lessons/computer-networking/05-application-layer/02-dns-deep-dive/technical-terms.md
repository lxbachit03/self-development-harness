# Technical terms — DNS deep dive

[Thuật ngữ nhóm](../technical-terms.md) · [glossary toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **Resolver** | Thành phần nhận câu hỏi từ ứng dụng, gửi các truy vấn cần thiết tới name server và trả lời ứng dụng. | [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.html) |
| **Recursive resolver** | Resolver thực hiện chuỗi truy vấn thay cho client cho tới khi có câu trả lời hoặc lỗi. | [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.html) |
| **Authoritative name server** | Name server có dữ liệu chính thức cho một zone và trả lời dựa trên dữ liệu của zone đó. | [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.html) |
| **Zone** | Phần của cây namespace được phân phối cho một hoặc nhiều name server quản lý. | [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.html) |
| **Delegation** | Cơ chế đưa resolver từ một zone tới name server chịu trách nhiệm cho zone con. | [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.html) |
| **Resource record (RR)** | Bản ghi gắn tên với loại dữ liệu và giá trị, chẳng hạn địa chỉ host. | [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html) |
| **DNS TTL (time to live)** | Thời gian mà dữ liệu DNS được phép tồn tại trong cache trước khi cần xác nhận lại. | [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html) |
| **NXDOMAIN** | Mã phản hồi cho biết tên miền được hỏi không tồn tại trong namespace. | [RFC 2308](https://www.rfc-editor.org/rfc/rfc2308.html) |
| **Negative caching** | Lưu kiến thức rằng domain name hoặc RRset không tồn tại để giảm truy vấn lặp lại. | [RFC 2308](https://www.rfc-editor.org/rfc/rfc2308.html) |
| **A record** | Gắn tên với địa chỉ IPv4. | [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html) |
| **AAAA record** | Gắn tên với địa chỉ IPv6. | [RFC 3596](https://www.rfc-editor.org/rfc/rfc3596.html) |
| **CNAME record** | Chỉ ra tên chính mà một bí danh trỏ tới. | [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html) |
| **NS record** | Chỉ ra tên máy chủ DNS có thẩm quyền cho miền. | [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html) |
| **MX record** | Chỉ ra máy chủ nhận thư của miền và mức ưu tiên. Số nhỏ được ưu tiên hơn. | [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html) |
