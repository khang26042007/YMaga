# Mô tả kỹ thuật Backend API

---
## 1. Mục tiêu:
- Xây dựng hệ thống backend vận hành cho website tạp chí điện tử tổng hợp.
- Mô tả chi tiết luồng vận hành cho phía frontend, bao gồm:
    - Phương thức request
    - Đầu vào request
    - Ví dụ kết quả trả về dạng JSON

---
## 2. Danh sách API endpoint
Bấm vào từng Route để xem chi tiết.
### Giao diện người đọc:

| Route | Method | Mô tả |
|:------|:-------|:------|
|[`/home/featured`](docs/main_ui.md#bài-viết-nổi-bật)|`GET`|Hiển thị bài viết nổi bật trên trang chủ|
|[`/home/latest`](docs/main_ui.md#bài-viết-mới-nhất)|`GET`|Hiển thị bài viết mới nhất trên trang chủ|
|`/home/for-you`|`GET`|Hiển thị bài viết được gợi ý trên trang chủ <br> *(phát triển ở giai đoạn sau)*|
|[`/search/query`](docs/main_ui.md#tìm-kiếm)|`GET`|Nhận từ khoá từ người dùng, trả về kết quả tìm kiếm|
|`/search/hot-keyword`|`GET`|Hiển thị danh sách từ khoá hot *(phát triển ở giai đoạn sau)*|
|[`/topic/{id}`](docs/main_ui.md#topic)|`GET`|Hiển thị nội dung trang Topic|
|[`/topic/{id}/posts`](docs/main_ui.md#dach-sách-bài-viết-trong-topic)|`GET`|Danh sách bài viết trong Topic|
|[`/topic/{id}/favorite`](docs/main_ui.md#trạng-thái-ưa-thích-topic)|`GET`|Hiển thị trạng thái ưa thích của Topic|
|[`/topic/{id}/update-favorite`](docs/main_ui.md#cập-nhật-trạng-thái-ưa-thích-topic)|`POST`|Đánh dấu ưa thích/bỏ ưa thích Topic|
|[`/topic/{id}/comments`](docs/main_ui.md#hiển-thị-bình-luận-trong-topic)|`GET`|Hiển thị danh sách bình luận trên Topic|
|[`/topic/{id}/comment`](docs/main_ui.md#đăng-tải-bình-luận-lên-topic)|`POST`|Đăng tải bình luận lên Topic|
|[`/topic/{id}/comment`](docs/main_ui.md#đăng-tải-bình-luận-lên-bài-viết)|`PUT`|Chỉnh sửa bình luận trên Topic|
|[`/topic/{id}/comment`](docs/main_ui.md#chỉnh-sửa-bình-luận-topic)|`DELETE`|Xoá bình luận khỏi Topic|
|[`/topic/report-comment`](docs/main_ui.md#báo-cáo-bình-luận-topic)|`POST`|Báo cáo bình luận trên topic|
|[`/post/{id}`](docs/main_ui.md#bài-viết)|`GET`|Hiển thị nội dung trang bài viết|
|`/post/{id}/related`|`GET`|Hiển thị bài viết liên quan <br>*(phát triển ở giai đoạn sau)*|
|[`/post/{id}/favorite`](docs/main_ui.md#trạng-thái-ưa-thích-bài-viết)|`GET`|Hiển thị trạng thái ưa thích của bài viết|
|[`/post/{id}/update-favorite`](docs/main_ui.md#cập-nhật-trạng-thái-ưa-thích-bài-viết)|`POST`|Đánh dấu ưa thích/bỏ ưa thích bài viết|
|[`/post/{id}/comments`](docs/main_ui.md#hiển-thị-bình-luận-trong-bài-viết)|`GET`|Hiển thị danh sách bình luận trên bài viết|
|[`/post/{id}/comment`](docs/main_ui.md#đăng-tải-bình-luận-lên-bài-viết)|`POST`|Đăng tải bình luận lên bài viết|
|[`/post/{id}/comment`](docs/main_ui.md#chỉnh-sửa-bình-luận-bài-viết)|`PUT`|Chỉnh sửa bình luận trên bài viết|
|[`/post/{id}/comment`](docs/main_ui.md#xoá-bình-luận-khỏi-bài-viết)|`DELETE`|Xoá bình luận khỏi bài viết|
|[`/post/report-comment`](docs/main_ui.md#báo-cáo-bình-luận-bài-viết)|`POST`|Báo cáo bình luận trên bài viết|
|[`/file-upload`](docs/main_ui.md#upload-file)|`POST`|Gửi ảnh lên máy chủ, trả về URL của ảnh trên Supabase Storage|
|[`/user/login`](docs/main_ui.md#đăng-nhập)|`POST`|Đăng nhập tài khoản|
|[`/user/register`](docs/main_ui.md#đăng-ký)|`POST`|Đăng ký tài khoản|
|[`/user/verify`](docs/main_ui.md#xác-thực-phiên-đăng-nhập)|`GET`|Lưu và xác thực phiên đăng nhập của người dùng|
|[`/user/liked-topics`](docs/main_ui.md#danh-sách-topic-ưa-thích)|`GET`|Hiển thị danh sách Topic ưa thích|
|[`/user/liked-posts`](docs/main_ui.md#danh-sách-bài-viết-ưa-thích)|`GET`|Hiển thị danh sách bài viết ưa thích|
|[`/user/edit`](docs/main_ui.md#thay-đổi-thông-tin-tài-khoản)|`POST`|Thay đổi thông tin tài khoản|
|[`/user/password-change`](docs/main_ui.md#đổi-mật-khẩu)|`POST`|Đổi mật khẩu tài khoản|

### Giao diện quản lý cho admin:

| Route | Method | Mô tả |
|:------|:-------|:------|
|[`/admin/login`](docs/admin_ui.md#đăng-nhập-vào-admin)|`POST`|Đăng nhập tài khoản admin|
|[`/admin/topics`](docs/admin_ui.md#danh-sách-topic)|`GET`|Danh sách các topic|
|[`/admin/topic`](docs/admin_ui.md#tạo-topic-mới)|`POST`|Tạo topic mới|
|[`/admin/topic/{id}`](docs/admin_ui.md#chi-tiết-topic)|`GET`|Chi tiết topic|
|[`/admin/topic/{id}`](docs/admin_ui.md#xoá-topic)|`DELETE`|Xoá topic và các bài viết trong topic|
|[`/admin/topic/{id}`](docs/admin_ui.md#chỉnh-sửa-topic)|`PUT`|Chỉnh sửa thông tin topic|
|[`/admin/topic/{id}/posts`](docs/admin_ui.md#chỉnh-sửa-topic)|`GET`|Danh sách bài viết trong topic|
|[`/admin/topic/{id}/add-link`](docs/admin_ui.md#thêm-liên-kết-trong-topic)|`POST`|Thêm liên kết trong topic|
|[`/admin/topic-link/{link-id}`](docs/admin_ui.md#chỉnh-sửa-liên-kết-trong-topic)|`PUT`|Chỉnh sửa liên kết trong topic|
|[`/admin/topic-link/{link-id}`](docs/admin_ui.md#xoá-liên-kết-trong-topic)|`DELETE`|Xoá liên kết trong topic|
|[`/admin/topic-comment/{cmt-id}`](docs/admin_ui.md#thay-đổi-trạng-thái-bình-luận-topic)|`PUT`|Thay đổi trạng thái bình luận trong topic|
|[`/admin/posts`](docs/admin_ui.md#danh-sách-bài-viết)|`GET`|Danh sách các bài viết|
|[`/admin/post`](docs/admin_ui.md#tạo-bài-viết-mới)|`POST`|Tạo bài viết mới|
|[`/admin/post/{id}`](docs/admin_ui.md#chi-tiết-bài-viết)|`GET`|Chi tiết bài viết|
|[`/admin/post/{id}`](docs/admin_ui.md#xoá-bài-viết)|`DELETE`|Xoá bài viết|
|[`/admin/post/{id}`](docs/admin_ui.md#chỉnh-sửa-bài-viết)|`PUT`|Chỉnh sửa bài viết|
|[`/admin/search/topics`](docs/admin_ui.md#tìm-kiếm-topic)|`GET`|Tìm kiếm topic|
|[`/admin/search/posts`](docs/admin_ui.md#tìm-kiếm-bài-viết)|`GET`|Tìm kiếm bài viết|
|[`/admin/post-comment/{cmt-id}`](docs/admin_ui.md#thay-đổi-trạng-thái-bình-luận-bài-viết)|`PUT`|Thay đổi trạng thái bình luận trong bài viết|
|[`/admin/flagged-comments`](docs/admin_ui.md#danh-sách-bình-luận-bị-gắn-cờ)|`GET`|Danh sách bình luận bị gắn cờ|
|[`/admin/flagged-moderation`](docs/admin_ui.md#xử-lý-bình-luận)|`PUT`|Xử lý bình luận bị gắn cờ|
|[`/admin/users`](docs/admin_ui.md#danh-sách-tài-khoản-adminmod)|`GET`|Danh sách tài khoản admin/mod|
|[`/admin/user`](docs/admin_ui.md#thêm-tài-khoản-adminmod)|`POST`|Thêm tài khoản admin/mod|
|[`/admin/user`](docs/admin_ui.md#thay-đổi-quyền-tài-khoản-adminmod)|`PUT`|Thay đổi/xoá quyền admin/mod|