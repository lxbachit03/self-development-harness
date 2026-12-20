# PKI và certificates

[Mở bài tương tác](03-pki-and-certificates.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Mô hình hóa được Public Key Infrastructure (PKI), certificate chain, trust anchor, certification path và revocation; biết certificate xác nhận binding nào và validation cần kiểm tra gì.

## Nguồn và phạm vi

Nguồn chính là [RFC 5280 — Internet X.509 PKI Certificate and CRL Profile](https://datatracker.ietf.org/doc/html/rfc5280.html), đọc ngày 20-12-2026. Chương tập trung vào X.509 v3 certificate, trust path và CRL; không hướng dẫn dựng CA thật hoặc phát hành certificate production.

## Ý chính

- X.509 certificate gắn public key với subject bằng chữ ký của issuer.
- Certification path đi từ trust anchor qua intermediate CA tới end-entity certificate.
- Validation kiểm tra chữ ký, validity, name constraints và mục đích sử dụng theo policy.
- CRL là cơ chế công bố certificate bị revoke; revoke và hết hạn là hai trạng thái khác nhau.

## Hãy tự nhớ

Browser nhận leaf certificate cùng intermediate. Hãy lần theo path tới root trust anchor, chỉ ra bước kiểm tra chữ ký và validity, rồi giải thích vì sao certificate hợp lệ về chữ ký vẫn có thể bị từ chối.

## Thực hành 45 phút

Vẽ chain `root CA → intermediate CA → server certificate`, đánh dấu ai ký ai, trust anchor nằm ở đâu và CRL kiểm soát trạng thái nào.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary nhóm](../technical-terms.md): PKI, X.509 certificate, CA, trust anchor, certification path, CRL, revocation, validity.
