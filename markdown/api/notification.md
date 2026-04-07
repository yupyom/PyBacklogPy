# Notification（お知らせ）

`pybacklogpy.Notification` モジュール — お知らせの管理

```python
from pybacklogpy.Notification import Notification
```

## Notification クラス

### get_notification

お知らせ一覧を取得します。

- **API**: `GET /api/v2/notifications`
- **ドキュメント**: [get-notification](https://developer.nulab.com/ja/docs/backlog/api/2/get-notification/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `min_id` | `int` | | 最小ID |
| `max_id` | `int` | | 最大ID |
| `count` | `int` | | 取得上限(1-100)。デフォルト: 20 |
| `order` | `str` | | `"asc"` / `"desc"`（デフォルト） |
| `sender_id` | `int` | | 送信者のユーザーID |

---

### count_notification

お知らせの未読件数を取得します。

- **API**: `GET /api/v2/notifications/count`
- **ドキュメント**: [count-notification](https://developer.nulab.com/ja/docs/backlog/api/2/count-notification/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `already_read` | `bool` | | 既読を含めるか |
| `resource_already_read` | `bool` | | リソースが既読のものを含めるか |

---

### read_notification

お知らせを既読にします。

- **API**: `POST /api/v2/notifications/:notificationId/markAsRead`
- **ドキュメント**: [read-notification](https://developer.nulab.com/ja/docs/backlog/api/2/read-notification/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `notification_id` | `int` | :white_check_mark: | お知らせのID |

---

### reset_unread_notification_count

お知らせの未読数をリセットします。

- **API**: `POST /api/v2/notifications/markAsRead`
- **ドキュメント**: [reset-unread-notification-count](https://developer.nulab.com/ja/docs/backlog/api/2/reset-unread-notification-count/)

```python
notification = Notification(config)
response = notification.reset_unread_notification_count()
```
