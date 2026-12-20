# JWT-based Authentication

## Mục tiêu

Vẽ được luồng phát hành và kiểm tra JWT; phân biệt chữ ký với mã hóa; biết verifier cần kiểm tra những gì và JWT ảnh hưởng ra sao tới state của hệ thống.

## Nguồn và phạm vi

- [OWASP JSON Web Token Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html), đọc ngày 19-12-2026.
- [RFC 7519 — JSON Web Token](https://www.rfc-editor.org/rfc/rfc7519.html), đọc ngày 19-12-2026.
- [RFC 8725 — JSON Web Token Best Current Practices](https://www.rfc-editor.org/rfc/rfc8725.html), đọc ngày 19-12-2026.

Phần này dạy mô hình và rủi ro thiết kế, không đưa cấu hình thư viện production hay thay thế một protocol như OAuth/OIDC.

## Ý chính

- JWT là định dạng mang claims, không phải protocol đăng nhập hoàn chỉnh. Một protocol/profile quyết định ai phát hành, ai nhận và token dùng cho mục đích nào. [OWASP JWT — Introduction](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html#introduction) · [RFC 7519 §1](https://www.rfc-editor.org/rfc/rfc7519.html#section-1)
- Với JWS, header, payload và chữ ký được tuần tự hóa thành các phần. Base64url không che nội dung; chữ ký giúp kiểm tra tính toàn vẹn/nguồn phát hành, không tạo tính bí mật. [OWASP JWT — Token Structure](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html#token-structure) · [RFC 7519 §3](https://www.rfc-editor.org/rfc/rfc7519.html#section-3)
- JWE có thể mã hóa claims, nhưng giải mã thành công không tự chứng minh ai đã phát hành token. Khi cần cả nguồn phát hành lẫn bí mật, phải dùng cấu trúc và kiểm tra đúng profile. [OWASP JWT — Using JWE](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html#using-jwe) · [RFC 7519 §5](https://www.rfc-editor.org/rfc/rfc7519.html#section-5)
- Luồng khái quát: authenticator xác minh người dùng → issuer tạo token theo mục đích → client gửi bearer token → resource server kiểm tra chữ ký bằng key tin cậy và claims cần thiết → Authorization quyết định quyền trên resource/action. [OWASP Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html#introduction) · [OWASP JWT — Claims](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html#claims)
- Verifier phải giới hạn thuật toán, ràng buộc key với issuer tin cậy và kiểm tra `iss`, `aud`, `exp`, `nbf` cùng loại token khi profile yêu cầu. Không lấy key tin cậy từ header của token. [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html) · [OWASP JWT — Issuer and audience confusion](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html#issuer-and-audience-confusion)
- JWT không làm hệ thống tự động stateless. Denylist, tra cứu session, trạng thái refresh token hoặc kiểm tra revoke tạo state phía server; token dài hạn cũng làm thu hồi quyền phức tạp hơn. [OWASP JWT — JWT revocation](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html#jwt-revocation)
- Access token và ID token có mục đích khác nhau. Không nhận một JWT chỉ vì chữ ký hợp lệ; kiểm tra issuer, audience và loại token theo mục đích endpoint. [OWASP JWT — Introduction](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html#introduction) · [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html)

## Sơ đồ luồng

```text
User → authenticator → issuer → signed JWT → client → resource server
                                             validate → Authorization
```

## Hãy tự nhớ

Một API nhận signed JWT có claim `role=admin`. Payload đọc được và chữ ký đúng. Nêu hai kiểm tra khác ngoài chữ ký trước khi API tin token, rồi giải thích vì sao chữ ký không làm claim bí mật.

## Thực hành 45 phút

Vẽ login, phát hành token, gửi token và kiểm tra token cho một ứng dụng ghi chú. Đánh dấu trust boundary, nơi đặt issuer/audience, thời hạn, key tin cậy và bước Authorization cho `GET /notes/42`. Thêm tình huống token bị lộ trước khi hết hạn; ghi cách revoke bạn chọn và phần state cần lưu.

## Hoàn tất khi

Bạn phân biệt JWT/JWS/JWE, mô tả được verifier, giải thích chữ ký khác mã hóa, và nêu được đánh đổi giữa thời hạn, revoke và state server-side.

## Technical terms

Tra [technical-terms.md](technical-terms.md): JWT, JWS, JWE, JWT claim, Issuer (`iss`), Audience (`aud`), Access Token, Token revocation.

Từ điển nhóm Authentication: [technical-terms.md](../../technical-terms.md). Từ điển toàn khóa: [technical-terms.md](../../../../technical-terms.md).

Bài tương tác sáu lăng kính và lộ trình bảy ngày: [JWT-based Authentication — bài tương tác](01-jwt-based-authentication.html), được tạo từ [lesson-data.json](lesson-data.json).

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
