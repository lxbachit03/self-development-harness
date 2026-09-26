# Practical Experience — 24/09: Lỗi Schema Worldpay Sau Khi Nhập OTP & Lo Ngại Môi Trường

> **Ngày thực hiện**: 24/09/2026  
> **Ngữ cảnh**: Báo lỗi `bodyDoesNotMatchSchema` phát sinh từ gateway Worldpay sau khi submit OTP, và hỏi đối tác liệu lỗi này có ảnh hưởng hoặc xảy ra trên môi trường Production khi bật 3DS không.

---

## 1. Báo lỗi schema sau khi nhập OTP

* ❌ **Câu gốc**:  
  > *"Please help us check this error "World Pay Error: bodyDoesNotMatchSchema" this error occur in the Sandbox after submiting OTP"*
* 🔍 **Lỗi Grammar & Điểm chưa tự nhiên**:
  * **Lỗi câu ghép thiếu liên từ (Run-on sentence)**: Ghép 2 câu hoàn chỉnh mà không có dấu câu ngăn cách. Tách thành 2 câu hoặc dùng `which occurs...` *(Chưa có bài học ➔ Đã lưu vào [lacking-knowledge.md](lacking-knowledge.md#8-lỗi-2-động-từ-chính--câu-ghép-run-on--double-verbs))*.
  * `this error occur`: Sai hòa hợp chủ vị ➔ **this error occurs** *(Tham chiếu: [Simple Present Tense](../tenses/simple-present/README.md))* hoặc quá khứ: **occurred** *(Tham chiếu: [Simple Past Tense](../tenses/simple-past/README.md))*.
  * `submiting`: Sai chính tả ➔ **submitting** (gấp đôi chữ t).
  * `after submiting OTP`: Cần mạo từ ➔ **after submitting the OTP**.
* ✅ **Gợi ý viết lại**:
  * **Option 1 (Chuẩn Bug Report - Khuyên dùng)**:  
    `"Could you please help us look into this error: 'Worldpay Error: bodyDoesNotMatchSchema'? It occurred in Sandbox right after submitting the OTP."`
  * **Option 2 (Nối câu liền mạch với which)**:  
    `"Could you please investigate the error 'Worldpay Error: bodyDoesNotMatchSchema', which occurs in Sandbox after submitting the OTP?"`
  * **Option 3 (Ngắn gọn phong cách QA trên Slack)**:  
    `"We're hitting this error in Sandbox after submitting the OTP: 'Worldpay Error: bodyDoesNotMatchSchema'. Could you please take a look?"`
* 💡 **Key Chunks**:
  * `occur after [doing something]`: xảy ra sau khi làm gì.
  * `submitting the OTP`: nhập/gửi mã OTP (chú ý 2 chữ t: submi**tt**ing).
  * `hit an error`: dính phải lỗi.

---

## 2. Hỏi xem lỗi có thể xảy ra trên Production không

* ❌ **Câu gốc**:  
  > *"We are ready to enable 3DS in Production but we just got this error. Will this happened in Production?"*
* 🔍 **Lỗi Grammar & Điểm chưa tự nhiên**:
  * `Will this happened...`: **Sai ngữ pháp cơ bản sau Modal Verb**. Sau `will` luôn là động từ nguyên mẫu không chia ➔ **Will this happen...?** *(Chưa có bài học ➔ Đã lưu vào [lacking-knowledge.md](lacking-knowledge.md#1-động-từ-khiếm-khuyết-modal-verbs-will-can-could-should-must))*.
  * Cụm từ chuyên nghiệp hơn khi hỏi về môi trường: **Could this also occur in Production?** hoặc **Is this issue specific to Sandbox...?**.
* ✅ **Gợi ý viết lại**:
  * **Option 1 (Chuẩn Dev/Release - Khuyên dùng)**:  
    `"We are ready to enable 3DS in Production, but we just encountered this error. Is this issue specific to Sandbox, or could it happen in Production as well?"`
  * **Option 2 (Ngắn gọn cho Slack)**:  
    `"We're ready to turn on 3DS in Production, but just ran into this error. Will this also affect Production?"`
  * **Option 3 (Sát bản gốc đã sửa ngữ pháp)**:  
    `"We are ready to enable 3DS in Production, but we just got this error. Will this happen in Production?"`
* 💡 **Key Chunks**:
  * `Will this happen...?`: Việc này liệu có xảy ra không? (sau will là V-bare).
  * `Is this specific to [Environment]?:` Lỗi này có phải chỉ xảy ra riêng ở môi trường [Sandbox] không?
  * `impact / affect Production`: ảnh hưởng đến môi trường Production.
