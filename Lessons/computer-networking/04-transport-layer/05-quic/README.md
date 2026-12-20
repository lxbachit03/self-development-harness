# QUIC

[Mở bài tương tác](quic.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Giải thích được QUIC dùng UDP làm nền, cung cấp streams, flow control, connection
ID và handshake dựa trên TLS; hiểu vì sao một connection có thể tồn tại khi đường
đi IP thay đổi.

## Nguồn và phạm vi

Nguồn chính là [RFC 9000 — QUIC Transport](https://www.rfc-editor.org/rfc/rfc9000.html)
và [RFC 9001 — Using TLS to Secure QUIC](https://www.rfc-editor.org/rfc/rfc9001.html),
đọc ngày 20-12-2026. Bài giới thiệu cơ chế transport, không thay thế bài HTTP/3
hoặc hướng dẫn triển khai thư viện QUIC.

## Ý chính

- QUIC chạy trên UDP nhưng tự cung cấp streams, reliability, congestion control và flow control.
- Một connection có nhiều stream độc lập; mất dữ liệu trên một stream không bắt buộc chặn stream khác.
- TLS handshake cung cấp khóa và bảo vệ packet trực tiếp trong QUIC.
- Connection ID tách identity của connection khỏi địa chỉ IP/port hiện tại, hỗ trợ migration.

## Thực hành 45 phút

Vẽ một QUIC connection có ba stream, một handshake TLS và một lần đổi mạng từ
Wi-Fi sang 4G. Đánh dấu phần nào thuộc connection ID, phần nào thuộc stream,
và điều gì xảy ra khi một stream mất packet.

## Hoàn tất khi

Bạn phân biệt được UDP với dịch vụ QUIC, connection với stream, và giải thích
được vai trò của TLS handshake và connection ID.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary nhóm](../technical-terms.md).

[Nhóm chủ đề](../README.md)
