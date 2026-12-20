# Technical terms — CDN

[Quay lại chương](README.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

| Term | Giải thích trong chương | Nguồn |
| :-- | :-- | :-- |
| **CDN (Content Delivery Network)** | Nhóm server phân tán theo địa lý, cache và phân phối nội dung gần người dùng. | [Cloudflare — What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/) |
| **Edge server** | Server ở vị trí gần end user, có thể phục vụ nội dung đã cache. | [Cloudflare — What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/) |
| **Origin server** | Server giữ hoặc tạo nội dung nguồn mà edge có thể lấy về. | [Cloudflare — What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/) |
| **Cache hit** | Request được phục vụ từ response còn dùng được trong cache. | [MDN — HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching) |
| **Cache miss** | Cache không có response phù hợp, nên request cần đi tiếp tới origin hoặc nguồn khác. | [Cloudflare — CDN performance](https://www.cloudflare.com/learning/cdn/performance/) |
| **Stale response** | Response đã quá thời gian freshness và không nên dùng lại ngay nếu chưa revalidate. | [MDN — HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching) |
| **Revalidation** | Cache hỏi origin để xác nhận response lưu trữ còn hợp lệ hay cần bản mới. | [MDN — HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching) |
| **`max-age`** | Chỉ thị trong `Cache-Control` biểu thị khoảng thời gian response có thể được coi là fresh. | [MDN — HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching) |
| **Bandwidth** | Lượng dữ liệu một đường truyền hoặc origin phải chuyển trong một khoảng thời gian. | [Cloudflare — What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/) |
| **Latency** | Thời gian chờ do khoảng cách và các bước truyền giữa client với nội dung. | [Cloudflare — What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/) |
