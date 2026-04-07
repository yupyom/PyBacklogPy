# その他のモジュール

小規模なモジュールのリファレンスをまとめています。

---

## Activity（アクティビティ）

```python
from pybacklogpy.Activity import Activity
```

### get_activity

アクティビティ情報を取得します。

- **API**: `GET /api/v2/activities/:activityId`
- **ドキュメント**: [get-activity](https://developer.nulab.com/ja/docs/backlog/api/2/get-activity/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `activity_id` | `int` | :white_check_mark: | アクティビティのID |

---

## Attachment（添付ファイル）

```python
from pybacklogpy.Attachment import Attachment
```

### post_attachment_file

添付ファイルを送信します。課題やコメントに添付する前に、このAPIでファイルをアップロードします。

- **API**: `POST /api/v2/space/attachment`
- **ドキュメント**: [post-attachment-file](https://developer.nulab.com/ja/docs/backlog/api/2/post-attachment-file/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `filepath` | `str` | :white_check_mark: | アップロードするファイルのパス |

```python
attachment = Attachment(config)
response = attachment.post_attachment_file('/path/to/file.pdf')
# レスポンスに含まれる id を課題追加等で使用
```

---

## RateLimit（レート制限）

```python
from pybacklogpy.RateLimit import RateLimit
```

### get_rate_limit

レート制限情報を取得します。

- **API**: `GET /api/v2/rateLimit`
- **ドキュメント**: [get-rate-limit](https://developer.nulab.com/ja/docs/backlog/api/2/get-rate-limit/)

```python
rate_limit = RateLimit(config)
response = rate_limit.get_rate_limit()
print(response.json())
```

---

## Category（カテゴリー）

```python
from pybacklogpy.Category import Category
```

### get_category_list

カテゴリー一覧を取得します。

- **API**: `GET /api/v2/projects/:projectIdOrKey/categories`
- **ドキュメント**: [get-category-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-category-list/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |

---

### add_category

カテゴリーを追加します。

- **API**: `POST /api/v2/projects/:projectIdOrKey/categories`
- **ドキュメント**: [add-category](https://developer.nulab.com/ja/docs/backlog/api/2/add-category/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `name` | `str` | :white_check_mark: | カテゴリー名 |

---

### update_category

カテゴリー情報を更新します。

- **API**: `PATCH /api/v2/projects/:projectIdOrKey/categories/:categoryId`
- **ドキュメント**: [update-category](https://developer.nulab.com/ja/docs/backlog/api/2/update-category/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `category_id` | `int` | :white_check_mark: | カテゴリーのID |
| `name` | `str` | | カテゴリー名 |

---

### delete_category

カテゴリーを削除します。

- **API**: `DELETE /api/v2/projects/:projectIdOrKey/categories/:categoryId`
- **ドキュメント**: [delete-category](https://developer.nulab.com/ja/docs/backlog/api/2/delete-category/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `category_id` | `int` | :white_check_mark: | カテゴリーのID |

---

## CustomField（カスタムフィールド）

```python
from pybacklogpy.CustomField import CustomField, ListTypeCustomField
```

### CustomField クラス

#### get_custom_field_list

カスタム属性一覧を取得します。

- **API**: `GET /api/v2/projects/:projectIdOrKey/customFields`
- **ドキュメント**: [get-custom-field-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-custom-field-list/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |

---

#### add_custom_field

カスタム属性を追加します。

- **API**: `POST /api/v2/projects/:projectIdOrKey/customFields`
- **ドキュメント**: [add-custom-field](https://developer.nulab.com/ja/docs/backlog/api/2/add-custom-field/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `type_id` | `int` | :white_check_mark: | カスタム属性の形式(1-6) |
| `name` | `str` | :white_check_mark: | カスタム属性の名前 |
| `applicable_issue_types` | `List[int]` | | 対象の種別ID |
| `description` | `str` | | カスタム属性の説明 |
| `required` | `bool` | | 必須かどうか |

---

#### update_custom_field

カスタム属性を更新します。

- **API**: `PATCH /api/v2/projects/:projectIdOrKey/customFields/:customFieldId`
- **ドキュメント**: [update-custom-field](https://developer.nulab.com/ja/docs/backlog/api/2/update-custom-field/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `custom_field_id` | `int` | :white_check_mark: | カスタム属性のID |
| `name` | `str` | | カスタム属性の名前 |
| `applicable_issue_types` | `List[int]` | | 対象の種別ID |
| `description` | `str` | | カスタム属性の説明 |
| `required` | `bool` | | 必須かどうか |

---

#### delete_custom_field

カスタム属性を削除します。

- **API**: `DELETE /api/v2/projects/:projectIdOrKey/customFields/:customFieldId`
- **ドキュメント**: [delete-custom-field](https://developer.nulab.com/ja/docs/backlog/api/2/delete-custom-field/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `custom_field_id` | `int` | :white_check_mark: | カスタム属性のID |

---

### ListTypeCustomField クラス

#### add_list_item_for_list_type_custom_field

リスト形式カスタム属性にリスト項目を追加します。

- **API**: `POST /api/v2/projects/:projectIdOrKey/customFields/:customFieldId/items`
- **ドキュメント**: [add-list-item-for-list-type-custom-field](https://developer.nulab.com/ja/docs/backlog/api/2/add-list-item-for-list-type-custom-field/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `custom_field_id` | `int` | :white_check_mark: | カスタム属性のID |
| `name` | `str` | :white_check_mark: | リスト項目の名前 |

---

#### update_list_item_for_list_type_custom_field

リスト形式カスタム属性のリスト項目を更新します。

- **API**: `PATCH /api/v2/projects/:projectIdOrKey/customFields/:customFieldId/items/:itemId`
- **ドキュメント**: [update-list-item-for-list-type-custom-field](https://developer.nulab.com/ja/docs/backlog/api/2/update-list-item-for-list-type-custom-field/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `custom_field_id` | `int` | :white_check_mark: | カスタム属性のID |
| `item_id` | `int` | :white_check_mark: | リスト項目のID |
| `name` | `str` | | リスト項目の名前 |

---

#### delete_list_item_for_list_type_custom_field

リスト形式カスタム属性のリスト項目を削除します。

- **API**: `DELETE /api/v2/projects/:projectIdOrKey/customFields/:customFieldId/items/:itemId`
- **ドキュメント**: [delete-list-item-for-list-type-custom-field](https://developer.nulab.com/ja/docs/backlog/api/2/delete-list-item-for-list-type-custom-field/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `custom_field_id` | `int` | :white_check_mark: | カスタム属性のID |
| `item_id` | `int` | :white_check_mark: | リスト項目のID |

---

## Licence（ライセンス）

```python
from pybacklogpy.Licence import Licence
```

### get_licence

ライセンス情報を取得します。

- **API**: `GET /api/v2/space/licence`
- **ドキュメント**: [get-licence](https://developer.nulab.com/ja/docs/backlog/api/2/get-licence/)

```python
licence = Licence(config)
response = licence.get_licence()
```

---

## Priority（優先度）

```python
from pybacklogpy.Priority import Priority
```

### get_priority_list

優先度一覧を取得します。

- **API**: `GET /api/v2/priorities`
- **ドキュメント**: [get-priority-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-priority-list/)

```python
priority = Priority(config)
response = priority.get_priority_list()
```

---

## Resolution（完了理由）

```python
from pybacklogpy.Resolution import Resolution
```

### get_resolution_list

完了理由一覧を取得します。

- **API**: `GET /api/v2/resolutions`
- **ドキュメント**: [get-resolution-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-resolution-list/)

```python
resolution = Resolution(config)
response = resolution.get_resolution_list()
```

---

## SharedFile（共有ファイル）

```python
from pybacklogpy.SharedFile import SharedFile
```

### get_list_of_shared_files

共有ファイル一覧を取得します。

- **API**: `GET /api/v2/projects/:projectIdOrKey/files/metadata/:path`
- **ドキュメント**: [get-list-of-shared-files](https://developer.nulab.com/ja/docs/backlog/api/2/get-list-of-shared-files/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `path` | `str` | :white_check_mark: | ディレクトリのパス |
| `order` | `str` | | `"asc"` / `"desc"`（デフォルト） |
| `offset` | `int` | | オフセット |
| `count` | `int` | | 取得上限(1-100)。デフォルト: 20 |
| `sort` | `str` | | ソート属性 |

---

### get_file

共有ファイルをダウンロードします。

- **API**: `GET /api/v2/projects/:projectIdOrKey/files/:sharedFileId`
- **ドキュメント**: [get-file](https://developer.nulab.com/ja/docs/backlog/api/2/get-file/)
- **戻り値**: `Tuple[str, Response]`（保存先パス, レスポンス）

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | | プロジェクトのIDまたはキー |
| `shared_file_id` | `int` | | 共有ファイルのID |

---

## Status（状態）

```python
from pybacklogpy.Status import Status
```

### add_status

プロジェクトに状態を追加します。

- **API**: `POST /api/v2/projects/:projectIdOrKey/statuses`
- **ドキュメント**: [add-status](https://developer.nulab.com/ja/docs/backlog/api/2/add-status/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `name` | `str` | :white_check_mark: | 状態の名前 |
| `color` | `str` | :white_check_mark: | 状態の色 |

---

### update_status

状態情報を更新します。

- **API**: `PATCH /api/v2/projects/:projectIdOrKey/statuses/:statusId`
- **ドキュメント**: [update-status](https://developer.nulab.com/ja/docs/backlog/api/2/update-status/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `status_id` | `int` | :white_check_mark: | 状態のID |
| `name` | `str` | | 状態の名前 |
| `color` | `str` | | 状態の色 |

---

### delete_status

状態を削除します。紐づく課題は別の状態に付け替えられます。

- **API**: `DELETE /api/v2/projects/:projectIdOrKey/statuses/:statusId`
- **ドキュメント**: [delete-status](https://developer.nulab.com/ja/docs/backlog/api/2/delete-status/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `status_id` | `int` | :white_check_mark: | 状態のID |
| `substitute_status_id` | `int` | :white_check_mark: | 付け替え先の状態のID |

---

### update_order_of_status

状態の表示順を更新します。

- **API**: `PATCH /api/v2/projects/:projectIdOrKey/statuses/updateDisplayOrder`
- **ドキュメント**: [update-order-of-status](https://developer.nulab.com/ja/docs/backlog/api/2/update-order-of-status/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `status_id` | `List[int]` | :white_check_mark: | 並び替える状態のID配列 |

---

## Team（チーム）

```python
from pybacklogpy.Team import Team
```

### get_list_of_teams

チーム一覧を取得します。

- **API**: `GET /api/v2/teams`
- **ドキュメント**: [get-list-of-teams](https://developer.nulab.com/ja/docs/backlog/api/2/get-list-of-teams/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `order` | `str` | | `"asc"` / `"desc"`（デフォルト） |
| `offset` | `int` | | オフセット |
| `count` | `int` | | 取得上限(1-100)。デフォルト: 20 |

---

### get_team

チーム情報を取得します。

- **API**: `GET /api/v2/teams/:teamId`
- **ドキュメント**: [get-team](https://developer.nulab.com/ja/docs/backlog/api/2/get-team/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `team_id` | `int` | :white_check_mark: | チームのID |

---

### add_team

チームを追加します。

- **API**: `POST /api/v2/teams`
- **ドキュメント**: [add-team](https://developer.nulab.com/ja/docs/backlog/api/2/add-team/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `name` | `str` | :white_check_mark: | チーム名 |
| `members` | `List[int]` | | チームに含めるユーザーID |

---

### update_team

チーム情報を更新します。

- **API**: `PATCH /api/v2/teams/:teamId`
- **ドキュメント**: [update-team](https://developer.nulab.com/ja/docs/backlog/api/2/update-team/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `team_id` | `int` | :white_check_mark: | チームのID |
| `name` | `str` | | チーム名 |
| `members` | `List[int]` | | チームに含めるユーザーID |

---

### delete_team

チームを削除します。

- **API**: `DELETE /api/v2/teams/:teamId`
- **ドキュメント**: [delete-team](https://developer.nulab.com/ja/docs/backlog/api/2/delete-team/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `team_id` | `int` | :white_check_mark: | チームのID |

---

### get_team_icon

チームアイコンを取得します。

- **API**: `GET /api/v2/teams/:teamId/icon`
- **ドキュメント**: [get-team-icon](https://developer.nulab.com/ja/docs/backlog/api/2/get-team-icon/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `team_id` | `int` | :white_check_mark: | チームのID |

---

## Version（バージョン / マイルストーン）

```python
from pybacklogpy.Version import Version
```

### get_version_milestone_list

バージョン（マイルストーン）一覧を取得します。

- **API**: `GET /api/v2/projects/:projectIdOrKey/versions`
- **ドキュメント**: [get-version-milestone-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-version-milestone-list/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | | プロジェクトのIDまたはキー |

---

### add_version_milestone

バージョン（マイルストーン）を追加します。

- **API**: `POST /api/v2/projects/:projectIdOrKey/versions`
- **ドキュメント**: [add-version-milestone](https://developer.nulab.com/ja/docs/backlog/api/2/add-version-milestone/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `name` | `str` | :white_check_mark: | バージョン名 |
| `description` | `str` | | バージョンの説明 |
| `start_date` | `str` | | 開始日 (yyyy-MM-dd) |
| `release_due_date` | `str` | | リリース予定日 (yyyy-MM-dd) |

---

### update_version_milestone

バージョン（マイルストーン）を更新します。

- **API**: `PATCH /api/v2/projects/:projectIdOrKey/versions/:versionId`
- **ドキュメント**: [update-version-milestone](https://developer.nulab.com/ja/docs/backlog/api/2/update-version-milestone/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `version_id` | `int` | :white_check_mark: | バージョンのID |
| `name` | `str` | :white_check_mark: | バージョン名 |
| `description` | `str` | | バージョンの説明 |
| `start_date` | `str` | | 開始日 (yyyy-MM-dd) |
| `release_due_date` | `str` | | リリース予定日 (yyyy-MM-dd) |
| `archived` | `bool` | | アーカイブするかどうか |

---

### delete_version

バージョン（マイルストーン）を削除します。

- **API**: `DELETE /api/v2/projects/:projectIdOrKey/versions/:versionId`
- **ドキュメント**: [delete-version](https://developer.nulab.com/ja/docs/backlog/api/2/delete-version/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | | プロジェクトのIDまたはキー |
| `version_id` | `int` | | バージョンのID |

---

## Webhook（ウェブフック）

```python
from pybacklogpy.Webhook import Webhook
```

### get_list_of_webhooks

ウェブフック一覧を取得します。

- **API**: `GET /api/v2/projects/:projectIdOrKey/webhooks`
- **ドキュメント**: [get-list-of-webhooks](https://developer.nulab.com/ja/docs/backlog/api/2/get-list-of-webhooks/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |

---

### get_webhook

ウェブフック情報を取得します。

- **API**: `GET /api/v2/projects/:projectIdOrKey/webhooks/:webhookId`
- **ドキュメント**: [get-webhook](https://developer.nulab.com/ja/docs/backlog/api/2/get-webhook/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `webhook_id` | `str` | :white_check_mark: | ウェブフックのID |

---

### add_webhook

ウェブフックを追加します。

- **API**: `POST /api/v2/projects/:projectIdOrKey/webhooks`
- **ドキュメント**: [add-webhook](https://developer.nulab.com/ja/docs/backlog/api/2/add-webhook/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `name` | `str` | | ウェブフック名 |
| `description` | `str` | | 説明 |
| `hook_url` | `str` | | フックURL |
| `all_event` | `bool` | | 全イベントを対象にするか |
| `activity_type_ids` | `List[int]` | | 対象のアクティビティタイプID |

---

### update_webhook

ウェブフック情報を更新します。

- **API**: `PATCH /api/v2/projects/:projectIdOrKey/webhooks/:webhookId`
- **ドキュメント**: [update-webhook](https://developer.nulab.com/ja/docs/backlog/api/2/update-webhook/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `webhook_id` | `str` | :white_check_mark: | ウェブフックのID |
| `name` | `str` | | ウェブフック名 |
| `description` | `str` | | 説明 |
| `hook_url` | `str` | | フックURL |
| `all_event` | `bool` | | 全イベントを対象にするか |
| `activity_type_ids` | `List[int]` | | 対象のアクティビティタイプID |

---

### delete_webhook

ウェブフックを削除します。

- **API**: `DELETE /api/v2/projects/:projectIdOrKey/webhooks/:webhookId`
- **ドキュメント**: [delete-webhook](https://developer.nulab.com/ja/docs/backlog/api/2/delete-webhook/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `webhook_id` | `str` | :white_check_mark: | ウェブフックのID |
