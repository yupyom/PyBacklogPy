# User（ユーザー）

`pybacklogpy.User` モジュール — ユーザー情報の取得・管理

```python
from pybacklogpy.User import User
```

## User クラス

### get_user_list

ユーザー一覧を取得します。

- **API**: `GET /api/v2/users`
- **ドキュメント**: [get-user-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-user-list/)

```python
response = user.get_user_list()
```

---

### get_user

ユーザー情報を取得します。

- **API**: `GET /api/v2/users/:userId`
- **ドキュメント**: [get-user](https://developer.nulab.com/ja/docs/backlog/api/2/get-user/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `user_id` | `int` | :white_check_mark: | ユーザーのID |

```python
response = user.get_user(user_id=12345)
```

---

### get_own_user

認証ユーザー情報を取得します。

- **API**: `GET /api/v2/users/myself`
- **ドキュメント**: [get-own-user](https://developer.nulab.com/ja/docs/backlog/api/2/get-own-user/)

```python
response = user.get_own_user()
```

---

### get_user_icon

ユーザーアイコンを取得します。

- **API**: `GET /api/v2/users/:userId/icon`
- **ドキュメント**: [get-user-icon](https://developer.nulab.com/ja/docs/backlog/api/2/get-user-icon/)
- **戻り値**: `Tuple[str, Response]`

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `user_id` | `int` | :white_check_mark: | ユーザーのID |

```python
filepath, response = user.get_user_icon(user_id=12345)
```

---

### get_user_recent_updates

ユーザーの最近の活動を取得します。

- **API**: `GET /api/v2/users/:userId/activities`
- **ドキュメント**: [get-user-recent-updates](https://developer.nulab.com/ja/docs/backlog/api/2/get-user-recent-updates/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `user_id` | `int` | :white_check_mark: | ユーザーのID |
| `activity_type_id` | `List[int]` | | type(1-17) |
| `min_id` | `int` | | 最小ID |
| `max_id` | `int` | | 最大ID |
| `count` | `int` | | 取得上限(1-100)。デフォルト: 20 |
| `order` | `str` | | `"asc"` / `"desc"`（デフォルト） |

```python
response = user.get_user_recent_updates(user_id=12345, count=50)
```

---

### count_user_received_stars

ユーザーの受け取ったスターの数を取得します。

- **API**: `GET /api/v2/users/:userId/stars/count`
- **ドキュメント**: [count-user-received-stars](https://developer.nulab.com/ja/docs/backlog/api/2/count-user-received-stars/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `user_id` | `int` | :white_check_mark: | ユーザーのID |
| `since` | `str` | | カウント開始日 (yyyy-MM-dd) |
| `until` | `str` | | カウント終了日 (yyyy-MM-dd) |

```python
response = user.count_user_received_stars(user_id=12345, since='2025-01-01')
```

---

### get_received_star_list

ユーザーの受け取ったスター一覧を取得します。

- **API**: `GET /api/v2/users/:userId/stars`
- **ドキュメント**: [get-received-star-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-received-star-list/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `user_id` | `int` | :white_check_mark: | ユーザーのID |
| `min_id` | `int` | | 最小ID |
| `max_id` | `int` | | 最大ID |
| `count` | `int` | | 取得上限(1-100)。デフォルト: 20 |
| `order` | `str` | | `"asc"` / `"desc"`（デフォルト） |

---

### get_list_of_recently_viewed_issues

自分が最近見た課題一覧を取得します。

- **API**: `GET /api/v2/users/myself/recentlyViewedIssues`
- **ドキュメント**: [get-list-of-recently-viewed-issues](https://developer.nulab.com/ja/docs/backlog/api/2/get-list-of-recently-viewed-issues/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `order` | `str` | | `"asc"` / `"desc"`（デフォルト） |
| `offset` | `int` | | オフセット |
| `count` | `int` | | 取得上限(1-100)。デフォルト: 20 |

---

### get_list_of_recently_viewed_projects

自分が最近見たプロジェクト一覧を取得します。

- **API**: `GET /api/v2/users/myself/recentlyViewedProjects`
- **ドキュメント**: [get-list-of-recently-viewed-projects](https://developer.nulab.com/ja/docs/backlog/api/2/get-list-of-recently-viewed-projects/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `order` | `str` | | `"asc"` / `"desc"`（デフォルト） |
| `offset` | `int` | | オフセット |
| `count` | `int` | | 取得上限(1-100)。デフォルト: 20 |

---

### get_list_of_recently_viewed_wikis

自分が最近見た Wiki 一覧を取得します。

- **API**: `GET /api/v2/users/myself/recentlyViewedWikis`
- **ドキュメント**: [get-list-of-recently-viewed-wikis](https://developer.nulab.com/ja/docs/backlog/api/2/get-list-of-recently-viewed-wikis/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `order` | `str` | | `"asc"` / `"desc"`（デフォルト） |
| `offset` | `int` | | オフセット |
| `count` | `int` | | 取得上限(1-100)。デフォルト: 20 |

---

### add_user

ユーザーを追加します。

- **API**: `POST /api/v2/users`
- **ドキュメント**: [add-user](https://developer.nulab.com/ja/docs/backlog/api/2/add-user/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `user_id` | `str` | :white_check_mark: | ユーザーID（ログインID） |
| `password` | `str` | :white_check_mark: | パスワード |
| `name` | `str` | :white_check_mark: | ユーザー名 |
| `mail_address` | `str` | :white_check_mark: | メールアドレス |
| `role_type` | `int` | :white_check_mark: | 権限（1-6） |

!!! info "role_type の値"
    | 値 | 権限 |
    |:---:|:---|
    | 1 | 管理者 |
    | 2 | 一般ユーザー |
    | 3 | レポーター |
    | 4 | ビューワー |
    | 5 | ゲストレポーター |
    | 6 | ゲストビューワー |

---

### update_user

ユーザー情報を更新します。

- **API**: `PATCH /api/v2/users/:userId`
- **ドキュメント**: [update-user](https://developer.nulab.com/ja/docs/backlog/api/2/update-user/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `user_id` | `int` | :white_check_mark: | ユーザーのID |
| `password` | `str` | | パスワード |
| `name` | `str` | | ユーザー名 |
| `mail_address` | `str` | | メールアドレス |
| `role_type` | `int` | | 権限（1-6） |

---

### delete_user

ユーザーを削除します。

- **API**: `DELETE /api/v2/users/:userId`
- **ドキュメント**: [delete-user](https://developer.nulab.com/ja/docs/backlog/api/2/delete-user/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `user_id` | `int` | :white_check_mark: | ユーザーのID |

---

### add_recently_viewed_issue

自分が最近見た課題を追加します。

- **API**: `POST /api/v2/users/myself/recentlyViewedIssues`
- **ドキュメント**: [add-recently-viewed-issue](https://developer.nulab.com/ja/docs/backlog/api/2/add-recently-viewed-issue/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題のIDまたは課題キー |

---

### add_recently_viewed_wiki

自分が最近見た Wiki を追加します。

- **API**: `POST /api/v2/users/myself/recentlyViewedWikis`
- **ドキュメント**: [add-recently-viewed-wiki](https://developer.nulab.com/ja/docs/backlog/api/2/add-recently-viewed-wiki/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `wiki_id` | `int` | :white_check_mark: | WikiページのID |
