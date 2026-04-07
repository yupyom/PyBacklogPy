# Space（スペース）

`pybacklogpy.Space` モジュール — スペース情報の取得・管理

```python
from pybacklogpy.Space import Space
```

## Space クラス

### get_space

スペース情報を取得します。

- **API**: `GET /api/v2/space`
- **ドキュメント**: [get-space](https://developer.nulab.com/ja/docs/backlog/api/2/get-space/)

```python
response = space.get_space()
```

---

### get_recent_updates

スペースの最近の活動を取得します。

- **API**: `GET /api/v2/space/activities`
- **ドキュメント**: [get-recent-updates](https://developer.nulab.com/ja/docs/backlog/api/2/get-recent-updates/)
- **エイリアス**: `get_space_activities`

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `activity_type_id` | `List[int]` | | type(1-17) |
| `min_id` | `int` | | 最小ID |
| `max_id` | `int` | | 最大ID |
| `count` | `int` | | 取得上限(1-100)。デフォルト: 20 |
| `order` | `str` | | `"asc"` / `"desc"`（デフォルト） |

```python
response = space.get_recent_updates(count=50, order='desc')
```

---

### get_space_logo

スペースのロゴ画像を取得します。

- **API**: `GET /api/v2/space/image`
- **ドキュメント**: [get-space-logo](https://developer.nulab.com/ja/docs/backlog/api/2/get-space-logo/)
- **戻り値**: `Tuple[str, Response]`（保存先パス, レスポンス）

```python
filepath, response = space.get_space_logo()
```

---

### get_space_notification

スペースのお知らせを取得します。

- **API**: `GET /api/v2/space/notification`
- **ドキュメント**: [get-space-notification](https://developer.nulab.com/ja/docs/backlog/api/2/get-space-notification/)

```python
response = space.get_space_notification()
```

---

### update_space_notification

スペースのお知らせを更新します。

- **API**: `PUT /api/v2/space/notification`
- **ドキュメント**: [update-space-notification](https://developer.nulab.com/ja/docs/backlog/api/2/update-space-notification/)
- **エイリアス**: `put_space_notification`

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `content` | `str` | :white_check_mark: | お知らせの内容 |

```python
response = space.update_space_notification(content="メンテナンスのお知らせ")
```

---

### get_space_disk_usage

スペースのディスク使用量を取得します。

- **API**: `GET /api/v2/space/diskUsage`
- **ドキュメント**: [get-space-disk-usage](https://developer.nulab.com/ja/docs/backlog/api/2/get-space-disk-usage/)

```python
response = space.get_space_disk_usage()
```
