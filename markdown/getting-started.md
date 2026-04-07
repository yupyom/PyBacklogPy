---
icon: lucide/book-open
---

# はじめに

## インストール

### pip でインストール

```bash
pip install git+https://github.com/yupyom/PyBacklogPy
```

### ソースからインストール（開発用）

```bash
git clone https://github.com/yupyom/PyBacklogPy.git
cd PyBacklogPy
pip install -e .
```

動作テストや自分でもコードを変えながら試す場合は、こちらの方が便利です。


## 設定

### BacklogConfigure

Backlog API へのアクセスには **スペースURL** と **APIキー** が必要です。

```python
from pybacklogpy.BacklogConfigure import BacklogConfigure

config = BacklogConfigure(
    api_url='your-space.backlog.com',  # (1)!
    api_key='YOUR_API_KEY'              # (2)!
)
```

1. Backlog スペースのホスト名（`https://` は不要）
2. Backlog の個人設定 → API → 登録 で取得した API キー

### プリセット設定クラス

ドメインに応じたプリセットも用意されています：

| クラス名  | 対象ドメイン |
|:---|:---|
| `BacklogComConfigure` | `*.backlog.com` |
| `BacklogJpConfigure` | `*.backlog.jp` |
| `BacklogToolConfigure` | `*.backlogtool.com` |

```python
from pybacklogpy.BacklogConfigure import BacklogJpConfigure

# backlog.jp の場合
config = BacklogJpConfigure(
    space_key='your-space',  # your-space.backlog.jp
    api_key='YOUR_API_KEY'
)
```

## 基本的な使い方

### レスポンスの扱い

全てのメソッドは `requests.Response` オブジェクトを返します。

```python
from pybacklogpy.BacklogConfigure import BacklogConfigure
from pybacklogpy.Space import Space

config = BacklogConfigure(
    api_url='your-space.backlog.com',
    api_key='YOUR_API_KEY'
)

space = Space(config)
response = space.get_space()

# ステータスコードの確認
print(response.status_code)  # 200

# JSON レスポンスの取得
data = response.json()
print(data)
```

### 一覧取得の例

```python
from pybacklogpy.Project import Project

project = Project(config)

# プロジェクト一覧
response = project.get_project_list()
projects = response.json()

for p in projects:
    print(f"{p['projectKey']}: {p['name']}")
```

### 課題の操作

```python
from pybacklogpy.Issue import Issue, IssueComment

issue = Issue(config)

# 課題一覧の取得（フィルタ付き）
response = issue.get_issue_list(
    project_id=[12345],
    status_id=[1, 2],  # 未対応・処理中
    count=50
)

# 課題の詳細取得
response = issue.get_issue('PROJECT-123')
print(response.json())

# コメントの操作
comment = IssueComment(config)
response = comment.get_comment_list(issue_id_or_key='PROJECT-123')
```

### Wiki の操作

```python
from pybacklogpy.Wiki import Wiki

wiki = Wiki(config)

# Wiki ページ一覧
response = wiki.get_wiki_page_list(project_id_or_key='PROJECT')
pages = response.json()
for page in pages:
    print(page['name'])
```

### ファイルのダウンロード

ファイルダウンロード系メソッドは `(ファイルパス, Response)` のタプルを返します。

```python
from pybacklogpy.User import User

user = User(config)

# ユーザーアイコンのダウンロード
filepath, response = user.get_user_icon(user_id=12345)
if response.ok:
    print(f"保存先: {filepath}")
```

!!! note "ファイル保存先"
    ダウンロードされたファイルは `tmp/` ディレクトリに保存されます。
    事前に `tmp/` ディレクトリを作成しておく必要があります。

### 設定ファイルからの初期化

`BacklogConfigure` を使わない場合、ルートディレクトリの `secrets` ファイルから設定を読み込みます。

```ini title="secrets"
[backlog]
Host = your-space.backlog.com
ApiKey = YOUR_API_KEY
```

```python
from pybacklogpy.Space import Space

# config を指定しなければ secrets ファイルから自動読み込み
space = Space()
response = space.get_space()
```
