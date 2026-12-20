# Chương 11 — Cloudflare: DNS, CDN và reverse proxy

[Mở bài tương tác](04-cloudflare.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Lần theo DNS và HTTP/HTTPS cho một website dùng Cloudflare; phân biệt record Proxied với DNS-only, và tách vai trò của Cloudflare network khỏi origin server.

## Nguồn và phạm vi

Nguồn chính: Cloudflare Fundamentals, [How Cloudflare DNS works](https://developers.cloudflare.com/fundamentals/concepts/how-cloudflare-works/), cập nhật 20-04-2026; Cloudflare DNS docs, [Proxy status](https://developers.cloudflare.com/dns/proxy-status/), cập nhật 21-04-2026; Cloudflare Learning Center, [What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/) và [What is SSL/TLS?](https://www.cloudflare.com/learning/ssl/what-is-ssl/). Đã đọc các trang ngày 18-12-2026. Chương này giới thiệu luồng web công khai; không bao quát các dịch vụ Cloudflare khác.

## Ý chính

- Trong cấu hình DNS đầy đủ mặc định, Cloudflare có thể làm authoritative DNS provider cho domain; DNS record và proxy status quyết định cách trình duyệt tìm website và đường HTTP/HTTPS đi tiếp. [How Cloudflare DNS works](https://developers.cloudflare.com/fundamentals/concepts/how-cloudflare-works/) · [Proxy status](https://developers.cloudflare.com/dns/proxy-status/)
- Với DNS record đủ điều kiện ở trạng thái Proxied và domain đang active, DNS trả về Cloudflare anycast IP thay vì origin IP; HTTP/HTTPS của record đó đi qua Cloudflare trên đường tới origin server. [How Cloudflare DNS works](https://developers.cloudflare.com/fundamentals/concepts/how-cloudflare-works/) · [Proxy status](https://developers.cloudflare.com/dns/proxy-status/)
- Với record DNS-only, DNS trả về origin IP và HTTP/HTTPS đi thẳng tới origin server; Cloudflare không xử lý lưu lượng web đó qua reverse proxy. Chỉ một số loại record như A, AAAA và CNAME có thể được proxy; MX, TXT và các dịch vụ không tương thích HTTP thường ở DNS-only. [Proxy status](https://developers.cloudflare.com/dns/proxy-status/)
- Cloudflare hoạt động như reverse proxy cho các request được proxy. CDN là mạng server phân tán lưu cache gần người dùng; CDN có thể giảm số lần origin phải trả nội dung, nhưng không thay thế việc host website ở origin. [How Cloudflare DNS works](https://developers.cloudflare.com/fundamentals/concepts/how-cloudflare-works/) · [What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/)

## Hãy tự nhớ

Một DNS query trả về Cloudflare anycast IP. Điều đó có chứng minh website đã được host trên Cloudflare không? Hãy phân biệt vai trò DNS provider, reverse proxy, CDN và origin server trước khi xem lại phần ý chính.

## Thực hành 45 phút

Vẽ hai luồng cạnh nhau. Luồng Proxied: `browser → DNS → Cloudflare anycast IP → Cloudflare reverse proxy → origin`. Luồng DNS-only: `browser → DNS → origin IP → origin`. Ghi nơi request web thực sự đi qua, địa chỉ nào được trả về và tính năng nào theo nguồn sẽ không áp dụng cho DNS-only.

## Hoàn tất khi

Bạn giải thích được khác biệt giữa Proxied và DNS-only, vẽ đúng đường tới origin trong cả hai trường hợp, và không nhầm Cloudflare network với origin server.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): CDN (Content Delivery Network), Anycast IP address, Proxy status, DNS-only, Authoritative DNS, DNS record, HTTPS, Reverse proxy, Origin server.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
