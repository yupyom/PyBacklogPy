# Watch（ウォッチ）

`pybacklogpy.Watch` モジュール — ウォッチの管理

```python
from pybacklogpy.Watch import Watch
```

## Watch クラス

### get_watching_list

ウォッチ一覧を取得します。

- **API**: `GET /api/v2/users/:userId/watchings`
- **ドキュメント**: [get-watching-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-watching-list/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `user_id` | `int` | :white_check_mark: | ユーザーのID |
| `order` | `str` | | `"asc"` / `"desc"`（デフォルト） |
| `sort` | `str` | | ソート属性: `"created"` / `"updated"` / `"issueUpdated"`（デフォルト） |
| `count` | `int` | | 取得上限(1-100)。デフォルト: 20 |
| `offset` | `int` | | オフセット |
| `resource_already_read` | `bool` | | true: 既読 / false: 未読 / 未指定: 両方 |
| `issue_id` | `List[int]` | | 課題のID |

```python
watch = Watch(config)
response = watch.get_watching_list(user_id=12345, count=50)
```

---

### count_watching

ウォッチ数を取得します。

- **API**: `GET /api/v2/users/:userId/watchings/count`
- **ドキュメント**: [count-watching](https://developer.nulab.com/ja/docs/backlog/api/2/count-watching/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `user_id` | `int` | :white_check_mark: | ユーザーのID |
| `resource_already_read` | `bool` | | true: 既読 / false: 未読 / 未指定: 両方 |
| `already_read` | `bool` | | ウォッチメニュー表示後に更新されたかどうか |

```python
response = watch.count_watching(user_id=12345)
```

---

### get_watching

ウォッチ情報を取得します。

- **API**: `GET /api/v2/watchings/:watchingId`
- **ドキュメント**: [get-watching](https://developer.nulab.com/ja/docs/backlog/api/2/get-watching/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `watching_id` | `int` | :white_check_mark: | ウォッチのID |

---

### add_watching

ウォッチを追加します。

- **API**: `POST /api/v2/watchings`
- **ドキュメント**: [add-watching](https://developer.nulab.com/ja/docs/backlog/api/2/add-watching/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題のID または 課題キー |
| `note` | `str` | | メモ |

```python
response = watch.add_watching(issue_id_or_key='PROJECT-123')
```

---

### update_watching

ウォッチを更新します。

- **API**: `PATCH /api/v2/watchings/:watchingId`
- **ドキュメント**: [update-watching](https://developer.nulab.com/ja/docs/backlog/api/2/update-watching/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `watching_id` | `int` | :white_check_mark: | ウォッチのID |
| `note` | `str` | | メモ |

```python
response = watch.update_watching(watching_id=99999, note='更新メモ')
```

---

### delete_watching

ウォッチを削除します。

- **API**: `DELETE /api/v2/watchings/:watchingId`
- **ドキュメント**: [delete-watching](https://developer.nulab.com/ja/docs/backlog/api/2/delete-watching/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `watching_id` | `int` | :white_check_mark: | ウォッチのID |

---

### mark_watching_as_read

ウォッチを既読にします。

- **API**: `POST /api/v2/watchings/:watchingId/markAsRead`
- **ドキュメント**: [mark-watching-as-read](https://developer.nulab.com/ja/docs/backlog/api/2/mark-watching-as-read/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `watching_id` | `int` | :white_check_mark: | ウォッチのID |

```python
response = watch.mark_watching_as_read(watching_id=99999)
```
