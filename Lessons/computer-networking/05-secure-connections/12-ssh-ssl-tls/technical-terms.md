# Technical terms — Chương 12

Bảng này giải thích các thuật ngữ được dùng trong chương 12. Phần giải thích giữ ngữ cảnh của chương và dẫn tới nguồn đã dùng trong bài. Xem [glossary toàn khóa](../../technical-terms.md) để tra cứu các thuật ngữ xuyên suốt lộ trình.

| Technical term | Giải thích trong chương | Nguồn |
| --- | --- | --- |
| **SSH (Secure Shell)** | Giao thức tạo kết nối mã hóa để đăng nhập từ xa, gửi lệnh tới máy khác và chuyển tiếp một số kết nối mạng. | [What is SSH?](https://www.cloudflare.com/learning/access-management/what-is-ssh/) · [RFC 4251](https://datatracker.ietf.org/doc/rfc4251/) |
| **SSH client** | Chương trình ở máy người dùng khởi tạo kết nối SSH tới máy chủ. | [What is SSH?](https://www.cloudflare.com/learning/access-management/what-is-ssh/) |
| **SSH server** | Máy từ xa nhận kết nối SSH; xác thực client/user rồi cung cấp shell, lệnh hoặc kênh được máy chủ cho phép. | [RFC 4251](https://datatracker.ietf.org/doc/rfc4251/) |
| **SSH tunneling (port forwarding)** | Chuyển tiếp dữ liệu của một IP/port qua kết nối SSH để tới một địa chỉ và port khác; chỉ các kết nối được chuyển tiếp đi qua tunnel. | [What is SSH?](https://www.cloudflare.com/learning/access-management/what-is-ssh/) · [RFC 4251](https://datatracker.ietf.org/doc/rfc4251/) |
| **Public key** | Khóa có thể chia sẻ để kiểm tra danh tính hoặc hỗ trợ mã hóa; trong SSH, nó được ghép với private key tương ứng. | [What is SSH?](https://www.cloudflare.com/learning/access-management/what-is-ssh/) |
| **Private key** | Khóa bí mật chỉ chủ sở hữu giữ; việc có private key tương ứng giúp chứng minh quyền kiểm soát danh tính SSH. | [What is SSH?](https://www.cloudflare.com/learning/access-management/what-is-ssh/) |
| **Authentication** | Quá trình kiểm tra danh tính của máy chủ hoặc người dùng trước khi cấp quyền dùng kết nối. | [RFC 4251](https://datatracker.ietf.org/doc/rfc4251/) · [What is SSL/TLS?](https://www.cloudflare.com/learning/ssl/what-is-ssl/) |
| **SSL (Secure Sockets Layer)** | Giao thức cũ từng bảo vệ kết nối Internet; SSL đã lỗi thời và được TLS kế nhiệm. | [What is SSL/TLS?](https://www.cloudflare.com/learning/ssl/what-is-ssl/) |
| **TLS (Transport Layer Security)** | Giao thức hiện đại dùng để tạo kết nối được mã hóa và xác thực giữa các máy tính nối mạng; TLS là bản kế tiếp SSL. | [What is SSL/TLS?](https://www.cloudflare.com/learning/ssl/what-is-ssl/) |
| **HTTPS** | Phiên bản HTTP dùng kết nối TLS để bảo vệ dữ liệu truyền giữa trình duyệt và web server. | [What is SSL/TLS?](https://www.cloudflare.com/learning/ssl/what-is-ssl/) |
