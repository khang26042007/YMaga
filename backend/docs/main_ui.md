# API endpoint giao diện chính
#### Bài viết nổi bật
`/home/featured`
- Request method: `GET`
- Trả về dữ liệu 10 bài viết có nhiều lượt yêu thích nhất
- Ví dụ response:
##### Thành công (mã 200):

```json
{
    "status": "success",
    "data": {
        "posts": [
            {
                "id": "postid1",
                "slug": "/duong-dan-den-bai-viet-1",
                "title": "Tiêu đề bài viết 1",
                "subtitle": "Tóm tắt bài viết 1",
                "cover": "http://example.com/img/cover1.jpg",
                "timestamp": "2026-04-12T00:00:00+07:00"
            }, 
            {
                "id": "postid2",
                "slug": "/duong-dan-den-bai-viet-2",
                "title": "Tiêu đề bài viết 2",
                "subtitle": "Tóm tắt bài viết 2",
                "cover": "http://example.com/img/cover2.jpg",
                "timestamp": "2026-04-13T00:00:00+07:00"
            }
        ]
    }
}
```
##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Bài viết mới nhất
`/home/latest`
- Request method: `GET`
- Trả về dữ liệu 20 bài viết mới nhất
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "posts": [
            {
                "id": "postid1",
                "slug": "/duong-dan-den-bai-viet-1",
                "title": "Tiêu đề bài viết 1",
                "subtitle": "Tóm tắt bài viết 1",
                "cover": "http://example.com/img/cover1.jpg",
                "timestamp": "2026-04-12T00:00:00+07:00"
            }, 
            {
                "id": "postid2",
                "slug": "/duong-dan-den-bai-viet-2",
                "title": "Tiêu đề bài viết 2",
                "subtitle": "Tóm tắt bài viết 2",
                "cover": "http://example.com/img/cover2.jpg",
                "timestamp": "2026-04-13T00:00:00+07:00"
            }
        ]
    }
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Bài viết gợi ý

*(phát triển ở giai đoạn sau)*

---

#### Tìm kiếm
`/search/query?keyword={keyword}`
- Request method: `GET`
- Nhập vào từ khoá tìm kiếm
- Trả về danh sách các kết quả liên quan
- Query params:

| Key | Value |
|:----|:------|
|`keyword`|Từ khoá tìm kiếm|

- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "topics": {
            "count": 2, // số lượng kết quả topic
            "result": [
                {
                    "id": "topicid1",
                    "slug": "/duong-dan-den-topic-1",
                    "title": "Tiêu đề topic 1",
                    "description": "Mô tả topic 1",
                    "cover": "http://example.com/img/topic1.jpg",
                    "posts_count": 100,
                },
                {
                    "id": "topicid2",
                    "slug": "/duong-dan-den-topic-2",
                    "title": "Tiêu đề topic 2",
                    "description": "Mô tả topic 2",
                    "cover": "http://example.com/img/topic2.jpg",
                    "posts_count": 100,
                }
            ], // danh sách kết quả topic
        },
        "posts": {
            "count": 2, // số lượng kết quả bài viết
            "result": [
                {
                    "id": "postid1",
                    "slug": "/duong-dan-den-bai-viet-1",
                    "title": "Tiêu đề bài viết 1",
                    "description": "Mô tả bài viết 1",
                    "cover": "http://example.com/img/cover1.jpg",
                    "timestamp": "2026-04-14T07:00:00+07:00"
                },
                {
                    "id": "postid2",
                    "slug": "/duong-dan-den-bai-viet-2",
                    "title": "Tiêu đề bài viết 2",
                    "description": "Mô tả bài viết 2",
                    "cover": "http://example.com/img/cover2.jpg",
                    "timestamp": "2026-04-14T07:00:00+07:00"
                }
            ], // danh sách kết quả bài viết
        }
    }
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Từ khoá hot
`/search/hot-keyword`
- Request method: `GET`
- Trả về danh sách các từ khoá hot
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "keywords": [
            "từ khoá 1",
            "từ khoá"
        ]
    }
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Topic
`/topic/{id}`
- Request method: `GET`
- Trả về thông tin topic theo `id`
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "id": "topicid1",
        "slug": "/duong-dan-den-topic-1",
        "title": "Tiêu đề topic 1",
        "description": "Mô tả topic 1",
        "cover": "http://example.com/img/topic1.jpg",
        "posts_count": 100,
        "links": [
            {
                "title": "Link liên quan 1",
                "url": "http://xoilac.tv/link-1.html", // URL
            },
            {
                "title": "Link liên quan 2",
                "url": "http://banhkhuc.net/link-2.html", // URL
            }
        ],
    }
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Dach sách bài viết trong topic
`/topic/{id}/posts`
- Request method: `GET`
- Trả về thông tin topic theo `id`
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "posts": [
            {
                "id": "postid1",
                "slug": "/duong-dan-den-bai-viet-1",
                "title": "Tiêu đề bài viết 1",
                "subtitle": "Tóm tắt bài viết 1",
                "cover": "http://example.com/img/cover1.jpg",
                "timestamp": "2026-04-12T00:00:00+07:00"
            }, 
            {
                "id": "postid2",
                "slug": "/duong-dan-den-bai-viet-2",
                "title": "Tiêu đề bài viết 2",
                "subtitle": "Tóm tắt bài viết 2",
                "cover": "http://example.com/img/cover2.jpg",
                "timestamp": "2026-04-13T00:00:00+07:00"
            }
        ]
    }
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Trạng thái ưa thích topic
`/topic/{id}/favorite`
- Request method: `GET`
- Trả về:
    - số người ưa thích topic theo `id`
    - trạng thái ưa thích của người dùng với topic `id`
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Nếu xác thực thất bại, chỉ trả về số người ưa thích (**Không đăng nhập**), mã **200**
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "like_count": 36,
        "favorite": true // trạng thái có thể là `true` hoặc `false`
    }
}
```

##### Không đăng nhập (mã 200):
```json
{
    "status": "success",
    "data": {
        "like_count": 36
    }
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Cập nhật trạng thái ưa thích topic
`/topic/{id}/update-favorite`
- Request method: `POST`
- Cập nhật trạng thái ưa thích của topic theo `{id}` theo kiểu toggle:
    - Nếu `favorite` là `true`: đổi thành `false`
    - Nếu `favorite` là `false`: đổi thành `true`
- Trả về:
    - số người ưa thích
    - trạng thái ưa thích sau khi thay đổi
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Lưu ý cho frontend: nên khoá và làm mờ nút ưa thích cho đến khi API trả về kết quả, tránh người dùng gửi quá nhiều yêu cầu
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "like_count": 36,
        "favorite": false
        // trạng thái sau khi thay đổi 
        // có thể là `true` hoặc `false`
    }
}
```

##### Lỗi xác thực (mã 401):
```json
{
    "status": "error",
    "msg": "Lỗi xác thực"
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Hiển thị bình luận trong topic
`/topic/{id}/comments`
- Request method: `GET`
- Trả về: 
    - số lượng bình luận
    - điểm đánh giá trung bình
    - danh sách bình luận trong topic
- Các bình luận vi phạm sẽ bị giữ lại phía admin, không được hiển thị
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "count": 2,
        "avg_rating": 3.5,
        "comments": [
            {
                "comment_id": "uuid1",
                "user": "username1",
                "display_name": "Nguyen Van A",
                "edited": false, // bình luận chưa được chỉnh sửa
                "content": "Nội dung bình luận 1",
                "rating": 3,
                "img_url": "http://example.com/img/cmt1.jpg", // có đính kèm ảnh
                "timestamp": "2026-04-12T00:00:00+07:00"
            },
            {
                "comment_id": "uuid2",
                "user": "username2",
                "display_name": "Tran Van B",
                "edited": true, // bình luận đã được chỉnh sửa
                "content": "Nội dung bình luận 2 đã được chỉnh sửa",
                "rating": 4,
                "img_url": null, // không đính kèm ảnh
                "timestamp": "2026-04-13T00:00:00+07:00"
            }
        ]
    }
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Đăng tải bình luận lên topic
`/topic/{id}/comment`
- Request method: `POST`
- Xử lý việc đăng tải bình luận lên topic
- API nhận bình luận của người dùng, kiểm duyệt qua hệ thống AI
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Nếu xác thực thất bại, trả về lỗi **Lỗi xác thực**, mã **401**
- Lưu ý cho frontend: 
    - Trong trường hợp có ảnh đính kèm, thực hiện *upload ảnh lên hệ thống trước*, API sẽ trả về URL của ảnh đó trên hệ thống. Khi đó mới thực hiện đăng tải bình luận kèm URL ảnh. 
    - Có thể có 3 trường hợp:
        - Bình luận được duyệt: trả về thông báo **Thành công**, mã **200**
        - Bình luận bị tạm giữ lại: trả về thông báo **Đang kiểm duyệt**, mã **202**
        - Bình luận bị chặn: trả về thông báo **Bị chặn**, mã **403**
    - Trong trường hợp bình luận bị giữ lại hoặc bị chặn, frontend hiển thị chính xác thông báo lỗi `msg` được trả về từ API.
- Yêu cầu request body:

|Key|Value|Ghi chú|
|:--|:----|------|
|`username`|Tên người dùng||
|`content`|Nội dung bình luận||
|`rating`|Số sao đánh giá|Là số tự nhiên từ 0-5|
|`img_url`|URL ảnh đính kèm|Lấy từ response API `/file-upload` sau khi upload ảnh lên hệ thống|

- Ví dụ request body:
```json
{
    "username": "username1",
    "content": "Nội dung bình luận 1",
    "rating": 3,
    "img_url": "http://example.com/upload/img1.jpg" // có thể null
}
```

- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "comment_id": "uuid123", // ID của bình luận
        "display_name": "Nguyen Van A", // tên hiển thị trên giao diện
        "timestamp": "2026-04-13T07:00:00+07:00" // thời điểm đăng tải bình luận
    }
}
```

##### Đang kiểm duyệt (mã 202):
```json
{
    "status": "pending",
    "msg": "Bình luận của bạn đang được kiểm duyệt trước khi đăng tải."
}
```

##### Lỗi xác thực (mã 401):
```json
{
    "status": "error",
    "msg": "Lỗi xác thực"
}
```

##### Bị chặn (mã 403):
```json
{
    "status": "error",
    "msg": "Bình luận của bạn bị chặn do vi phạm Tiêu chuẩn cộng đồng."
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Chỉnh sửa bình luận topic
`/topic/{id}/comment`
- Request method: `PUT`
- Xử lý việc chỉnh sửa bình luận trên topic
- API nhận bình luận của người dùng, kiểm duyệt qua hệ thống AI
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Nếu xác thực thất bại, trả về lỗi **Lỗi xác thực**, mã **401**
- Nếu bình luận không tồn tại trong database, trả về lỗi **Không tìm thấy**, mã **404**
- Lưu ý cho frontend: 
    - Trong trường hợp có ảnh đính kèm, thực hiện *upload ảnh lên hệ thống trước*, API sẽ trả về URL của ảnh đó trên hệ thống. Khi đó mới thực hiện đăng tải bình luận kèm URL ảnh. 
    - Có thể có 3 trường hợp:
        - Bình luận được duyệt: trả về thông báo **Thành công**, mã **200**
        - Bình luận bị tạm giữ lại: trả về thông báo **Đang kiểm duyệt**, mã **202**
        - Bình luận bị chặn: trả về thông báo **Bị chặn**, mã **403**
    - Trong trường hợp bình luận bị giữ lại hoặc bị chặn, frontend hiển thị chính xác thông báo lỗi `msg` được trả về từ API.
- Yêu cầu request body:

|Key|Value|Ghi chú|
|:--|:----|------|
|`cmt_id`|ID của bình luận||
|`content`|Nội dung bình luận||
|`rating`|Số sao đánh giá|Là số tự nhiên từ 0-5|
|`img_url`|URL ảnh đính kèm|Lấy từ response API `/file-upload` sau khi upload ảnh lên hệ thống|

- Ví dụ request body:
```json
{
    "cmt_id": "uuid1",
    "content": "Nội dung bình luận 1",
    "rating": 3,
    "img_url": "http://example.com/upload/img1.jpg" // có thể null
}
```

- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success"
}
```

##### Đang kiểm duyệt (mã 202):
```json
{
    "status": "pending",
    "msg": "Bình luận của bạn đang được kiểm duyệt trước khi đăng tải."
}
```

##### Lỗi xác thực (mã 401):
```json
{
    "status": "error",
    "msg": "Lỗi xác thực"
}
```

##### Bị chặn (mã 403):
```json
{
    "status": "error",
    "msg": "Bình luận của bạn bị chặn do vi phạm Tiêu chuẩn cộng đồng."
}
```

##### Không tìm thấy (mã 404):
```json
{
    "status": "error",
    "msg": "Bình luận không tồn tại"
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Xoá bình luận khỏi topic
`/topic/{id}/comment/{cmt-id}`
- Request method: `DELETE`
- Xử lý việc xoá bình luận với ID `cmt-id` khỏi topic `id`
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Nếu xác thực thất bại, trả về lỗi **Lỗi xác thực**, mã **401**
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success"
}
```

##### Lỗi xác thực (mã 401):
```json
{
    "status": "error",
    "msg": "Lỗi xác thực"
}
```

##### Không tìm thấy (mã 404):
```json
{
    "status": "error",
    "msg": "Bình luận không tồn tại"
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Báo cáo bình luận topic
`/topic/report-comment`
- Request method: `POST`
- Xử lý báo cáo vi phạm của người dùng về bình luận trên topic
- Yêu cầu request body:

|Key|Value|Ghi chú|
|:--|:----|------|
|`comment_id`|ID bình luận||
|`reason`|Lý do báo cáo|Dự kiến gồm 4 loại: <br> `toxic` (ngôn từ xúc phạm) <br> `hate` (ngôn từ công kích) <br> `spam` (spam) <br> `image` (hình ảnh không phù hợp)|

- Ví dụ request body:
```json
{
    "comment_id": "cmt-id-1",
    "reason": "toxic"
}
```
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success"
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Bài viết
`/post/{id}`
- Request method: `GET`
- Trả về thông tin bài viết theo `id`
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "id": "postid1",
        "slug": "/duong-dan-den-bai-viet-1",
        "title": "Tiêu đề bài viết 1",
        "subtitle": "Tóm tắt bài viết 1",
        "cover": "http://example.com/img/topic1.jpg",
        "body": "<p>Nội dung bài viết 1 <b>Phần tô đậm</b> </p>",
        "tags": [
            "Từ khoá 1",
            "Từ khoá 2"
        ],
        "timestamp": "2026-04-14T06:50:59+07:00"
    }
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Trạng thái ưa thích bài viết
`/post/{id}/favorite`
- Request method: `GET`
- Trả về:
    - số người ưa thích bài viết theo `id`
    - trạng thái ưa thích của bài viết theo `id`
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Nếu xác thực thất bại, chỉ trả về số người ưa thích (**Không đăng nhập**), mã **200**
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "like_count": 36,
        "favorite": true // trạng thái có thể là `true` hoặc `false`
    }
}
```

##### Không đăng nhập (mã 200):
```json
{
    "status": "success",
    "data": {
        "like_count": 36
    }
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Cập nhật trạng thái ưa thích bài viết
`/post/{id}/update-favorite`
- Request method: `POST`
- Cập nhật trạng thái ưa thích của bài viết theo `id` theo kiểu toggle:
    - Nếu `favorite` là `true`: đổi thành `false`
    - Nếu `favorite` là `false`: đổi thành `true`
- Trả về:
    - số người ưa thích
    - trạng thái ưa thích sau khi thay đổi
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Nếu xác thực thất bại, trả về lỗi **Lỗi xác thực**, mã **401**
- Lưu ý cho frontend: nên khoá và làm mờ nút ưa thích cho đến khi API trả về kết quả, tránh người dùng gửi quá nhiều yêu cầu
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "like_count": 36,
        "favorite": false
    }
    // trạng thái sau khi thay đổi 
    // có thể là `true` hoặc `false`
}
```

##### Lỗi xác thực (mã 401):
```json
{
    "status": "error",
    "msg": "Lỗi xác thực"
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Hiển thị bình luận trong bài viết
`/post/{id}/comments`
- Request method: `GET`
- Trả về: 
    - số lượng bình luận
    - điểm đánh giá trung bình
    - danh sách bình luận trong topic
- Các bình luận vi phạm sẽ bị giữ lại phía admin, không được hiển thị
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "count": 2,
        "avg_rating": 3.5,
        "comments": [
            {
                "comment_id": "uuid1",
                "user": "username1",
                "display_name": "Nguyen Van A",
                "edited": false, // bình luận chưa được chỉnh sửa
                "content": "Nội dung bình luận 1",
                "rating": 3,
                "img_url": "http://example.com/img/cmt1.jpg", // có đính kèm ảnh
                "timestamp": "2026-04-12T00:00:00+07:00"
            },
            {
                "comment_id": "uuid2",
                "user": "username2",
                "display_name": "Tran Van B",
                "edited": true, // bình luận đã được chỉnh sửa
                "content": "Nội dung bình luận 2 đã được chỉnh sửa",
                "rating": 4,
                "img_url": null, // không đính kèm ảnh
                "timestamp": "2026-04-13T00:00:00+07:00"
            }
        ]
    }
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Đăng tải bình luận lên bài viết
`/post/{id}/comment`
- Request method: `POST`
- Xử lý việc đăng tải bình luận lên bài viết
- API nhận bình luận của người dùng, kiểm duyệt qua hệ thống AI
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Nếu xác thực thất bại, trả về lỗi **Lỗi xác thực**, mã **401**
- Lưu ý cho frontend: 
    - Trong trường hợp có ảnh đính kèm, thực hiện *upload ảnh lên hệ thống trước*, API sẽ trả về URL của ảnh đó trên hệ thống. Khi đó mới thực hiện đăng tải bình luận kèm URL ảnh. 
    - Có thể có 3 trường hợp:
        - Bình luận được duyệt: trả về thông báo **Thành công**, mã **200**
        - Bình luận bị tạm giữ lại: trả về thông báo **Đang kiểm duyệt**, mã **202**
        - Bình luận bị chặn: trả về thông báo **Bị chặn**, mã **403**
    - Trong trường hợp bình luận bị giữ lại hoặc bị chặn, frontend hiển thị chính xác thông báo lỗi `msg` được trả về từ API.
- Yêu cầu request body:

|Key|Value|Ghi chú|
|:--|:----|------|
|`username`|Tên người dùng||
|`content`|Nội dung bình luận||
|`rating`|Số sao đánh giá|Là số tự nhiên từ 0-5|
|`img_url`|URL ảnh đính kèm|Lấy từ response API `/file-upload` sau khi upload ảnh lên hệ thống|

- Ví dụ request body:
```json
{
    "username": "username1",
    "content": "Nội dung bình luận 1",
    "rating": 3,
    "img_url": "http://example.com/upload/img1.jpg"
}
```

- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "comment_id": "uuid123", // ID của bình luận
        "display_name": "Nguyen Van A", // tên hiển thị trên giao diện
        "timestamp": "2026-04-13T07:00:00+07:00" // thời điểm đăng tải bình luận
    }
}
```

##### Đang kiểm duyệt (mã 202):
```json
{
    "status": "pending",
    "msg": "Bình luận của bạn đang được kiểm duyệt trước khi đăng tải."
}
```

##### Lỗi xác thực (mã 401):
```json
{
    "status": "error",
    "msg": "Lỗi xác thực"
}
```

##### Bị chặn (mã 403):
```json
{
    "status": "error",
    "msg": "Bình luận của bạn bị chặn do vi phạm Tiêu chuẩn cộng đồng."
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Chỉnh sửa bình luận bài viết
`/post/{id}/comment`
- Request method: `PUT`
- Xử lý việc chỉnh sửa bình luận trên bài viết
- API nhận bình luận của người dùng, kiểm duyệt qua hệ thống AI
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Nếu xác thực thất bại, trả về lỗi **Lỗi xác thực**, mã **401**
- Nếu bình luận không tồn tại trong database, trả về lỗi **Không tìm thấy**, mã **404**
- Lưu ý cho frontend: 
    - Trong trường hợp có ảnh đính kèm, thực hiện *upload ảnh lên hệ thống trước*, API sẽ trả về URL của ảnh đó trên hệ thống. Khi đó mới thực hiện đăng tải bình luận kèm URL ảnh. 
    - Có thể có 3 trường hợp:
        - Bình luận được duyệt: trả về thông báo **Thành công**, mã **200**
        - Bình luận bị tạm giữ lại: trả về thông báo **Đang kiểm duyệt**, mã **202**
        - Bình luận bị chặn: trả về thông báo **Bị chặn**, mã **403**
    - Trong trường hợp bình luận bị giữ lại hoặc bị chặn, frontend hiển thị chính xác thông báo lỗi `msg` được trả về từ API.
- Yêu cầu request body:

|Key|Value|Ghi chú|
|:--|:----|------|
|`cmt_id`|ID của bình luận||
|`content`|Nội dung bình luận||
|`rating`|Số sao đánh giá|Là số tự nhiên từ 0-5|
|`img_url`|URL ảnh đính kèm|Lấy từ response API `/file-upload` sau khi upload ảnh lên hệ thống|

- Ví dụ request body:
```json
{
    "cmt_id": "uuid1",
    "content": "Nội dung bình luận 1",
    "rating": 3,
    "img_url": "http://example.com/upload/img1.jpg" // có thể null
}
```

- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success"
}
```

##### Đang kiểm duyệt (mã 202):
```json
{
    "status": "pending",
    "msg": "Bình luận của bạn đang được kiểm duyệt trước khi đăng tải."
}
```

##### Lỗi xác thực (mã 401):
```json
{
    "status": "error",
    "msg": "Lỗi xác thực"
}
```

##### Bị chặn (mã 403):
```json
{
    "status": "error",
    "msg": "Bình luận của bạn bị chặn do vi phạm Tiêu chuẩn cộng đồng."
}
```

##### Không tìm thấy (mã 404):
```json
{
    "status": "error",
    "msg": "Bình luận không tồn tại"
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Xoá bình luận khỏi bài viết
`/post/{id}/comment/{cmt-id}`
- Request method: `DELETE`
- Xử lý việc xoá bình luận với ID `cmt-id` khỏi bài viết `id`
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Nếu xác thực thất bại, trả về lỗi **Lỗi xác thực**, mã **401**
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success"
}
```

##### Lỗi xác thực (mã 401):
```json
{
    "status": "error",
    "msg": "Lỗi xác thực"
}
```

##### Không tìm thấy (mã 404):
```json
{
    "status": "error",
    "msg": "Bình luận không tồn tại"
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Báo cáo bình luận bài viết
`/post/report-comment`
- Request method: `POST`
- Xử lý báo cáo vi phạm của người dùng về bình luận trên bài viết
- Yêu cầu request body:

|Key|Value|Ghi chú|
|:--|:----|------|
|`comment_id`|ID bình luận||
|`reason`|Lý do báo cáo|Dự kiến gồm 4 loại: <br> `toxic` (ngôn từ xúc phạm) <br> `hate` (ngôn từ công kích) <br> `spam` (spam) <br> `image` (hình ảnh không phù hợp)|

- Ví dụ request body:
```json
{
    "comment_id": "cmt-id-1",
    "reason": "toxic"
}
```
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success"
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Upload file
`/file-upload`
- Request method: `POST`
- Upload file lên kho lưu trữ Supabase Storage
- Trả về URL file, phục vụ cho việc đính kèm ảnh trong bình luận
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Request body: Là binary chứa nội dung file
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "url": "http://example.com/files/img1.png"
    }
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Đăng nhập
`/user/login`
- Request method: `POST`
- Xử lý yêu cầu đăng nhập của người dùng bằng việc ghi các thông tin `access-token`, `remember` vào cookie
- Nếu sai mật khẩu, trả về thông báo **Sai mật khẩu**, mã **401**
- Yêu cầu request body:

|Key|Value|
|:--|:----|
|`username`|Tên người dùng|
|`password`|Mật khẩu|
|`remember`|Lưu phiên đăng nhập <br> Trạng thái: `true` hoặc `false`|

- Ví dụ request body:
```json
{
    "username": "username1",
    "password": "Abcxyz@1234",
    "remember": true
}
```
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success"
}
```

##### Sai mật khẩu (mã 401):
```json
{
    "status": "error",
    "msg": "Mật khẩu không đúng, vui lòng thử lại"
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Đăng ký
`/user/register`
- Request method: `POST`
- Xử lý yêu cầu đăng ký tài khoản của người dùng
- Điều kiện: 
    - Tên người dùng phải viết liền không dấu, không được kèm chữ hoa và ký tự đặc biệt
    - Mật khẩu tối thiểu 8 ký tự
    - Nếu không thoả điều kiện, trả về thông báo lỗi (4xx/5xx)
- Yêu cầu request body:

|Key|Value|
|:--|:----|
|`display_name`|Tên hiển thị|
|`username`|Tên người dùng|
|`password`|Mật khẩu|

- Ví dụ request body:
```json
{
    "display_name": "Nguyen Van A",
    "username": "username1",
    "password": "Abcxyz@1234",
}
```
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success"
}
```

##### Lỗi (mã 4xx/5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Xác thực phiên đăng nhập
`/user/verify`
- Request method: `GET`
- Đọc dữ liệu xác thực trong cookie, từ đó trả về thông tin người dùng cho frontend hiển thị
- Trường hợp không đăng nhập, trả về thông báo **Không đăng nhập**, mã **200**
- Trường hợp thông tin xác thực không hợp lệ, trả về thông báo **Lỗi xác thực**, mã **401**. Frontend xử lý trên giao diện coi như không đăng nhập.
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "display_name": "Nguyen Van A",
        "username": "userid1"
    }
}
```

##### Không đăng nhập (mã 200):
```json
{
    "status": "success"
}
```

##### Lỗi xác thực (mã 401):
```json
{
    "status": "error",
    "msg": "Lỗi xác thực"
}
```

##### Lỗi (mã 4xx/5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Danh sách Topic ưa thích
`/user/liked-topics`
- Request method: `GET`
- Trả về danh sách topic ưa thích của người dùng
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "count": 2,
        "topics": [
            {
                "id": "topicid1",
                "slug": "/duong-dan-den-topic-1",
                "title": "Tiêu đề topic 1",
                "description": "Mô tả topic 1",
                "cover": "http://example.com/img/topic1.jpg",
            },
            {
                "id": "topicid2",
                "slug": "/duong-dan-den-topic-2",
                "title": "Tiêu đề topic 2",
                "description": "Mô tả topic 2",
                "cover": "http://example.com/img/topic2.jpg",
            }
        ]
    }
}
```

##### Lỗi xác thực (mã 401):
```json
{
    "status": "error",
    "msg": "Lỗi xác thực"
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Danh sách bài viết ưa thích
`/user/liked-posts`
- Request method: `GET`
- Trả về danh sách bài viết ưa thích của người dùng
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "count": 2,
        "topics": [
            {
                "id": "postid1",
                "slug": "/duong-dan-den-bai-viet-1",
                "title": "Tiêu đề bài viết 1",
                "subtitle": "Tóm tắt bài viết 1",
                "cover": "http://example.com/img/post1.jpg"
            },
            {
                "id": "postid2",
                "slug": "/duong-dan-den-bai-viet-2",
                "title": "Tiêu đề bài viết 2",
                "subtitle": "Tóm tắt bài viết 2",
                "cover": "http://example.com/img/post2.jpg"
            }
        ]
    }
}
```

##### Lỗi xác thực (mã 401):
```json
{
    "status": "error",
    "msg": "Lỗi xác thực"
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---


#### Thay đổi thông tin tài khoản
`/user/edit`
- Request method: `POST`
- Thay đổi thông tin tài khoản người dùng theo form JSON bên dưới
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Điều kiện: 
    - Tên người dùng phải viết liền không dấu, không được kèm chữ hoa và ký tự đặc biệt
    - Nếu không thoả điều kiện, trả về thông báo lỗi (4xx/5xx)
- Yêu cầu request body:

|Key|Value|
|:--|:----|
|`display_name`|Tên hiển thị|
|`username`|Tên người dùng|

- Ví dụ request body:
```json
{
    "display_name": "Nguyen Van A",
    "username": "username1"
}
```
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success"
}
```

##### Lỗi xác thực (mã 401):
```json
{
    "status": "error",
    "msg": "Lỗi xác thực"
}
```

##### Lỗi (mã 5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
}
```

---

#### Đổi mật khẩu
`/user/password-change`
- Request method: `POST`
- Nhập vào và kiểm tra mật khẩu cũ, nếu mật khẩu đúng thì thay đổi thành mật khẩu mới
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Điều kiện: 
    - Mật khẩu tối thiểu 8 ký tự
    - Nhập lại mật khẩu mới phải chính xác
    - Nếu không thoả điều kiện, trả về thông báo lỗi (4xx/5xx)
- Yêu cầu request body:

|Key|Value|
|:--|:----|
|`old_password`|Mật khẩu cũ|
|`new_password`|Mật khẩu mới|
|`retype_password`|Nhập lại mật khẩu mới|

- Ví dụ request body:
```json
{
    "old_password": "Abcxyz@1234",
    "new_password": "PTIT@Gen1",
    "retype_password": "PTIT@Gen1"
}
```
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success"
}
```

##### Lỗi xác thực (mã 401):
```json
{
    "status": "error",
    "msg": "Lỗi xác thực"
}
```

##### Lỗi (mã 4xx/5xx):
```json
{
    "status": "error",
    "msg": "[thông báo lỗi]"
    // Mật khẩu cũ không khớp / Vui lòng xác nhận lại mật khẩu mới
}
```

---
