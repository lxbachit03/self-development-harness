# SSH — remote access, authentication và các kênh

[Mở bài tương tác](01-ssh.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Phân biệt được SSH transport, user authentication và connection protocol; giải thích vì sao nhiều kênh có thể chạy trong một tunnel mã hóa và khi nào port forwarding làm thay đổi đường đi của TCP.

## Nguồn và phạm vi

Nguồn chính là [RFC 4251 — SSH Architecture](https://datatracker.ietf.org/doc/html/rfc4251.html), [RFC 4252 — SSH Authentication](https://datatracker.ietf.org/doc/html/rfc4252.html) và [RFC 4254 — SSH Connection](https://datatracker.ietf.org/doc/html/rfc4254.html), đọc ngày 20-12-2026. Chương tập trung vào mô hình giao thức và trust boundary, không hướng dẫn cấu hình server hoặc quản lý khóa thật.

## Ý chính

- SSH gồm transport bảo vệ server authentication, confidentiality và integrity, user authentication xác minh client, rồi connection protocol ghép nhiều channel.
- RFC 4252 mô tả các phương thức public key, password và host-based authentication chạy trên transport đã bảo vệ.
- RFC 4254 hỗ trợ interactive session, chạy lệnh từ xa và TCP/IP port forwarding trong một encrypted tunnel.
- Host key verification là ranh giới quan trọng. Mã hóa không tự chứng minh bạn đang kết nối đúng server.

## Hãy tự nhớ

Bạn cần chạy lệnh trên server và truy cập một database nội bộ qua laptop. Hãy vẽ SSH transport, bước user authentication, channel shell và channel port forwarding. Đánh dấu dữ liệu nào đi qua tunnel và điều gì xảy ra nếu host key chưa được kiểm tra.

## Thực hành 45 phút

Vẽ sequence gồm client, server, transport, user authentication và connection channels. Viết hai câu phân biệt SSH tunnel với VPN.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary nhóm](../technical-terms.md): SSH, host key, public key authentication, channel, port forwarding, tunnel.
