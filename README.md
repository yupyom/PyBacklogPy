# PyBacklogPy

## これは何？

[BacklogAPI](https://developer.nulab.com/ja/docs/backlog/) を Python から簡単に呼べるようにラップしたものです。

本リポジトリは [kitadakyou/PyBacklogPy](https://github.com/kitadakyou/PyBacklogPy)（現在は Public archive）をフォークし、最新の Python 環境および pip ライブラリとの互換性を確保し、Backlogの最新のAPIにも対応するために改修・拡張したバージョンです。

### オリジナル版からの主な変更点

- **最新ライブラリ対応**: `requests`、`urllib3` 等の最新バージョンで動作するように修正
- **API カバレッジ拡張**: ドキュメント機能、レート制限、アクティビティ取得など未実装だったエンドポイントを追加
- **バグ修正**: メソッド定義と呼び出しの不整合（`request_param` / `url_param` の誤り等）を修正
- **新規モジュール追加**: `Activity.py`、`Document.py`、`RateLimit.py` を新規作成

## 必須環境

- `Python 3.10` 以上
- `requests` ライブラリ

## 使い方

詳細な仕様については[ドキュメント](https://yupyom.github.io/PyBacklogPy/)を参照してください。

### インストール

GitHub リポジトリから直接インストールします。（PyPIには上げていません）

```bash
pip install git+https://github.com/yupyom/PyBacklogPy
```

### ドメインおよびシークレットキーの登録

ドメイン及びシークレットキーを登録するには以下の2種類の方法があります。

1. プログラム上で指定する
1. 設定ファイルを置く

なお、どちらも設定していた場合、 __プログラム上で指定する__ の方が優先されます。

#### プログラム上で設定する場合

Backlogのドメイン別に以下3種類のクラスを用意しています。

- `BacklogComConfigure` (backlog.com)
- `BacklogJpConfigure` (backlog.jp)
- `BacklogToolConfigure` (backlogtool.com)

このクラスのコンストラクタ引数として、スペースID と API のキーを渡すことで設定を行えます。

例えば、下記のような場合
- Backlogドメイン: `example.backlog.com` 
- API キー: `your_api_key_here`

コードは次のようになります。

```python
from pybacklogpy.BacklogConfigure import BacklogComConfigure
from pybacklogpy.Issue import Issue

# Configure クラスのインスタンスを生成
config = BacklogComConfigure(space_key='example',
                             api_key='your_api_key_here')

issue_api = Issue(config)  # API を呼ぶクラスのコンストラクタ引数として Configure クラスのインスタンスを渡す
response = issue_api.get_issue_list() # 参加しているすべての課題を取得する（実際に使うときは絞り込みパラメタを指定してください）
```

汎用的な `BacklogConfigure` クラスを使い、コード内にAPIキー情報を直接指定することもできます。ただし、リポジトリにAPIキーまで公開しないように注意してください。

```python
from pybacklogpy.BacklogConfigure import BacklogConfigure

config = BacklogConfigure(
    api_url='example.backlog.com',
    api_key='your_api_key_here'
)
```

#### 設定ファイルで指定する場合

使用するプロジェクトの直下に `secrets` というファイルを作り、以下のように値を入れておくと自動的に参照されます。

簡便さを優先した機能なので、セキュリティ対策には注意してください。最低限の対策として、このファイルを誤ってリポジトリにあげないよう、 `.gitignore` に追加しておくことを推奨します。

```ini
[backlog]
Host = example.backlog.com
ApiKey = your_api_key_here
```

`secrets` を指定した場合、configure クラスは省略して、以下のように書くことが出来ます。

```python
from pybacklogpy.Issue import Issue

issue_api = Issue()  # Configure クラスを渡さなかった場合は、設定ファイルの情報を読みに行く
response = issue_api.get_issue_list()
```

なお、 `configure` クラスを渡さず、 `secrets` も設置していない場合は実行エラーとなります。

### モジュールを読み込み、インスタンス生成

使用するモジュールをロードします。
それぞれはクラスになっているので、そのインスタンスを生成します。

例として、Wiki の API を呼びたいと考えます。

```python
from pybacklogpy.Wiki import Wiki

wiki_api = Wiki(config)
```

### API を呼ぶ

どのような API があるかは [PyBacklogPy のAPIドキュメント](https://yupyom.github.io/PyBacklogPy/)、もしくは [BacklogAPI のドキュメント](https://developer.nulab.com/ja/docs/backlog/)を参照してください。

Wiki を追加するサンプル

```python
from pybacklogpy.Wiki import Wiki

wiki_api = Wiki(config)

response = wiki_api.add_wiki_page(
    project_id=1000,
    name='SampleWikiName',
    content='サンプル Wiki 本文',
    mail_notify=False,
)
```

Wiki を更新するサンプル

```python
from pybacklogpy.Wiki import Wiki

wiki_api = Wiki(config)

response = wiki_api.update_wiki_page(
    wiki_id=12345,
    name='TestWikiName',
    content='テスト 本文',
    mail_notify=False,
)
```

### 返り値を見る

全ての関数は [requests](https://requests-docs-ja.readthedocs.io/en/latest/) の [レスポンスオブジェクト](https://requests-docs-ja.readthedocs.io/en/latest/user/quickstart/#id3) を返します。

リクエストが成功しているかを確認するには、 `response.ok` を見るのが１番早いです。

```python
response = wiki_api.update_wiki_page(
    wiki_id=12345,
    name='TestWikiName',
    content='テスト 本文',
    mail_notify=False,
)
if not response.ok:
    raise ValueError('Wiki の更新に失敗')
```

また、レスポンス本文は `response.json()` で直接 Python の辞書として取得できます。

```python
response = wiki_api.get_wiki_page(wiki_id=12345)

if not response.ok:
    raise ValueError('Wiki ページ情報の取得に失敗')

wiki_data = response.json()
wiki_name = wiki_data['name']
wiki_content = wiki_data['content']
```

### ファイルの取得

ファイルを取得する関数を使用する場合は、まずプロジェクト直下に `tmp` ディレクトリを作成する必要があります。
デフォルトでは `/tmp` ディレクトリにファイルがダウンロードされます。

ファイルを取得する関数は「1番目がファイルの PATH」、「2番目がレスポンスオブジェクト」のタプルを返します。

```python
from pybacklogpy.Wiki import WikiAttachment

wiki_attachment = WikiAttachment(config)

downloaded_file_path, response = wiki_attachment.get_wiki_page_attachment(
    wiki_id=12345,
    attachment_id=987654,
)
print(downloaded_file_path)
```

## 対応モジュール一覧　（2026年3月現在）

| モジュール | 概要 |
|:---|:---|
| `Space` | スペース情報、お知らせ、ディスク使用量 |
| `User` | ユーザー管理、最近見た課題/Wiki/プロジェクト |
| `Project` | プロジェクト管理、チーム管理 |
| `Issue` | 課題、添付ファイル、コメント、共有ファイル、種別 |
| `Wiki` | Wiki ページ、添付ファイル、共有ファイル |
| `GitRepository` | Git リポジトリ |
| `PullRequest` | プルリクエスト管理 |
| `Notification` | お知らせの取得・既読管理 |
| `Star` | スターの追加・削除 |
| `Watch` | ウォッチの管理 |
| `Document` | ドキュメントの管理（**新規追加**） |
| `Activity` | アクティビティの取得（**新規追加**） |
| `RateLimit` | レート制限情報の取得（**新規追加**） |
| その他 | カテゴリー、カスタムフィールド、優先度、解決状況、バージョン、Webhook 等 |

### 取得系APIのエンドポイントベースの別名について

今回、GETで取得するエンドポイントのURLにあわせた関数名のエイリアスを追加しました。

例） [プロジェクト一覧の取得](https://developer.nulab.com/ja/docs/backlog/api/2/get-project-list/) のURL末尾は、`get-project-list` なので、ラッパーの関数名も `get_project_list` としていますが、エンドポイントは `GET /api/v2/projects` なので、 `get_projects` というエイリアスでも使えるようにしています。

ただし、[プロジェクトチーム一覧の取得](https://developer.nulab.com/ja/docs/backlog/api/2/get-project-team-list/) のように、エンドポイントが `GET /api/v2/projects/:projectIdOrKey/teams` のように引数に相当する部分が間に挟まっている場合で、かつ、[チーム一覧の取得](https://developer.nulab.com/ja/docs/backlog/api/2/get-list-of-teams/) のように `GET /api/v2/teams` 短い名称がすでにある場合は、別名は設けていません。

（この場合、引数は `projectIdOrKey` で単一になるので、機械的につける `get_projects_teams` より `get_project_teams` とかになるほうがわかりやすい……けど、間違えにくいのではみたいなことを考えていたら、命名を考えるのが面倒になったので……。）

あくまでもGET系のみです。POST系とかは作っていません。
正式な関数名はAPIドキュメントのURLの末尾のパスベースのものです。

## クレジット

本プロジェクトは [kitadakyou/PyBacklogPy](https://github.com/kitadakyou/PyBacklogPy) をベースとしています。
オリジナルの作者である [kitadakyou](https://github.com/kitadakyou) 氏に感謝します。

## フォーク版のおまけ： どうして作ったか、どうやって作ったか

プロジェクトの棚卸しをするのに、各プロジェクトの管理者情報を引っ張ろうと思ったらバグでエラーになったのがきっかけです。オリジナル版が Public archive になってしまったので、えいやで作りました。

なお、APIドキュメントは、コードと Backlog API の Webサイトを参照させて、 Claude Code Opus 4.5 に全自動で作ってもらいました。30分くらいでできましたが、良い感じです。
個人的な必要性に駆られて作ったものなので、網羅的にテストはしていません。バグとかあったら申し訳ないです（たぶんあると思う）。御利用は計画的に！

## オリジナル版のおまけ: なんでこんな名前なの？※

`PyBacklog` も `BacklogPy` も既に存在したので、苦肉の策で Py で挟みました。 
もし、`PyBacklogPy` も存在したら、 `PyBacklogXPyBacklog` という HUNTER×HUNTER 方式で行こうと考えていました。

（※ オリジナルの README.md より引用）
