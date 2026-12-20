# Chương — CDN

## Mục tiêu

Giải thích được CDN phân phối nội dung gần người dùng như thế nào, phân biệt `edge` với `origin`, và mô tả được cache hit, cache miss và revalidation.

## Nguồn và phạm vi

Nguồn chính là Cloudflare Learning Center, [What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/), đọc ngày 20-12-2026. Phần cache HTTP dùng [HTTP caching của MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching), đọc ngày 20-12-2026. Chương giải thích mô hình và trade-off. Nó không đưa ra cấu hình cache cho dữ liệu production.

## Ý chính

- CDN là một nhóm server phân tán theo địa lý, lưu bản sao nội dung gần end user để giảm quãng đường truyền và latency.
- `Origin server` giữ nguồn nội dung. `Edge server` trong CDN có thể phục vụ bản sao đã cache mà không cần gọi origin cho mỗi request.
- Cache hit xảy ra khi edge có response còn dùng được. Khi cache miss hoặc response stale, edge có thể cần lấy hoặc kiểm tra lại nội dung với origin.
- Cache giúp giảm request và bandwidth mà origin phải xử lý, nhưng nội dung cá nhân hóa cần chính sách cache cẩn thận.
- CDN có thể cải thiện hiệu năng, availability và một số lớp bảo vệ. CDN không thay thế origin, ứng dụng hoặc chính sách bảo mật.

## Hãy tự nhớ

Một file JavaScript được nhiều người ở các thành phố khác nhau tải. Hãy mô tả request đầu tiên ở một edge, request sau ở cùng edge, và điều gì xảy ra sau khi file ở origin được cập nhật.

## Thực hành 45 phút

Vẽ hai luồng `client → origin` và `client → edge → origin`. Đánh dấu cache hit, cache miss, response stale, `max-age` và một lần revalidation. Ghi một ví dụ nội dung nên cache dài và một ví dụ cần tránh cache chung.

## Hoàn tất khi

Bạn phân biệt được edge với origin, mô tả được hit/miss/revalidation, và giải thích được vì sao CDN giảm tải origin mà vẫn cần chính sách freshness.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary nhóm](../technical-terms.md): CDN, edge server, origin server, cache hit, cache miss, stale response, revalidation, `max-age`, bandwidth, latency.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)

[Bài tương tác](cdn.html) · [Dữ liệu bài học](lesson-data.json)
