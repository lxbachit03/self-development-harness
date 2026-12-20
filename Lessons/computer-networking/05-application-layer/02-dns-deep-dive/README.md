# DNS deep dive — resolver, delegation và cache

[Mở bài tương tác](dns-deep-dive.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Lần theo một truy vấn DNS từ ứng dụng tới resolver, phân biệt dữ liệu authoritative với dữ liệu cache, và giải thích vì sao TTL cùng negative caching ảnh hưởng tới việc đổi hạ tầng.

## Nguồn và phạm vi

- [RFC 1034 — Domain Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034.html), đọc ngày 20-12-2026.
- [RFC 1035 — Domain Implementation and Specification](https://www.rfc-editor.org/rfc/rfc1035.html), đọc ngày 20-12-2026.
- [RFC 2308 — Negative Caching of DNS Queries](https://www.rfc-editor.org/rfc/rfc2308.html), đọc ngày 20-12-2026.

## Luồng học

1. Resolver nhận câu hỏi từ ứng dụng và có thể trả lời bằng cache.
2. Nếu chưa có dữ liệu phù hợp, resolver hỏi các name server theo cây DNS.
3. Name server authoritative trả lời từ zone của mình, còn referral đưa resolver tới nơi gần dữ liệu hơn.
4. TTL quyết định thời gian dữ liệu được giữ trong cache. Negative caching lưu cả bằng chứng rằng tên hoặc RRset không tồn tại trong một thời gian.

## Hãy tự nhớ

Một record A vừa đổi sang địa chỉ mới nhưng một số client vẫn nhận địa chỉ cũ. Hãy giải thích vai trò của resolver, authoritative server và TTL trước khi kết luận DNS bị lỗi.

## Thực hành 45 phút

Vẽ hai lần truy vấn cho cùng một tên, lần đầu cache miss và lần sau cache hit. Thêm nhánh NXDOMAIN và ghi rõ dữ liệu nào có thể được cache.

## Hoàn tất khi

Bạn phân biệt được recursive resolver với authoritative name server, mô tả được delegation và giải thích được vì sao thay đổi DNS không xuất hiện đồng thời ở mọi client.

## Technical terms

Tra [technical-terms.md](technical-terms.md), [thuật ngữ nhóm](../technical-terms.md) và [glossary toàn khóa](../../technical-terms.md).

[Quay lại nhóm](../README.md)

## Ví dụ đối chiếu

Một tên web có bản ghi A mới nhưng AAAA vẫn trỏ về máy chủ cũ. Vì sao hai máy có thể nhận hai phiên bản trang khác nhau ngay cả khi đều vừa tra cứu? Hãy đối chiếu cả loại bản ghi và TTL.

- **A record** — Gắn tên với địa chỉ IPv4. [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html)
- **AAAA record** — Gắn tên với địa chỉ IPv6. [RFC 3596](https://www.rfc-editor.org/rfc/rfc3596.html)
- **CNAME record** — Chỉ ra tên chính mà một bí danh trỏ tới. [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html)
- **NS record** — Chỉ ra tên máy chủ DNS có thẩm quyền cho miền. [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html)
- **MX record** — Chỉ ra máy chủ nhận thư của miền và mức ưu tiên. Số nhỏ được ưu tiên hơn. [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html)
