# Certificate Authentication / mTLS

## Mục tiêu

Vẽ được xác thực client bằng certificate trong TLS, phân biệt mTLS với TLS chỉ xác thực server, và nêu được cách OAuth mTLS gắn client certificate với access token.

## Nguồn và phạm vi

- [RFC 8446 — TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html), đọc ngày 19-12-2026.
- [RFC 8705 — OAuth 2.0 Mutual-TLS Client Authentication and Certificate-Bound Access Tokens](https://www.rfc-editor.org/rfc/rfc8705.html), đọc ngày 19-12-2026.

Phần này giải thích luồng và trust boundary. Không hướng dẫn tạo private key production, vận hành Certificate Authority, hay cấu hình cụ thể của một proxy/server.

## Ý chính

- Trong TLS server-auth thông thường, client kiểm tra certificate của server. Với TLS client authentication, server gửi `CertificateRequest`; client có thể gửi certificate và chứng minh đang giữ private key tương ứng trong handshake. [RFC 8446 §4.3.2](https://www.rfc-editor.org/rfc/rfc8446.html#section-4.3.2) · [RFC 8446 §4.4.2](https://www.rfc-editor.org/rfc/rfc8446.html#section-4.4.2)
- mTLS thường chỉ luồng mà hai phía xác thực certificate trong TLS; chính sách server quyết định certificate nào được chấp nhận và ánh xạ certificate sang client identity. [RFC 8705 §2](https://www.rfc-editor.org/rfc/rfc8705.html#section-2)
- Certificate authentication phù hợp cho service-to-service hoặc client được quản lý khi tổ chức có quy trình cấp, phân phối, xoay vòng và thu hồi certificate. Đây là điều kiện vận hành, không phải bảo đảm an toàn tự động.
- Trong OAuth mTLS, client có thể dùng certificate để xác thực với authorization server. RFC 8705 cũng định nghĩa cách bind access token với certificate để resource server kiểm tra token đi cùng client đang sở hữu private key tương ứng. Hai cơ chế này có thể được dùng độc lập. [RFC 8705 §2–3](https://www.rfc-editor.org/rfc/rfc8705.html#section-2)
- mTLS xác thực client ở tầng kết nối; nó không tự quyết định end-user được làm gì trên resource. Authorization và kiểm tra quyền ứng dụng vẫn cần thiết.
- Nếu TLS kết thúc tại load balancer hoặc reverse proxy, cần biết bên nào kiểm tra client certificate và cách truyền danh tính đã xác minh tới ứng dụng. Chỉ tin header danh tính từ proxy được cấu hình tin cậy.

## Sơ đồ luồng

```text
Client certificate + proof of private key
                 ↓ TLS handshake
Server validates chain and client policy
                 ↓
Application maps client identity → Authorization checks
```

Trong OAuth mTLS, authorization server có thể bind access token với certificate; resource server kiểm tra binding ở request dùng token.

## Hãy tự nhớ

Một API yêu cầu client certificate và nhận access token trong request. Certificate trả lời câu hỏi nào? Token trả lời câu hỏi nào? Vì sao cả hai chưa đủ để cho phép user đọc bất kỳ account nào?

## Thực hành 45 phút

Vẽ luồng service A gọi API B qua mTLS. Đánh dấu ai cấp certificate, ai kiểm tra trust chain, private key nằm ở đâu, và identity được ánh xạ ra sao. Thêm nhánh certificate hết hạn và nhánh token bị trình từ client khác. Cuối cùng, chỉ ra bước Authorization trên resource.

## Hoàn tất khi

Bạn phân biệt được server-auth TLS, client-certificate authentication và OAuth certificate-bound token; đồng thời nêu được ai quản lý certificate và đâu là bước Authorization.

## Technical terms

Tra [technical-terms.md](technical-terms.md): Certificate authentication, mTLS, X.509 certificate, CertificateRequest, certificate-bound access token.

Từ điển nhóm Authentication: [technical-terms.md](../technical-terms.md). Từ điển toàn khóa: [technical-terms.md](../../../technical-terms.md).

Bài tương tác sáu lăng kính và lộ trình bảy ngày: [Certificate Authentication / mTLS — bài tương tác](06-certificate-mtls.html), được tạo từ [lesson-data.json](lesson-data.json).
