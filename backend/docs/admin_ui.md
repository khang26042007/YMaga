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
- Yêu cầu xác thực người dùng bằng `access-token` chứa trong cookie
- Trường hợp xác thực thất bại, trả về thông báo **Lỗi xác thực**, mã **401**

- Ví dụ response:
##### Thành công (mã 200):

```json
{
    "status": "success",
    "data": {
        
    }
}
```

##### Lỗi xác thực (mã 401):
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

