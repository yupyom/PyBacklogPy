# Star（スター）

`pybacklogpy.Star` モジュール — スターの追加・削除

```python
from pybacklogpy.Star import Star
```

## Star クラス

### add_star

課題・コメント・Wiki にスターを追加します。いずれか1つのIDのみ指定できます。

- **API**: `POST /api/v2/stars`
- **ドキュメント**: [add-star](https://developer.nulab.com/ja/docs/backlog/api/2/add-star/)

| 引数 | 型 | 説明 |
|:---|:---|:---|
| `issue_id` | `int` | 課題のID |
| `comment_id` | `int` | コメントのID |
| `wiki_id` | `int` | WikiページのID |
| `pull_request_id` | `int` | プルリクエストのID |
| `pull_request_comment_id` | `int` | プルリクエストコメントのID |

!!! warning "注意"
    一度のリクエストで指定できるIDは1つだけです。複数指定すると `ValueError` が発生します。

```python
star = Star(config)

# 課題にスターを追加
response = star.add_star(issue_id=12345)

# コメントにスターを追加
response = star.add_star(comment_id=67890)
```

---

### remove_star

スターを削除します。

- **API**: `DELETE /api/v2/stars/:starId`
- **ドキュメント**: [remove-star](https://developer.nulab.com/ja/docs/backlog/api/2/remove-star/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `star_id` | `int` | :white_check_mark: | スターのID |

```python
response = star.remove_star(star_id=12345)
```
