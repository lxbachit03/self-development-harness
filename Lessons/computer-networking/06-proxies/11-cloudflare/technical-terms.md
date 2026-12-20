# Technical terms — Chương 11

Bảng này giải thích các thuật ngữ được dùng trong chương 11. Phần giải thích giữ ngữ cảnh của chương và dẫn tới nguồn đã dùng trong bài. Xem [glossary toàn khóa](../../technical-terms.md) để tra cứu các thuật ngữ xuyên suốt lộ trình.

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **CDN (Content Delivery Network)** | Mạng các server phân tán theo địa lý, lưu cache nội dung gần người dùng để phân phối nhanh hơn; CDN hỗ trợ web host chứ không thay origin server. | [What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/) |
| **Anycast IP address** | Trong Cloudflare, địa chỉ được trả về cho DNS record đang Proxied để đưa yêu cầu qua một điểm trong mạng Cloudflare gần người dùng. | [Proxy status](https://developers.cloudflare.com/dns/proxy-status/) |
| **Proxy status** | Cấu hình của DNS record quyết định HTTP/HTTPS đi qua Cloudflare (Proxied) hay đi thẳng tới origin server (DNS-only). | [Proxy status](https://developers.cloudflare.com/dns/proxy-status/) |
| **DNS-only** | Trạng thái record trong đó Cloudflare trả IP thật của origin server và không chuyển tiếp HTTP/HTTPS qua mạng proxy của mình. | [Proxy status](https://developers.cloudflare.com/dns/proxy-status/) |
| **Authoritative DNS** | DNS server có thẩm quyền trả lời các truy vấn chính thức cho một domain; ở cấu hình đầy đủ, Cloudflare có thể giữ vai trò này. | [How Cloudflare DNS works](https://developers.cloudflare.com/fundamentals/concepts/how-cloudflare-works/) |
| **DNS record** | Mục dữ liệu trong DNS gắn một tên miền hoặc hostname với thông tin như địa chỉ máy chủ và trạng thái proxy. | [Proxy status](https://developers.cloudflare.com/dns/proxy-status/) |
| **HTTPS** | Phiên bản HTTP dùng kết nối TLS để bảo vệ dữ liệu truyền giữa trình duyệt và web server. | [What is SSL/TLS?](https://www.cloudflare.com/learning/ssl/what-is-ssl/) |
| **Reverse proxy** | Proxy đứng trước một hoặc nhiều web server; nhận yêu cầu từ client rồi chuyển chúng tới origin server thích hợp. | [What is a reverse proxy?](https://www.cloudflare.com/learning/cdn/glossary/reverse-proxy/) |
| **Origin server** | Máy chủ gốc lưu website hoặc ứng dụng, nhận yêu cầu được reverse proxy chuyển tới. | [What is a reverse proxy?](https://www.cloudflare.com/learning/cdn/glossary/reverse-proxy/) |
