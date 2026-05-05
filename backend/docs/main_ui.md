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

#### Danh sách topic
`/home/topics?limit={limit}&offset={offset}`
- Request method: `GET`
- Trả về danh sách các topic có phân trang

- Query params:

| Key | Value |
|:----|:------|
|`limit`|Số lượng bài viết trả về trong 1 trang|
|`offset`|Số trang|

- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "topics": [
            {
                "id": "3d90b6a7-0d3f-408a-8576-3289062b05f8",
                "slug": "nghi-le-giai-phong-mien-nam",
                "name": "Nghỉ lễ giải phóng miền Nam",
                "description": "Tất tần tật về kỳ nghỉ lễ lớn của cả nước.",
                "cover": "http://a.io/image.png",
                "post_count": 4
            },
            {
                "id": "b633b13c-add1-4980-b096-1885b93c5753",
                "slug": "world-cup-2026",
                "name": "World Cup 2026",
                "description": "Tất tần tật về World Cup 2026, câu chuyện bản quyền, chuyện chuyên môn, chuyện bên lề",
                "cover": "https://cdn-images.vtv.vn/66349b6076cb4dee98746cf1/2026/04/14/z7721033810010-2b2b850372b0b7185371dfc6f6c9e3a5-50565501257973803944776.jpg",
                "post_count": 2
            },
            {
                "id": "d70975aa-5fb4-4bdc-9bf6-38cf90123b80",
                "slug": "the-thao",
                "name": "Thể thao",
                "description": "Bóng đá, cầu lông, bóng chuyền...",
                "cover": null,
                "post_count": 1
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
                    "name": "Tiêu đề topic 1",
                    "description": "Mô tả topic 1",
                    "cover": "http://example.com/img/topic1.jpg",
                    "posts_count": 100,
                },
                {
                    "id": "topicid2",
                    "slug": "/duong-dan-den-topic-2",
                    "name": "Tiêu đề topic 2",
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
                    "subtitle": "Tóm tắt bài viết 1",
                    "cover": "http://example.com/img/cover1.jpg",
                    "timestamp": "2026-04-14T07:00:00+07:00"
                },
                {
                    "id": "postid2",
                    "slug": "/duong-dan-den-bai-viet-2",
                    "title": "Tiêu đề bài viết 2",
                    "subtitle": "Tóm tắt bài viết 2",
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
        "name": "Tiêu đề topic 1",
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

#### Danh sách bài viết trong topic
`/topic/{id}/posts?limit={limit}&offset={offset}`
- Request method: `GET`
- Trả về danh sách các bài viết trong topic theo `id`
- Query params:

| Key | Value |
|:----|:------|
|`limit`|Số lượng bài viết trả về trong 1 trang|
|`offset`|Số trang|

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
                "timestamp": "2026-04-12T00:00:00+07:00",
                "like_count": 36
            }, 
            {
                "id": "postid2",
                "slug": "/duong-dan-den-bai-viet-2",
                "title": "Tiêu đề bài viết 2",
                "subtitle": "Tóm tắt bài viết 2",
                "cover": "http://example.com/img/cover2.jpg",
                "timestamp": "2026-04-13T00:00:00+07:00",
                "like_count": 18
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

#### Hiển thị thông tin đánh giá topic
`/topic/{id}/ratings`
- Request method: `GET`
- Trả về: 
    - số lượng đánh giá
    - điểm đánh giá trung bình
    - số sao đánh giá của người dùng nếu đăng nhập
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "count": 2,
        "avg_rating": 3.5,
        "your_rating": 4
    }
}
```

##### Không đăng nhập (mã 200):
```json
{
    "status": "success",
    "data": {
        "count": 2,
        "avg_rating": 3.5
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

#### Đánh giá topic
`/topic/{id}/rating`
- Request method: `POST`
- Xử lý tác vụ đánh giá topic của người dùng
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Nếu xác thực thất bại, trả về lỗi **Lỗi xác thực**, mã **401**
- Yêu cầu request body:

|Key|Value|Ghi chú|
|:--|:----|------|
|`rating`|Số sao đánh giá|Là số tự nhiên từ 0-5|

- Ví dụ request body:
```json
{
    "rating": 3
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
        "timestamp": "2026-04-14T06:50:59+07:00",
        "topic": {
            "topic_id": "topicid1",
            "slug": "mo-dau",
            "name": "Mở đầu",
            "description": "Giới thiệu",
            "cover": null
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
`/post/{id}/comments?limit={limit}&offset={offset}`
- Request method: `GET`
- Trả về: 
    - số lượng bình luận
    - điểm đánh giá trung bình
    - danh sách bình luận trong topic (có phân trang)
- Các bình luận vi phạm sẽ bị giữ lại phía admin, không được hiển thị
- Query params:

| Key | Value |
|:----|:------|
|`limit`|Số lượng bài viết trả về trong 1 trang|
|`offset`|Số trang|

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
                "id": "uuid1",
                "user": "username1",
                "display_name": "Nguyen Van A",
                "edited": false, // bình luận chưa được chỉnh sửa
                "content": "Nội dung bình luận 1",
                "rating": 3,
                "img_url": "http://example.com/img/cmt1.jpg", // có đính kèm ảnh
                "timestamp": "2026-04-12T00:00:00+07:00"
            },
            {
                "id": "uuid2",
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
|`content`|Nội dung bình luận||
|`rating`|Số sao đánh giá|Là số tự nhiên từ 0-5|
|`img_url`|URL ảnh đính kèm|Lấy từ response API `/file-upload` sau khi upload ảnh lên hệ thống|

- Ví dụ request body:
```json
{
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
|`id`|ID của bình luận||
|`content`|Nội dung bình luận||
|`rating`|Số sao đánh giá|Là số tự nhiên từ 0-5|
|`img_url`|URL ảnh đính kèm|Lấy từ response API `/file-upload` sau khi upload ảnh lên hệ thống|

- Ví dụ request body:
```json
{
    "id": "uuid1",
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
|`cmt_id`|ID bình luận||
|`reason`|Lý do báo cáo|Dự kiến gồm 4 loại: <br> `toxic` (ngôn từ xúc phạm) <br> `hate` (ngôn từ công kích) <br> `spam` (spam) <br> `image` (hình ảnh không phù hợp)|

- Ví dụ request body:
```json
{
    "cmt_id": "cmt-id-1",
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
- Trường hợp thông tin xác thực không hợp lệ, trả về thông báo **Lỗi xác thực**, mã **401**. Frontend không trả ra lỗi, xử lý giống như khi không đăng nhập.
- Ví dụ response:

##### Thành công (mã 200):
```json
{
    "status": "success",
    "data": {
        "display_name": "Nguyen Van A",
        "username": "userid1",
        "role": "user"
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
`/user/liked-topics?limit={limit}&offset={offset}`
- Request method: `GET`
- Trả về danh sách topic ưa thích của người dùng
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Query params:

| Key | Value |
|:----|:------|
|`limit`|Số lượng bài viết trả về trong 1 trang|
|`offset`|Số trang|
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
                "name": "Tiêu đề topic 1",
                "description": "Mô tả topic 1",
                "cover": "http://example.com/img/topic1.jpg",
                "liked_at": "2026-04-26T07:15:00+07:00"
            },
            {
                "id": "topicid2",
                "slug": "/duong-dan-den-topic-2",
                "name": "Tiêu đề topic 2",
                "description": "Mô tả topic 2",
                "cover": "http://example.com/img/topic2.jpg",
                "liked_at": "2026-04-26T07:15:00+07:00"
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
`/user/liked-posts?limit={limit}&offset={offset}`
- Request method: `GET`
- Trả về danh sách bài viết ưa thích của người dùng
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Query params:

| Key | Value |
|:----|:------|
|`limit`|Số lượng bài viết trả về trong 1 trang|
|`offset`|Số trang|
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
                "cover": "http://example.com/img/post1.jpg",
                "published_at": "2026-04-26T07:00:00+07:00",
                "liked_at": "2026-04-26T07:15:00+07:00"
            },
            {
                "id": "postid2",
                "slug": "/duong-dan-den-bai-viet-2",
                "title": "Tiêu đề bài viết 2",
                "cover": "http://example.com/img/post2.jpg",
                "published_at": "2026-04-26T07:00:00+07:00",
                "liked_at": "2026-04-26T07:15:00+07:00"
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
