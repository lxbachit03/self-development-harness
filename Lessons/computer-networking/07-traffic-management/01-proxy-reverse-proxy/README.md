# Chương 10 — Proxy và Reverse Proxy

[Mở bài tương tác](01-proxy-reverse-proxy.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Phân biệt forward proxy đứng trước client với reverse proxy đứng trước server, rồi vẽ được hướng yêu cầu và phản hồi trong cả hai trường hợp.

## Nguồn và phạm vi

Nguồn chính: Cloudflare Learning Center, [What is a reverse proxy?](https://www.cloudflare.com/learning/cdn/glossary/reverse-proxy/) và [What is SSL/TLS?](https://www.cloudflare.com/learning/ssl/what-is-ssl/), đọc ngày 18-12-2026. Chương này dùng định nghĩa và ví dụ về forward/reverse proxy trong nguồn; không đi vào cấu hình phần mềm proxy cụ thể.

## Ý chính

- Forward proxy đứng trước nhóm client. Client gửi yêu cầu tới proxy; proxy liên lạc với website thay mặt client rồi chuyển phản hồi về. Tổ chức có thể dùng nó để áp dụng quy tắc truy cập hoặc lọc nội dung. [What is a reverse proxy?](https://www.cloudflare.com/learning/cdn/glossary/reverse-proxy/)
- Reverse proxy đứng trước một hoặc nhiều web server. Client kết nối tới reverse proxy; proxy chuyển yêu cầu tới origin server và gửi phản hồi thích hợp về client. [What is a reverse proxy?](https://www.cloudflare.com/learning/cdn/glossary/reverse-proxy/)
- Điểm phân biệt cốt lõi là proxy đứng về phía nào và đang thay mặt ai: forward proxy đại diện cho client; reverse proxy nhận lưu lượng hướng tới server. [What is a reverse proxy?](https://www.cloudflare.com/learning/cdn/glossary/reverse-proxy/)
- Reverse proxy có thể hỗ trợ caching, load balancing, che địa chỉ origin server và xử lý TLS cho các kết nối, tùy chức năng được triển khai và cấu hình. Các khả năng này không tự xuất hiện chỉ vì có một proxy bất kỳ. [What is a reverse proxy?](https://www.cloudflare.com/learning/cdn/glossary/reverse-proxy/) · [What is SSL/TLS?](https://www.cloudflare.com/learning/ssl/what-is-ssl/)
- Proxy chuyển tiếp các yêu cầu theo vai trò client/server; VPN tạo VPN tunnel giữa thiết bị và VPN server. Đây là hai cách trung gian khác nhau, dù cả hai đều có thể thay đổi đường đi mà yêu cầu sử dụng. [What is a reverse proxy?](https://www.cloudflare.com/learning/cdn/glossary/reverse-proxy/) · [What is a VPN?](https://www.cloudflare.com/learning/access-management/what-is-a-vpn/)

## Hãy tự nhớ

Một trường học muốn lọc website học sinh truy cập; một website đông người muốn chia yêu cầu đến nhiều origin server. Trường hợp nào dùng forward proxy, trường hợp nào dùng reverse proxy, và proxy đứng gần bên nào trong mỗi sơ đồ?

## Thực hành 45 phút

Vẽ hai sơ đồ cạnh nhau: `client → forward proxy → website` và `client → reverse proxy → origin server`. Thêm mũi tên phản hồi, ghi mỗi proxy thay mặt ai, rồi chọn một lợi ích từ nguồn và đánh dấu cấu hình nào cần có để đạt lợi ích đó.

## Hoàn tất khi

Bạn chỉ đúng phía client hoặc server mà từng proxy đứng trước, lần theo được yêu cầu và phản hồi, và không nhầm proxy server với origin server.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): Proxy server, Forward proxy, Reverse proxy, Origin server, Load balancing, Caching, TLS.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
