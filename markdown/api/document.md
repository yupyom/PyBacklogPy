# Document（ドキュメント）

`pybacklogpy.Document` モジュール — ドキュメント機能の管理

!!! note "新機能"
    ドキュメント機能は Backlog の比較的新しい機能です。

```python
from pybacklogpy.Document import Document
```

## Document クラス

### get_document_list

ドキュメント一覧を取得します。

- **API**: `GET /api/v2/documents`
- **ドキュメント**: [get-document-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-document-list/)
- **エイリアス**: `get_documents`

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id` | `List[int]` | | プロジェクトのID（複数指定可） |
| `keyword` | `str` | | 検索キーワード |
| `created_user_id` | `int` | | 作成者のユーザーID |
| `sort` | `str` | | ソート条件 `"created"` / `"updated"` |
| `order` | `str` | | `"asc"` / `"desc"`（デフォルト） |
| `offset` | `int` | :white_check_mark: | オフセット（デフォルト: 0） |
| `count` | `int` | | 取得上限(1-100)。デフォルト: 20 |

```python
doc = Document(config)
response = doc.get_document_list(
    project_id=[123, 456],
    keyword='検索ワード',
    sort='updated',
    offset=0,
    count=20
)
```

---

### add_document

ドキュメントを追加します。

- **API**: `POST /api/v2/documents`
- **ドキュメント**: [add-document](https://developer.nulab.com/ja/docs/backlog/api/2/add-document/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id` | `int` | :white_check_mark: | プロジェクトID |
| `title` | `str` | :white_check_mark: | ドキュメントのタイトル |
| `content` | `str` | :white_check_mark: | ドキュメントの内容 |
| `emoji` | `str` | | ドキュメントの絵文字アイコン |
| `add_last` | `bool` | | `True` の場合、末尾に追加 |

```python
response = doc.add_document(
    project_id=1,
    title='ドキュメントのタイトル',
    content='# 見出し\nドキュメントの内容です。',
    emoji='📝',
    add_last=True
)
```

---

### get_document

ドキュメント情報を取得します。

- **API**: `GET /api/v2/documents/:documentId`
- **ドキュメント**: [get-document](https://developer.nulab.com/ja/docs/backlog/api/2/get-document/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `document_id` | `int` | :white_check_mark: | ドキュメントのID |

---

### get_document_tree

ドキュメントツリーを取得します。

- **API**: `GET /api/v2/documents/tree`
- **ドキュメント**: [get-document-tree](https://developer.nulab.com/ja/docs/backlog/api/2/get-document-tree/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |

```python
response = doc.get_document_tree(project_id_or_key='PROJECT')
```

---

### get_document_attachments

ドキュメントの添付ファイルを取得・ダウンロードします。

- **API**: `GET /api/v2/documents/:documentId/attachments/:attachmentId`
- **ドキュメント**: [get-document-attachments](https://developer.nulab.com/ja/docs/backlog/api/2/get-document-attachments/)
- **戻り値**: `Tuple[str, Response]`（保存先パス, レスポンス）

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `document_id` | `int` | :white_check_mark: | ドキュメントのID |
| `attachment_id` | `int` | :white_check_mark: | 添付ファイルのID |

---

### delete_document

ドキュメントを削除します。

- **API**: `DELETE /api/v2/documents/:documentId`
- **ドキュメント**: [delete-document](https://developer.nulab.com/ja/docs/backlog/api/2/delete-document/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `document_id` | `int` | :white_check_mark: | ドキュメントのID |
