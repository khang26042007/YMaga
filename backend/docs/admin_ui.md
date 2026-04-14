# API giao diện admin

#### Đăng nhập vào admin
`/admin/login`
- Request method: `POST`
- Xử lý đăng nhập cho tài khoản admin/mod vào giao diện admin.
- Nếu sai mật khẩu, trả về thông báo **Sai mật khẩu**, mã **401**
- Yêu cầu request body:

|Key|Value|
|:--|:----|
|`username`|Tên người dùng|
|`password`|Mật khẩu|

- Ví dụ request body:
```json
{
    "username": "admin1",
    "password": "admin1234"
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


#### Danh sách topic
`/admin/topics`
- Request method: `GET`
- Hiển thị toàn bộ thông tin về topic phục vụ cho việc quản lý
- Lưu ý cho frontend:
    - Sau khi sửa đổi/thêm mới tài nguyên, cần update lại danh sách bằng cách gọi lại đến API
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**

- Ví dụ response:
##### Thành công (mã 200):

```json
{
    "status": "success",
    "data": [
        {
            "id": "topicid1",
            "title": "Tiêu đề topic 1",
            "description": "Mô tả topic 1",
            "cover": "http://example.com/img/topic1.jpg",
            "posts_count": 100,
            "comments_count": 183,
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
        },
        {
            "id": "topicid2",
            "title": "Tiêu đề topic 2",
            "description": "Mô tả topic 2",
            "cover": "http://example.com/img/topic2.jpg",
            "posts_count": 34,
            "comments_count": 36,
            "links": [],
        }
    ]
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


#### Tạo topic mới
`/admin/topics`
- Request method: `POST`
- Form thông tin tạo topic mới
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Yêu cầu request body:

|Key|Value|
|:--|:----|
|`title`|Tiêu đề topic|
|`description`|Mô tả topic|
|`cover`|URL ảnh cover|
|`links`|Danh sách đường link liên quan|

- Ví dụ request body:
```json
{
    "title": "Tiêu đề",
    "description": "Mô tả",
    "cover": "http://a.io/image.png",
    "links": [
        {
            "title": "Tiêu đề link 1",
            "url": "http://ptit.edu.vn"
        },
        {
            "title": "Tiêu đề link 2",
            "url": "http://mchart.id.vn"
        }
    ]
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


#### Chi tiết topic
`/admin/topic/{id}`
- Request method: `GET`
- Trả về thông tin topic theo `id` để ghi lên giao diện nhằm mục đích chỉnh sửa
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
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
        "links": [
            {
                "id": "uuid-1",
                "title": "Link liên quan 1",
                "url": "http://xoilac.tv/link-1.html", // URL
            },
            {
                "id": "uuid-2",
                "title": "Link liên quan 2",
                "url": "http://banhkhuc.net/link-2.html", // URL
            }
        ],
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


#### Xoá topic
`/admin/topic/{id}`
- Request method: `DELETE`
- Xử lý tác vụ xoá topic theo `id` và các bài viết trong topic đó
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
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
    "msg": "Topic không tồn tại"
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


#### Chỉnh sửa topic
`/admin/topic/{id}`
- Request method: `PUT` 
- Chỉnh sửa thông tin topic theo `id`
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Yêu cầu request body:

|Key|Value|
|:--|:----|
|`slug`|Đường dẫn đến topic trên trang chính|
|`title`|Tiêu đề|
|`description`|Mô tả|
|`cover`|URL ảnh bìa|

- Ví dụ request body:
```json
{
    "slug": "/duong-dan-den-topic-1",
    "title": "Tiêu đề topic 1",
    "description": "Mô tả topic 1",
    "cover": "http://example.com/img/topic1.jpg"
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

#### Danh sách bài viết trong topic
`/admin/topic/{id}/posts`
- Request method: `GET`
- Hiển thị danh sách các bài viết trong topic phục vụ cho việc quản lý
- Lưu ý cho frontend:
    - Sau khi sửa đổi/thêm mới tài nguyên, cần update lại danh sách bằng cách gọi lại đến API
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**

- Ví dụ response:
##### Thành công (mã 200):

```json
{
    "status": "success",
    "data": {
        "count": 2,
        "posts": [
            {
                "id": "postid1",
                "slug": "/duong-dan-den-bai-viet-1",
                "title": "Tiêu đề bài viết 1",
                "subtitle": "Tóm tắt bài viết 1",
                "cover": "http://example.com/img/topic1.jpg",
                "like_count": 36,
                "comments_count": 18,
                "status": "published",
                "created_at": "2026-04-14T06:50:59+07:00",
                "updated_at": "2026-04-14T06:50:59+07:00",
                "published_at": "2026-04-14T06:50:59+07:00"
            },
            {
                "id": "postid2",
                "slug": "/duong-dan-den-bai-viet-2",
                "title": "Tiêu đề bài viết 2",
                "subtitle": "Tóm tắt bài viết 2",
                "cover": "http://example.com/img/topic2.jpg",
                "like_count": 0,
                "comments_count": 0,
                "status": "draft",
                "created_at": "2026-04-14T06:50:59+07:00",
                "updated_at": "2026-04-14T06:50:59+07:00"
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

#### Thêm liên kết trong topic
`/admin/topic/{id}/add-link`
- Request method: `POST` 
- Thêm liên kết vào topic `id`
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Yêu cầu request body:

|Key|Value|
|:--|:----|
|`title`|Tiêu đề|
|`url`|URL|

- Ví dụ request body:
```json
{
    "title": "Tiêu đề URL 1",
    "url": "http://example.com/"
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


#### Chỉnh sửa liên kết trong topic
`/admin/topic-link/{link-id}`
- Request method: `PUT`
- Chỉnh sửa thông tin của liên kết có ID `link-id` trong topic gồm
    - tiêu đề
    - URL
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Trường hợp `link-id` không tồn tại trên database, trả về thông báo **Không tìm thấy**, mã **404**
- Yêu cầu request body:

|Key|Value|
|:--|:----|
|`title`|Tiêu đề|
|`url`|URL|

- Ví dụ request body:
```json
{
    "title": "Tiêu đề URL 1",
    "url": "http://example.com/"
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


#### Xoá liên kết trong topic
`/admin/topic-link/{link-id}`
- Request method: `DELETE`
- Chỉnh sửa thông tin của liên kết có ID `link-id` trong topic
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Trường hợp `link-id` không tồn tại trên database, trả về thông báo **Không tìm thấy**, mã **404**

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
    "msg": "Liên kết không tồn tại"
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


#### Thay đổi trạng thái bình luận topic
`/admin/topic-comment/{cmt-id}`
- Request method: `PUT`
- Thay đổi trạng thái bình luận có ID `cmt-id` trong topic
    - `allow` (duyệt)
    - `review` (chờ duyệt)
    - `block` (bị chặn)
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Trường hợp `cmt-id` không tồn tại trên database, trả về thông báo **Không tìm thấy**, mã **404**
- Yêu cầu request body:

|Key|Value|
|:--|:----|
|`status`|Trạng thái|
- Ví dụ request body:
```json
{
    "status": "review"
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


#### Danh sách bài viết
`/admin/posts`
- Request method: `GET`
- Hiển thị toàn bộ thông tin về topic phục vụ cho việc quản lý
- Lưu ý cho frontend:
    - Sau khi sửa đổi/thêm mới tài nguyên, cần update lại danh sách bằng cách gọi lại đến API
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**

- Ví dụ response:
##### Thành công (mã 200):

```json
{
    "status": "success",
    "data": [
        {
            "id": "postid1",
            "slug": "/duong-dan-den-bai-viet-1",
            "title": "Tiêu đề bài viết 1",
            "subtitle": "Tóm tắt bài viết 1",
            "cover": "http://example.com/img/topic1.jpg",
            "like_count": 36,
            "comments_count": 18,
            "status": "published",
            "created_at": "2026-04-14T06:50:59+07:00",
            "updated_at": "2026-04-14T06:50:59+07:00",
            "published_at": "2026-04-14T06:50:59+07:00"
        },
        {
            "id": "postid2",
            "slug": "/duong-dan-den-bai-viet-2",
            "title": "Tiêu đề bài viết 2",
            "subtitle": "Tóm tắt bài viết 2",
            "cover": "http://example.com/img/topic2.jpg",
            "like_count": 0,
            "comments_count": 0,
            "status": "draft",
            "created_at": "2026-04-14T06:50:59+07:00",
            "updated_at": "2026-04-14T06:50:59+07:00"
        }
    ]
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

#### Tạo bài viết mới
`/admin/post`
- Request method: `POST`
- Form thông tin tạo bài viết mới
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Yêu cầu request body:

|Key|Value|Ghi chú|
|:--|:----|:----|
|`title`|Tiêu đề|
|`subtitle`|Mô tả|
|`body`|Nội dung|Dạng rich-text (HTML)|
|`cover`|URL ảnh bìa bài viết|
|`tags`|Thẻ (từ khoá)|

- Ví dụ request body:
```json
{
    "title": "Tiêu đề",
    "subtitle": "Tóm tắt",
    "body": "<p>Nội dung</p>",
    "cover": "http://a.io/image.png",
    "tags": [
        "Từ khoá 1",
        "Từ khoá 2"
    ]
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


#### Chi tiết bài viết
`/admin/post/{id}`
- Request method: `GET`
- Trả về thông tin bài viết theo `id` để ghi lên giao diện nhằm mục đích chỉnh sửa
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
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
        "status": "published",
        "created_at": "2026-04-14T06:50:59+07:00",
        "updated_at": "2026-04-14T06:50:59+07:00",
        "published_at": "2026-04-14T06:50:59+07:00"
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


#### Xoá bài viết
`/admin/post/{id}`
- Request method: `DELETE`
- Xử lý tác vụ xoá bài viết theo `id`
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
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
    "msg": "Bài viết không tồn tại"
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


#### Chỉnh sửa bài viết
`/admin/post/{id}`
- Request method: `PUT` 
- Chỉnh sửa thông tin bài viết theo `id`
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Yêu cầu request body:

|Key|Value|
|:--|:----|
|`slug`|Đường dẫn đến topic trên trang chính|
|`title`|Tiêu đề|
|`subtitle`|Mô tả|
|`body`|Nội dung|Dạng rich-text (HTML)|
|`cover`|URL ảnh bìa bài viết|
|`tags`|Thẻ (từ khoá)|Là danh sách gồm nhiều từ khoá|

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
    "msg": "Bài viết không tồn tại"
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


#### Tìm kiếm topic
`/admin/search/topics?keyword={keyword}`
- Request method: `GET`
- Nhập vào từ khoá tìm kiếm
- Trả về danh sách các topic liên quan
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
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

#### Tìm kiếm bài viết
`/admin/search/posts?keyword={keyword}`
- Request method: `GET`
- Nhập vào từ khoá tìm kiếm
- Trả về danh sách các topic liên quan
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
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
        "count": 2, // số lượng kết quả bài viết
        "result": [
            {
                "id": "postid1",
                "slug": "/duong-dan-den-bai-viet-1",
                "title": "Tiêu đề bài viết 1",
                "subtitle": "Tóm tắt bài viết 1",
                "cover": "http://example.com/img/cover1.jpg",
                "created_at": "2026-04-14T07:00:00+07:00"
            },
            {
                "id": "postid2",
                "slug": "/duong-dan-den-bai-viet-2",
                "title": "Tiêu đề bài viết 2",
                "subtitle": "Tóm tắt bài viết 2",
                "cover": "http://example.com/img/cover2.jpg",
                "created_at": "2026-04-14T07:00:00+07:00"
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

#### Thay đổi trạng thái bình luận bài viết
`/admin/post-comment/{cmt-id}`
- Request method: `PUT`
- Thay đổi trạng thái bình luận có ID `cmt-id` trong bài viết
    - `allow` (duyệt)
    - `review` (chờ duyệt)
    - `block` (bị chặn)
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Trường hợp `cmt-id` không tồn tại trên database, trả về thông báo **Không tìm thấy**, mã **404**
- Yêu cầu request body:

|Key|Value|
|:--|:----|
|`status`|Trạng thái|
- Ví dụ request body:
```json
{
    "status": "review"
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

#### Danh sách bình luận bị gắn cờ
`/admin/flagged-comments`
- Request method: `GET`
- Trả về danh sách các bình luận bị gắn cờ (`review`) trên các topic và bài viết
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**

- Ví dụ response:
##### Thành công (mã 200):

```json
{
    "status": "success",
    "data": {
        "count": 4,
        "topics": [
            {
                "cmt_id": "uuid1",
                "topic_id": "topicid1",
                "username": "username1",
                "content": "Chán đời"
            },
            {
                "cmt_id": "uuid2",
                "topic_id": "topicid2",
                "username": "username1",
                "content": "Chả có gì thú vị"
            }
        ],
        "posts": [
            {
                "cmt_id": "uuid3",
                "post_id": "postid1",
                "username": "username2",
                "content": "Chịu"
            },
            {
                "cmt_id": "uuid4",
                "post_id": "postid2",
                "username": "username2",
                "content": "Như con chó dại"
            }
        ],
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


#### Xử lý bình luận
`/admin/flagged-moderation`
- Request method: `PUT`
- Thay đổi trạng thái bình luận bị gắn cờ `review` sang:
    - trạng thái duyệt `allow`
    - trạng thái chặn `block`
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Yêu cầu request body:

|Key|Value|Ghi chú|
|:--|:----|:----|
|`cmt_id`|ID của bình luận|
|`type`|Loại nội dung|`topic` hoặc `post`|
|`status`|Trạng thái cần thay đổi|`allow` hoặc `block`|

- Ví dụ request body:
```json
{
    "cmt_id": "cmtid4",
    "type": "post",
    "status": "block"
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

#### Danh sách tài khoản admin/mod
`/admin/users`
- Request method: `GET`
- Trả về danh sách tài khoản admin/mod theo username và role
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**

- Ví dụ response:
##### Thành công (mã 200):

```json
{
    "status": "success",
    "data": [
        {
            "username": "admin1",
            "display_name": "Administrator",
            "role": "admin"
        },
        {
            "username": "mod1",
            "display_name": "Moderator",
            "role": "mod"
        }
    ]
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

#### Thêm tài khoản admin/mod
`/admin/user`
- Request method: `POST`
- Thêm tài khoản mới vào hệ thống, cấp quyền admin/mod cho tài khoản đó
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Yêu cầu request body:

|Key|Value|Ghi chú|
|:--|:----|:------|
|`display_name`|Tên hiển thị|
|`username`|Tên người dùng|Viết liền không dấu, không được kèm chữ hoa và ký tự đặc biệt|
|`password`|Mật khẩu|Tối thiểu 8 ký tự|
|`role`|Vai trò|`admin` hoặc `mod`|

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

#### Thay đổi quyền tài khoản admin/mod
`/admin/user`
- Request method: `PUT`
- Chỉnh sửa trạng thái quyền của tài khoản thành `admin` hoặc `mod` 
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**
- Trường hợp không tìm thấy tài khoản, trả về thông báo **Không tìm thấy**, mã **404**
- Yêu cầu request body:

|Key|Value|Ghi chú|
|:--|:----|:------|
|`username`|Tên người dùng|
|`role`|Vai trò|`admin` hoặc `mod`|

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
    "msg": "Không có tài khoản"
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

