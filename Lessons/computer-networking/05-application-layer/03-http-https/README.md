# Chương 13 — HTTP/HTTPS: request, response và TLS

[Mở bài tương tác](03-http-https.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Đọc được URI và các phần chính của HTTP request/response; phân biệt HTTP với HTTPS, rồi xác định TLS đang bảo vệ đoạn nào giữa browser và web server.

## Nguồn và phạm vi

Nguồn chính: CNP3, [The HyperText Transfer Protocol](https://beta.computer-networking.info/syllabus/default/protocols/http.html), bản trực tuyến ấn bản thứ ba, đọc ngày 18-12-2026; Cloudflare Learning Center, [What is HTTPS?](https://www.cloudflare.com/learning/ssl/what-is-https/), đọc ngày 18-12-2026. Chương này tập trung vào cấu trúc request/response và lớp bảo vệ TLS; không đi sâu vào mọi HTTP version hoặc TLS handshake field.

## Ý chính

- Web dùng URI để nhận diện tài nguyên, HTML để mô tả tài liệu và HTTP để client lấy tài liệu từ server. Scheme như `http` hoặc `https` gợi ý cách client truy xuất tài nguyên. [The HyperText Transfer Protocol](https://beta.computer-networking.info/syllabus/default/protocols/http.html)
- HTTP request có method, URI, phiên bản HTTP, headers và có thể có body; HTTP response có status line, headers và body nếu server trả tài liệu. [The HyperText Transfer Protocol](https://beta.computer-networking.info/syllabus/default/protocols/http.html)
- `200 OK` cho biết request đã được xử lý thành công trong ví dụ của nguồn; `404 Not Found` cho biết tài nguyên được yêu cầu không tồn tại trên server. Đây là kết quả HTTP, khác với việc TLS có thiết lập được kết nối an toàn hay không. [The HyperText Transfer Protocol](https://beta.computer-networking.info/syllabus/default/protocols/http.html)
- HTTPS là HTTP được truyền qua kết nối TLS. TLS mã hóa dữ liệu giữa browser và web server; do đó bên trung gian có thể chuyển packet nhưng không đọc trực tiếp nội dung đã mã hóa. [What is HTTPS?](https://www.cloudflare.com/learning/ssl/what-is-https/)
- Một trang HTTPS vẫn có thể trả lỗi HTTP như `404`: TLS bảo vệ kênh truyền, còn HTTP cho biết yêu cầu cụ thể đã được xử lý ra sao. [The HyperText Transfer Protocol](https://beta.computer-networking.info/syllabus/default/protocols/http.html) · [What is HTTPS?](https://www.cloudflare.com/learning/ssl/what-is-https/)

## Hãy tự nhớ

Browser mở `https://www.example.net/news?id=42` và nhận `404 Not Found`. URI đang nhận diện tài nguyên nào, phần nào cho biết lỗi, và vì sao lỗi đó không chứng minh TLS đã thất bại?

## Thực hành 45 phút

Tách `https://www.example.net/news?id=42` thành scheme, authority, path và query. Vẽ browser ↔ web server: ghi request gồm method, URI và headers; ghi response gồm status line, headers và body; khoanh đường truyền được TLS mã hóa. Viết thêm hai kết quả có thể nhận, `200 OK` và `404 Not Found`, rồi giải thích mỗi kết quả thuộc phần nào.

## Hoàn tất khi

Bạn phân tích được URI mẫu, kể đúng các phần của HTTP request và response, và phân biệt được lỗi HTTP với lỗi khi thiết lập kết nối TLS.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): URI, HTTP request, HTTP response, HTTP header, HTTP status code, HTTPS, TLS.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
