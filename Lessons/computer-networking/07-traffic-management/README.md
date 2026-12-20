# Điều phối lưu lượng

[Toàn khóa](../README.md) · [Thuật ngữ nhóm](technical-terms.md)

So sánh đường đi khi cache hit và cache miss, chỉ ra bên chọn máy chủ đích.

- [Proxy và Reverse Proxy](01-proxy-reverse-proxy/README.md) · [Bài tương tác](01-proxy-reverse-proxy/01-proxy-reverse-proxy.html)
- [Load Balancing](02-load-balancing/README.md) · [Bài tương tác](02-load-balancing/load-balancing.html)
- [CDN](03-cdn/README.md) · [Bài tương tác](03-cdn/cdn.html)
- [Cloudflare: DNS, CDN và reverse proxy](04-cloudflare/README.md) · [Bài tương tác](04-cloudflare/04-cloudflare.html)

## Tình huống tự kiểm tra

Đường vào gồm CDN, reverse proxy và hai backend. Vẽ hai yêu cầu giống nhau khi cache đang trống và khi đã có bản hợp lệ. Nếu chỉ backend B chậm, bạn cần đối chiếu những bản ghi nào để nhận ra?
