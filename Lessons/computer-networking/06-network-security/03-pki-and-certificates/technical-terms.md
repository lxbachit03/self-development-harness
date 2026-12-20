# Technical terms — PKI và certificates

[Glossary nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

| Term | Giải thích trong chương | Nguồn |
| :-- | :-- | :-- |
| **PKI (Public Key Infrastructure)** | Mô hình và thành phần dùng để quản lý certificate, public key, trust và revocation. | [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280.html) |
| **X.509 certificate** | Cấu trúc chứng nhận public key gắn với subject và được issuer ký. | [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280.html) |
| **CA (Certification Authority)** | Thực thể phát hành và ký certificate cho subject hoặc CA khác. | [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280.html) |
| **Trust anchor** | Điểm tin cậy gốc mà verifier dùng để bắt đầu validation path. | [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280.html) |
| **Certification path** | Chuỗi certificate từ trust anchor qua CA trung gian tới target certificate. | [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280.html) |
| **CRL (Certificate Revocation List)** | Danh sách certificate đã bị revoke được issuer công bố. | [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280.html) |
| **Revocation** | Trạng thái certificate bị thu hồi trước khi hết validity vì policy hoặc sự cố. | [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280.html) |
| **Validity** | Khoảng thời gian certificate được phép được xem là hợp lệ. | [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280.html) |
