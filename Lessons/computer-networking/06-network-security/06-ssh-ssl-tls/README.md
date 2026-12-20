# Chương 12 — SSH và SSL/TLS: hai kiểu kết nối an toàn

[Mở bài tương tác](06-ssh-ssl-tls.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Phân biệt SSH dùng để đăng nhập và gửi lệnh tới máy từ xa với TLS dùng để bảo vệ trao đổi dữ liệu ứng dụng như HTTPS; nhận ra SSL là tiền nhiệm đã lỗi thời của TLS.

## Nguồn và phạm vi

Nguồn chính: Cloudflare Learning Center, [What is SSH?](https://www.cloudflare.com/learning/access-management/what-is-ssh/) và [What is SSL/TLS?](https://www.cloudflare.com/learning/ssl/what-is-ssl/), đọc ngày 18-12-2026; IETF, [RFC 4251 — The Secure Shell (SSH) Protocol Architecture](https://datatracker.ietf.org/doc/rfc4251/), RFC công bố tháng 01-2006, trạng thái được cập nhật ngày 20-05-2026. Chương này tập trung vào mục đích, xác thực và phạm vi của hai loại kết nối; không hướng dẫn cấu hình server hay quản lý khóa trong môi trường thật.

## Ý chính

- SSH (Secure Shell) tạo kết nối mã hóa để đăng nhập từ xa và gửi lệnh qua mạng không an toàn; các ví dụ thường gặp gồm quản trị server và truyền file. [What is SSH?](https://www.cloudflare.com/learning/access-management/what-is-ssh/) · [RFC 4251](https://datatracker.ietf.org/doc/rfc4251/)
- Kiến trúc SSH tách việc xác thực máy chủ, xác thực người dùng và các kênh kết nối chạy trong tunnel đã mã hóa. SSH có thể dùng public/private keys để xác thực hai đầu; private key phải được giữ bí mật. [RFC 4251](https://datatracker.ietf.org/doc/rfc4251/) · [What is SSH?](https://www.cloudflare.com/learning/access-management/what-is-ssh/)
- SSH tunneling (port forwarding) chuyển tiếp một số kết nối IP/port qua SSH. SSH không tự mã hóa toàn bộ lưu lượng của thiết bị như một VPN; nó bảo vệ phiên SSH và các kết nối được chuyển qua đó. [What is SSH?](https://www.cloudflare.com/learning/access-management/what-is-ssh/)
- SSL (Secure Sockets Layer) là giao thức cũ, đã lỗi thời; TLS (Transport Layer Security) là giao thức hiện đại được dùng ngày nay. Website dùng TLS thường hiển thị `https://`; HTTPS bảo vệ trao đổi giữa browser và web server. [What is SSL/TLS?](https://www.cloudflare.com/learning/ssl/what-is-ssl/)
- SSH phù hợp cho shell và các kênh remote access; TLS/HTTPS bảo vệ giao tiếp của ứng dụng web. Cả hai đều dùng mã hóa, nhưng không thay thế mục đích của nhau. [What is SSH?](https://www.cloudflare.com/learning/access-management/what-is-ssh/) · [What is SSL/TLS?](https://www.cloudflare.com/learning/ssl/what-is-ssl/)

## Hãy tự nhớ

Bạn cần chạy lệnh trên server Linux và đồng thời mở một website HTTPS. Kết nối nào dùng SSH, kết nối nào dùng TLS? Với SSH, khóa nào cần được giữ bí mật và một port forward bảo vệ phần lưu lượng nào?

## Thực hành 45 phút

Vẽ hai sơ đồ: `laptop → SSH server` cho phiên remote command và `browser → web server` cho HTTPS. Đánh dấu dữ liệu được mã hóa, cách xác thực mỗi đầu và chức năng được chuyển qua kết nối. Sau đó thêm một SSH port forward tới một port nội bộ, rồi giải thích vì sao phần còn lại của thiết bị không tự động đi qua tunnel đó như VPN.

## Hoàn tất khi

Bạn giải thích được SSH dùng cho remote login, TLS/HTTPS bảo vệ phiên ứng dụng web, SSL đã lỗi thời, và port forwarding chỉ chuyển một số kết nối qua tunnel SSH.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): SSH (Secure Shell), SSH client, SSH server, SSH tunneling (port forwarding), Public key, Private key, Authentication, SSL, TLS, HTTPS.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
