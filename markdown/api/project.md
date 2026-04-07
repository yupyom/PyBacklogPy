# Project（プロジェクト）

`pybacklogpy.Project` モジュール — プロジェクトの管理

```python
from pybacklogpy.Project import Project, ProjectTeam
```

## Project クラス

### add_project / get_project / update_project / delete_project

プロジェクトの CRUD 操作です。

| メソッド | API | 説明 |
|:---|:---|:---|
| `get_project(project_id_or_key)` | `GET /api/v2/projects/:projectIdOrKey` | プロジェクト情報の取得 |
| `delete_project(project_id_or_key)` | `DELETE /api/v2/projects/:projectIdOrKey` | プロジェクトの削除 |

---

### add_project

プロジェクトを追加します。

- **API**: `POST /api/v2/projects`
- **ドキュメント**: [add-project](https://developer.nulab.com/ja/docs/backlog/api/2/add-project/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `name` | `str` | :white_check_mark: | プロジェクト名 |
| `key` | `str` | :white_check_mark: | プロジェクトキー |
| `chart_enabled` | `bool` | :white_check_mark: | チャートを使用するか |
| `subtasking_enabled` | `bool` | :white_check_mark: | サブタスクを使用するか |
| `text_formatting_rule` | `str` | :white_check_mark: | テキスト整形ルール（`"backlog"` / `"markdown"`） |
| `project_leader_can_edit_project_leader` | `bool` | | プロジェクト管理者がプロジェクト管理者を変更できるか |

---

### update_project

プロジェクト情報を更新します。

- **API**: `PATCH /api/v2/projects/:projectIdOrKey`
- **ドキュメント**: [update-project](https://developer.nulab.com/ja/docs/backlog/api/2/update-project/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `name` | `str` | | プロジェクト名 |
| `key` | `str` | | プロジェクトキー |
| `chart_enabled` | `bool` | | チャートを使用するか |
| `subtasking_enabled` | `bool` | | サブタスクを使用するか |
| `text_formatting_rule` | `str` | | テキスト整形ルール |
| `archived` | `bool` | | アーカイブするか |
| `project_leader_can_edit_project_leader` | `bool` | | プロジェクト管理者がプロジェクト管理者を変更できるか |

---

### get_project_list

プロジェクト一覧を取得します。

- **API**: `GET /api/v2/projects`

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `archived` | `bool` | | アーカイブされたプロジェクトを含めるか |
| `all_` | `bool` | | 全てのプロジェクトを取得するか |

```python
response = project.get_project_list(archived=False)
```

---

### get_project_icon

プロジェクトアイコンを取得します。

- **API**: `GET /api/v2/projects/:projectIdOrKey/image`
- **戻り値**: `Tuple[str, Response]`

---

### get_project_recent_updates

プロジェクトの最近の活動を取得します。

- **API**: `GET /api/v2/projects/:projectIdOrKey/activities`

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `activity_type_id` | `List[int]` | | type(1-17) |
| `min_id` / `max_id` | `int` | | ID範囲 |
| `count` | `int` | | 取得上限(1-100)。デフォルト: 20 |
| `order` | `str` | | `"asc"` / `"desc"`（デフォルト） |

---

### ユーザー管理

| メソッド | API | 説明 |
|:---|:---|:---|
| `get_project_user_list(project_id_or_key)` | `GET .../users` | プロジェクトユーザー一覧 |
| `add_project_user(project_id_or_key, user_id)` | `POST .../users` | ユーザーの追加 |
| `delete_project_user(project_id_or_key, user_id)` | `DELETE .../users` | ユーザーの削除 |

---

### 管理者管理

| メソッド | API | 説明 |
|:---|:---|:---|
| `get_list_of_project_administrators(project_id_or_key)` | `GET .../administrators` | 管理者一覧 |
| `add_project_administrator(project_id_or_key, user_id)` | `POST .../administrators` | 管理者の追加 |
| `delete_project_administrator(project_id_or_key, user_id)` | `DELETE .../administrators` | 管理者の削除 |

---

### get_status_list_of_project

プロジェクトの状態一覧を取得します。

- **API**: `GET /api/v2/projects/:projectIdOrKey/statuses`
- **ドキュメント**: [get-status-list-of-project](https://developer.nulab.com/ja/docs/backlog/api/2/get-status-list-of-project/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |

```python
response = project.get_status_list_of_project('PROJECT')
```

---

## ProjectTeam クラス

チーム管理とディスク使用量の取得を行います。

| メソッド | API | 説明 |
|:---|:---|:---|
| `get_project_team_list(project_id_or_key)` | `GET .../teams` | チーム一覧 |
| `add_project_team(project_id_or_key, team_id)` | `POST .../teams` | チームの追加 |
| `delete_project_team(project_id_or_key, team_id)` | `DELETE .../teams` | チームの削除 |
| `get_project_disk_usage(project_id_or_key)` | `GET .../diskUsage` | ディスク使用量 |
