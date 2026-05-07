# Kế hoạch AI Moderation

## 1. Mục tiêu
Xây dựng hệ thống AI hỗ trợ kiểm duyệt bình luận cho website tạp chí điện tử tổng hợp.

Hệ thống cần có khả năng:
- phân tích nội dung văn bản trong bình luận
- phân tích hình ảnh đính kèm trong bình luận
- phát hiện nội dung có dấu hiệu vi phạm
- hỗ trợ đưa ra quyết định cho phép, chờ duyệt hoặc chặn nội dung

---

## 2. Đầu vào của hệ thống
Hệ thống AI moderation sẽ nhận các loại dữ liệu sau:
- Văn bản bình luận của người dùng
- Hình ảnh đính kèm trong bình luận (nếu có)

---

## 3. Moderation cho văn bản
### Đầu vào
- Nội dung comment do người dùng nhập

### Mục tiêu
Phát hiện các bình luận có nội dung:
- xúc phạm / toxic
- công kích / hate
- spam
- nội dung không phù hợp

### Đầu ra
Model văn bản sẽ trả về:
- nhãn dự đoán
- điểm tin cậy hoặc mức độ rủi ro

Ví dụ:
- an toàn
- nghi ngờ vi phạm
- vi phạm nghiêm trọng

---

## 4. Moderation cho hình ảnh
### Đầu vào
- Ảnh đính kèm trong bình luận

### Mục tiêu
Phát hiện các hình ảnh:
- không phù hợp
- nhạy cảm
- có nội dung vi phạm

### Đầu ra
Model hình ảnh sẽ trả về:
- nhãn dự đoán
- điểm tin cậy hoặc mức độ rủi ro

Ví dụ:
- safe
- unsafe

---

## 5. Chính sách ra quyết định
Kết quả từ model văn bản và model hình ảnh sẽ được đưa vào một tầng quyết định chung.

### Các mức xử lý dự kiến
- **Allow**: cho phép hiển thị ngay
- **Review**: đưa vào hàng chờ kiểm duyệt
- **Block**: chặn ngay nội dung

### Nguyên tắc chung
- Nếu nội dung an toàn → hiển thị ngay
- Nếu nội dung có dấu hiệu nghi ngờ → chuyển cho moderator/admin kiểm tra
- Nếu nội dung có mức độ vi phạm cao → chặn ngay

---

## 6. Luồng kiểm duyệt
1. Người dùng gửi bình luận
2. Hệ thống nhận comment text và ảnh đính kèm (nếu có)
3. Model văn bản phân tích phần text
4. Model hình ảnh phân tích phần ảnh
5. Tầng quyết định tổng hợp kết quả
6. Hệ thống trả ra một trong ba trạng thái:
   - Allow
   - Review
   - Block
7. Nếu bị gắn cờ hoặc chặn, nội dung sẽ xuất hiện trong giao diện quản trị để admin/mod xử lý

---

## 7. Hướng triển khai theo giai đoạn
### Giai đoạn 1
- Làm text moderation baseline trước
- Tìm hiểu text classification cho toxic comment
- Chuẩn bị dataset văn bản
- Chạy notebook baseline

### Giai đoạn 2
- Làm image moderation baseline
- Tìm hiểu image classification cho safe/unsafe
- Chuẩn bị dataset hình ảnh
- Chạy notebook baseline

### Giai đoạn 3
- Thiết kế tầng quyết định chung
- Kết hợp text score và image score
- Xây dựng logic Allow / Review / Block

### Giai đoạn 4
- Tích hợp AI moderation vào backend
- Chuẩn bị giao diện admin để xem comment bị gắn cờ
- Kiểm thử toàn bộ pipeline

---

## 8. Định hướng kỹ thuật ban đầu
### Text
- Bài toán: text classification
- Mục tiêu trước mắt: baseline phát hiện toxic comment

### Image
- Bài toán: image classification
- Mục tiêu trước mắt: phân loại safe / unsafe

### Môi trường triển khai
- Giai đoạn đầu: dùng Colab để chạy baseline
- Giai đoạn sau: tận dụng FPT AI Factory cho training/inference/deployment nếu cần

---

## 9. Trạng thái hiện tại
- Đã tạo cấu trúc thư mục dự án
- Đã tạo file README.md
- Đã tạo danh sách task ban đầu trong Google Sheet
- Đã khảo sát FPT AI Factory ở mức ban đầu
- Đang chuẩn bị chuyển sang bước nghiên cứu text moderation baseline