# Issue（課題）

`pybacklogpy.Issue` モジュール — 課題・コメント・添付ファイル・共有ファイル・種別の管理

```python
from pybacklogpy.Issue import Issue, IssueAttachment, IssueComment, IssueSharedFile, IssueType
```

## Issue クラス

### get_issue_list

課題一覧を取得します。多数のフィルタパラメータを利用できます。

- **API**: `GET /api/v2/issues`
- **ドキュメント**: [get-issue-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-issue-list/)

主な引数:

| 引数 | 型 | 説明 |
|:---|:---|:---|
| `project_id` | `List[int]` | プロジェクトID |
| `issue_type_id` | `List[int]` | 種別ID |
| `status_id` | `List[int]` | 状態ID |
| `priority_id` | `List[int]` | 優先度ID |
| `assignee_id` | `List[int]` | 担当者ID |
| `keyword` | `str` | 検索キーワード |
| `count` | `int` | 取得上限(1-100) |
| `order` | `str` | `"asc"` / `"desc"` |

```python
response = issue.get_issue_list(
    project_id=[12345],
    status_id=[1, 2],
    count=50
)
```

---

### count_issue

課題数を取得します。`get_issue_list` と同じフィルタパラメータを使用できます。

- **API**: `GET /api/v2/issues/count`
- **ドキュメント**: [count-issue](https://developer.nulab.com/ja/docs/backlog/api/2/count-issue/)

---

### get_issue

課題情報を取得します。

- **API**: `GET /api/v2/issues/:issueIdOrKey`

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |

```python
response = issue.get_issue('PROJECT-123')
```

---

### add_issue

課題を追加します。

- **API**: `POST /api/v2/issues`
- **ドキュメント**: [add-issue](https://developer.nulab.com/ja/docs/backlog/api/2/add-issue/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id` | `int` | :white_check_mark: | プロジェクトID |
| `summary` | `str` | :white_check_mark: | 課題の件名 |
| `issue_type_id` | `int` | :white_check_mark: | 種別ID |
| `priority_id` | `int` | :white_check_mark: | 優先度ID |
| `description` | `str` | | 課題の詳細 |
| `start_date` | `str` | | 開始日 (yyyy-MM-dd) |
| `due_date` | `str` | | 期限日 (yyyy-MM-dd) |
| `assignee_id` | `int` | | 担当者ID |
| `category_id` | `List[int]` | | カテゴリーID |
| `version_id` | `List[int]` | | 発生バージョンID |
| `milestone_id` | `List[int]` | | マイルストーンID |
| `notified_user_id` | `List[int]` | | 通知を受けるユーザーID |
| `attachment_id` | `List[int]` | | 添付ファイルID |

---

### update_issue

課題情報を更新します。`add_issue` と同等のパラメータが利用可能です。

- **API**: `PATCH /api/v2/issues/:issueIdOrKey`
- **ドキュメント**: [update-issue](https://developer.nulab.com/ja/docs/backlog/api/2/update-issue/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |
| `summary` | `str` | | 課題の件名 |
| `description` | `str` | | 課題の詳細 |
| `status_id` | `int` | | 状態ID |
| `resolution_id` | `int` | | 完了理由ID |
| `assignee_id` | `int` | | 担当者ID |
| `comment` | `str` | | コメント |

---

### get_issue_participant_list

課題の参加者一覧を取得します。

- **API**: `GET /api/v2/issues/:issueIdOrKey/participants`
- **ドキュメント**: [get-issue-participant-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-issue-participant-list/)
- **エイリアス**: `get_issue_participants`

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |

```python
response = issue.get_issue_participant_list('PROJECT-123')
# エイリアス
response = issue.get_issue_participants('PROJECT-123')
```

---

### delete_issue

課題を削除します。

- **API**: `DELETE /api/v2/issues/:issueIdOrKey`
- **ドキュメント**: [delete-issue](https://developer.nulab.com/ja/docs/backlog/api/2/delete-issue/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |

---

## IssueAttachment クラス

課題の添付ファイルを管理します。

### get_list_of_issue_attachments

課題の添付ファイル一覧を取得します。

- **API**: `GET /api/v2/issues/:issueIdOrKey/attachments`
- **ドキュメント**: [get-list-of-issue-attachments](https://developer.nulab.com/ja/docs/backlog/api/2/get-list-of-issue-attachments/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |

---

### get_issue_attachment

課題の添付ファイルをダウンロードします。

- **API**: `GET /api/v2/issues/:issueIdOrKey/attachments/:attachmentId`
- **ドキュメント**: [get-issue-attachment](https://developer.nulab.com/ja/docs/backlog/api/2/get-issue-attachment/)
- **戻り値**: `Tuple[str, Response]`（保存先パス, レスポンス）

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |
| `attachment_id` | `int` | :white_check_mark: | 添付ファイルのID |

---

### delete_issue_attachment

課題の添付ファイルを削除します。

- **API**: `DELETE /api/v2/issues/:issueIdOrKey/attachments/:attachmentId`
- **ドキュメント**: [delete-issue-attachment](https://developer.nulab.com/ja/docs/backlog/api/2/delete-issue-attachment/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |
| `attachment_id` | `int` | :white_check_mark: | 添付ファイルのID |

---

## IssueComment クラス

課題コメントを管理します。

### get_comment_list

課題コメント一覧を取得します。

- **API**: `GET /api/v2/issues/:issueIdOrKey/comments`
- **ドキュメント**: [get-comment-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-comment-list/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |
| `min_id` | `int` | | 最小ID |
| `max_id` | `int` | | 最大ID |
| `count` | `int` | | 取得上限(1-100)。デフォルト: 20 |
| `order` | `str` | | `"asc"` / `"desc"`（デフォルト） |

```python
comment = IssueComment(config)
response = comment.get_comment_list('PROJECT-123', count=50)
```

---

### add_comment

課題コメントを追加します。

- **API**: `POST /api/v2/issues/:issueIdOrKey/comments`
- **ドキュメント**: [add-comment](https://developer.nulab.com/ja/docs/backlog/api/2/add-comment/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |
| `content` | `str` | :white_check_mark: | コメントの本文 |
| `notified_user_id` | `List[int]` | | 通知を受けるユーザーのID |
| `attachment_id` | `List[int]` | | 添付ファイルの送信APIが返すID |

```python
response = comment.add_comment(
    issue_id_or_key='PROJECT-123',
    content='コメントの内容',
    notified_user_id=[12345]
)
```

---

### get_comment

課題コメント情報を取得します。

- **API**: `GET /api/v2/issues/:issueIdOrKey/comments/:commentId`
- **ドキュメント**: [get-comment](https://developer.nulab.com/ja/docs/backlog/api/2/get-comment/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |
| `comment_id` | `int` | :white_check_mark: | コメントのID |

---

### update_comment

課題コメント情報を更新します。

- **API**: `PATCH /api/v2/issues/:issueIdOrKey/comments/:commentId`
- **ドキュメント**: [update-comment](https://developer.nulab.com/ja/docs/backlog/api/2/update-comment/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |
| `comment_id` | `int` | :white_check_mark: | コメントのID |
| `content` | `str` | | コメントの本文 |

---

### delete_comment

課題コメントを削除します。

- **API**: `DELETE /api/v2/issues/:issueIdOrKey/comments/:commentId`
- **ドキュメント**: [delete-comment](https://developer.nulab.com/ja/docs/backlog/api/2/delete-comment/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |
| `comment_id` | `int` | :white_check_mark: | コメントのID |

---

### count_comment

課題コメント数を取得します。

- **API**: `GET /api/v2/issues/:issueIdOrKey/comments/count`
- **ドキュメント**: [count-comment](https://developer.nulab.com/ja/docs/backlog/api/2/count-comment/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |

---

### get_list_of_comment_notifications

課題コメントのお知らせ一覧を取得します。

- **API**: `GET /api/v2/issues/:issueIdOrKey/comments/:commentId/notifications`
- **ドキュメント**: [get-list-of-comment-notifications](https://developer.nulab.com/ja/docs/backlog/api/2/get-list-of-comment-notifications/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |
| `comment_id` | `int` | :white_check_mark: | コメントのID |

---

### add_comment_notification

課題コメントにお知らせを追加します。

- **API**: `POST /api/v2/issues/:issueIdOrKey/comments/:commentId/notifications`
- **ドキュメント**: [add-comment-notification](https://developer.nulab.com/ja/docs/backlog/api/2/add-comment-notification/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |
| `comment_id` | `int` | :white_check_mark: | コメントのID |
| `notified_user_id` | `List[int]` | | 通知を受けるユーザーのID |

---

## IssueSharedFile クラス

課題の共有ファイルを管理します。

### get_list_of_linked_shared_files

課題の共有ファイル一覧を取得します。

- **API**: `GET /api/v2/issues/:issueIdOrKey/sharedFiles`
- **ドキュメント**: [get-list-of-linked-shared-files](https://developer.nulab.com/ja/docs/backlog/api/2/get-list-of-linked-shared-files/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |

---

### link_shared_files_to_issue

課題に共有ファイルをリンクします。

- **API**: `POST /api/v2/issues/:issueIdOrKey/sharedFiles`
- **ドキュメント**: [link-shared-files-to-issue](https://developer.nulab.com/ja/docs/backlog/api/2/link-shared-files-to-issue/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |
| `file_id` | `List[int]` | :white_check_mark: | 共有ファイルのID |

---

### remove_link_to_shared_file_from_issue

課題の共有ファイルのリンクを解除します。

- **API**: `DELETE /api/v2/issues/:issueIdOrKey/sharedFiles/:sharedFileId`
- **ドキュメント**: [remove-link-to-shared-file-from-issue](https://developer.nulab.com/ja/docs/backlog/api/2/remove-link-to-shared-file-from-issue/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `issue_id_or_key` | `str` | :white_check_mark: | 課題IDまたは課題キー |
| `shared_file_id` | `int` | :white_check_mark: | 共有ファイルのID |

---

## IssueType クラス

課題の種別を管理します。

### get_issue_type_list

種別一覧を取得します。

- **API**: `GET /api/v2/projects/:projectIdOrKey/issueTypes`
- **ドキュメント**: [get-issue-type-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-issue-type-list/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |

---

### add_issue_type

種別を追加します。

- **API**: `POST /api/v2/projects/:projectIdOrKey/issueTypes`
- **ドキュメント**: [add-issue-type](https://developer.nulab.com/ja/docs/backlog/api/2/add-issue-type/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `name` | `str` | :white_check_mark: | 種別の名前 |
| `color` | `str` | :white_check_mark: | 種別の背景色 |

!!! info "color に指定できる値"
    `"#e30000"` `"#990000"` `"#934981"` `"#814fbc"` `"#2779ca"` `"#007e9a"` `"#7ea800"` `"#ff9200"` `"#ff3265"` `"#666665"`

---

### update_issue_type

種別情報を更新します。

- **API**: `PATCH /api/v2/projects/:projectIdOrKey/issueTypes/:issueTypeId`
- **ドキュメント**: [update-issue-type](https://developer.nulab.com/ja/docs/backlog/api/2/update-issue-type/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `issue_id` | `int` | :white_check_mark: | 種別のID |
| `name` | `str` | | 種別の名前 |
| `color` | `str` | | 種別の背景色 |

---

### delete_issue_type

種別を削除します。紐づく課題は別の種別に付け替えられます。

- **API**: `DELETE /api/v2/projects/:projectIdOrKey/issueTypes/:issueTypeId`
- **ドキュメント**: [delete-issue-type](https://developer.nulab.com/ja/docs/backlog/api/2/delete-issue-type/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `issue_id` | `int` | :white_check_mark: | 種別のID |
| `substitute_issue_type_id` | `int` | :white_check_mark: | 紐づく課題を付け替える先の種別のID |
