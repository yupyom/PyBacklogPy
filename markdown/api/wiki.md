# Wiki

`pybacklogpy.Wiki` モジュール — Wiki ページ・添付ファイル・共有ファイルの管理

```python
from pybacklogpy.Wiki import Wiki, WikiAttachment, WikiSharedFile
```

## Wiki クラス

### get_wiki_page_list

Wiki ページ一覧を取得します。

- **API**: `GET /api/v2/wikis`
- **ドキュメント**: [get-wiki-page-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-wiki-page-list/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | | プロジェクトのID または プロジェクトキー |
| `keyword` | `str` | | 検索キーワード |

```python
wiki = Wiki(config)
response = wiki.get_wiki_page_list(project_id_or_key='PROJECT')
```

---

### get_wiki_page

Wiki ページ情報を取得します。

- **API**: `GET /api/v2/wikis/:wikiId`
- **ドキュメント**: [get-wiki-page](https://developer.nulab.com/ja/docs/backlog/api/2/get-wiki-page/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `wiki_id` | `int` | :white_check_mark: | WikiページのID |

```python
response = wiki.get_wiki_page(wiki_id=12345)
```

---

### add_wiki_page

Wiki ページを追加します。

- **API**: `POST /api/v2/wikis`
- **ドキュメント**: [add-wiki-page](https://developer.nulab.com/ja/docs/backlog/api/2/add-wiki-page/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id` | `int` | :white_check_mark: | プロジェクトのID |
| `name` | `str` | :white_check_mark: | ページ名 |
| `content` | `str` | :white_check_mark: | ページの内容 |
| `mail_notify` | `bool` | | ページの追加をメールで通知する場合はtrue |

```python
response = wiki.add_wiki_page(
    project_id=12345,
    name='新しいページ',
    content='# はじめに\nこれはテストページです。'
)
```

---

### update_wiki_page

Wiki ページ情報を更新します。

- **API**: `PATCH /api/v2/wikis/:wikiId`
- **ドキュメント**: [update-wiki-page](https://developer.nulab.com/ja/docs/backlog/api/2/update-wiki-page/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `wiki_id` | `int` | :white_check_mark: | WikiページのID |
| `name` | `str` | | ページ名 |
| `content` | `str` | | ページの内容 |
| `mail_notify` | `bool` | | ページの更新をメールで通知する場合はtrue（デフォルト: false） |

```python
response = wiki.update_wiki_page(wiki_id=12345, content='更新した内容')
```

---

### delete_wiki_page

Wiki ページを削除します。

- **API**: `DELETE /api/v2/wikis/:wikiId`
- **ドキュメント**: [delete-wiki-page](https://developer.nulab.com/ja/docs/backlog/api/2/delete-wiki-page/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `wiki_id` | `int` | :white_check_mark: | WikiページのID |
| `mail_notify` | `bool` | | ページの削除をメールで通知する場合はtrue |

---

### count_wiki_page

Wiki ページ数を取得します。

- **API**: `GET /api/v2/wikis/count`
- **ドキュメント**: [count-wiki-page](https://developer.nulab.com/ja/docs/backlog/api/2/count-wiki-page/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのID または プロジェクトキー |

---

### get_wiki_page_tag_list

Wiki ページのタグ一覧を取得します。

- **API**: `GET /api/v2/wikis/tags`
- **ドキュメント**: [get-wiki-page-tag-list](https://developer.nulab.com/ja/docs/backlog/api/2/get-wiki-page-tag-list/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `int` | | プロジェクトのID または プロジェクトキー |

---

### get_wiki_page_history

Wiki ページの更新履歴一覧を取得します。

- **API**: `GET /api/v2/wikis/:wikiId/history`
- **ドキュメント**: [get-wiki-page-history](https://developer.nulab.com/ja/docs/backlog/api/2/get-wiki-page-history/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `wiki_id` | `int` | :white_check_mark: | WikiページのID |
| `min_id` | `int` | | 最小ID |
| `max_id` | `int` | | 最大ID |
| `count` | `int` | | 取得上限(1-100)。デフォルト: 20 |
| `order` | `str` | | `"asc"` / `"desc"`（デフォルト） |

```python
response = wiki.get_wiki_page_history(wiki_id=12345, count=50)
```

---

### get_wiki_page_star

Wiki ページのスター一覧を取得します。

- **API**: `GET /api/v2/wikis/:wikiId/stars`
- **ドキュメント**: [get-wiki-page-star](https://developer.nulab.com/ja/docs/backlog/api/2/get-wiki-page-star/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `wiki_id` | `int` | :white_check_mark: | WikiページのID |

---

## WikiAttachment クラス

### attach_file_to_wiki

Wiki ページにファイルを添付します。

- **API**: `POST /api/v2/wikis/:wikiId/attachments`
- **ドキュメント**: [attach-file-to-wiki](https://developer.nulab.com/ja/docs/backlog/api/2/attach-file-to-wiki/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `wiki_id` | `int` | :white_check_mark: | WikiページのID |
| `attachment_id` | `List[int]` | | 添付ファイルの送信APIが返すID |

---

### get_list_of_wiki_attachments

Wiki ページの添付ファイル一覧を取得します。

- **API**: `GET /api/v2/wikis/:wikiId/attachments`
- **ドキュメント**: [get-list-of-wiki-attachments](https://developer.nulab.com/ja/docs/backlog/api/2/get-list-of-wiki-attachments/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `wiki_id` | `int` | :white_check_mark: | WikiページのID |

---

### get_wiki_page_attachment

Wiki ページの添付ファイルをダウンロードします。

- **API**: `GET /api/v2/wikis/:wikiId/attachments/:attachmentId`
- **ドキュメント**: [get-wiki-page-attachment](https://developer.nulab.com/ja/docs/backlog/api/2/get-wiki-page-attachment/)
- **戻り値**: `Tuple[str, Response]`（保存先パス, レスポンス）

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `wiki_id` | `int` | :white_check_mark: | WikiページのID |
| `attachment_id` | `int` | :white_check_mark: | 添付ファイルのID |

```python
wiki_attachment = WikiAttachment(config)
filepath, response = wiki_attachment.get_wiki_page_attachment(wiki_id=12345, attachment_id=67890)
```

---

### remove_wiki_attachment

Wiki ページの添付ファイルを削除します。

- **API**: `DELETE /api/v2/wikis/:wikiId/attachments/:attachmentId`
- **ドキュメント**: [remove-wiki-attachment](https://developer.nulab.com/ja/docs/backlog/api/2/remove-wiki-attachment/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `wiki_id` | `int` | :white_check_mark: | WikiページのID |
| `attachment_id` | `int` | :white_check_mark: | 添付ファイルのID |

---

## WikiSharedFile クラス

### get_list_of_shared_files_on_wiki

Wiki ページの共有ファイル一覧を取得します。

- **API**: `GET /api/v2/wikis/:wikiId/sharedFiles`
- **ドキュメント**: [get-list-of-shared-files-on-wiki](https://developer.nulab.com/ja/docs/backlog/api/2/get-list-of-shared-files-on-wiki/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `wiki_id` | `int` | :white_check_mark: | WikiページのID |

---

### link_shared_files_to_wiki

Wiki ページに共有ファイルをリンクします。

- **API**: `POST /api/v2/wikis/:wikiId/sharedFiles`
- **ドキュメント**: [link-shared-files-to-wiki](https://developer.nulab.com/ja/docs/backlog/api/2/link-shared-files-to-wiki/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `wiki_id` | `int` | :white_check_mark: | WikiページのID |
| `file_id` | `List[int]` | :white_check_mark: | 共有ファイルのID |

---

### remove_link_to_shared_file_from_wiki

Wiki ページの共有ファイルのリンクを解除します。

- **API**: `DELETE /api/v2/wikis/:wikiId/sharedFiles/:fileId`
- **ドキュメント**: [remove-link-to-shared-file-from-wiki](https://developer.nulab.com/ja/docs/backlog/api/2/remove-link-to-shared-file-from-wiki/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `wiki_id` | `int` | :white_check_mark: | WikiページのID |
| `file_id` | `int` | :white_check_mark: | 共有ファイルのID |
