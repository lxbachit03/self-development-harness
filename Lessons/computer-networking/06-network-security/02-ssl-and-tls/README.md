# TLS — bảo vệ kết nối ứng dụng

[Mở bài tương tác](02-ssl-and-tls.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Giải thích được TLS 1.3 bảo vệ confidentiality, integrity và chống giả mạo thông điệp như thế nào; phân biệt handshake với dữ liệu ứng dụng và hiểu SSL là tên lịch sử, không phải giao thức nên triển khai mới.

## Nguồn và phạm vi

Nguồn chính là [RFC 9846 — TLS 1.3](https://datatracker.ietf.org/doc/html/rfc9846.html), bản cập nhật thay thế RFC 8446, đọc ngày 20-12-2026. Chương tập trung vào protocol overview, handshake, key establishment và giới hạn 0-RTT; không hướng dẫn chọn cipher suite cho production.

## Ý chính

- TLS cho phép client/server trao đổi qua Internet với mục tiêu chống eavesdropping, tampering và message forgery.
- Handshake thương lượng phiên bản, tham số và cryptographic context trước khi truyền application data.
- TLS 1.3 dùng key share hoặc PSK để thiết lập khóa; certificate và CertificateVerify hỗ trợ xác thực server trong profile phù hợp.
- 0-RTT giảm độ trễ nhưng dữ liệu sớm có rủi ro replay, nên không phù hợp với mọi request có side effect.

## Hãy tự nhớ

Browser truy cập HTTPS. Hãy tách ClientHello/ServerHello, xác thực certificate, thiết lập traffic keys và application data. Nêu vì sao mã hóa không thay thế việc kiểm tra hostname.

## Thực hành 45 phút

Vẽ handshake TLS 1.3 ở mức message và đánh dấu thời điểm hai bên có shared key. Thêm nhánh 0-RTT và một request ghi dữ liệu để phân tích replay.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary nhóm](../technical-terms.md): TLS, handshake, endpoint, key share, certificate, CertificateVerify, application data, 0-RTT.
