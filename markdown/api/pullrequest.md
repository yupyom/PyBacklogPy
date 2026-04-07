# PullRequest（プルリクエスト）

`pybacklogpy.PullRequest` モジュール — プルリクエストの管理

```python
from pybacklogpy.PullRequest import PullRequest, PullRequestAttachment, PullRequestComment
```

## PullRequest クラス

| メソッド | API | 説明 |
|:---|:---|:---|
| `get_pull_request_list(project_id_or_key, repo_id_or_name, ...)` | `GET .../pullRequests` | プルリクエスト一覧 |
| `get_number_of_pull_requests(project_id_or_key, repo_id_or_name, ...)` | `GET .../pullRequests/count` | プルリクエスト数 |
| `get_pull_request(project_id_or_key, repo_id_or_name, number)` | `GET .../pullRequests/:number` | プルリクエスト取得 |
| `add_pull_request(project_id_or_key, repo_id_or_name, ...)` | `POST .../pullRequests` | プルリクエスト追加 |
| `update_pull_request(project_id_or_key, repo_id_or_name, number, ...)` | `PATCH .../pullRequests/:number` | プルリクエスト更新 |

### 使用例

```python
pr = PullRequest(config)
response = pr.get_pull_request_list(
    project_id_or_key='PROJECT',
    repo_id_or_name='my-repo',
    status_id=[1, 2]  # Open, Closed
)
```

---

## PullRequestAttachment クラス

| メソッド | API | 説明 |
|:---|:---|:---|
| `get_list_of_pull_request_attachment(...)` | `GET .../attachments` | 添付ファイル一覧 |
| `download_pull_request_attachment(...)` | `GET .../attachments/:id` | ダウンロード（Tuple） |
| `delete_pull_request_attachments(...)` | `DELETE .../attachments/:id` | 添付ファイル削除 |

---

## PullRequestComment クラス

| メソッド | API | 説明 |
|:---|:---|:---|
| `get_pull_request_comment(...)` | `GET .../comments` | コメント一覧 |
| `add_pull_request_comment(...)` | `POST .../comments` | コメント追加 |
| `get_number_of_pull_request_comments(...)` | `GET .../comments/count` | コメント数 |
| `update_pull_request_comment_information(...)` | `PATCH .../comments/:id` | コメント更新 |
