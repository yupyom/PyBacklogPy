---
icon: lucide/library
---

# API リファレンス

PyBacklogPy V2 は Backlog API v2 の各カテゴリをモジュール・クラスとして提供しています。

## モジュール一覧

| モジュール | クラス | 概要 |
|:---|:---|:---|
| [`Space`](space.md) | `Space` | スペース情報、お知らせ、ディスク使用量 |
| [`User`](user.md) | `User` | ユーザー管理、最近見た課題/Wiki/プロジェクト |
| [`Project`](project.md) | `Project`, `ProjectTeam` | プロジェクト管理、チーム管理 |
| [`Issue`](issue.md) | `Issue`, `IssueAttachment`, `IssueComment`, `IssueSharedFile`, `IssueType` | 課題、添付ファイル、コメント、共有ファイル、種別 |
| [`Wiki`](wiki.md) | `Wiki`, `WikiAttachment`, `WikiSharedFile` | Wiki ページ、添付ファイル、共有ファイル |
| [`Git`](git.md) | `GitRepository` | Git リポジトリ |
| [`PullRequest`](pullrequest.md) | `PullRequest`, `PullRequestAttachment`, `PullRequestComment` | プルリクエスト管理 |
| [`Notification`](notification.md) | `Notification` | お知らせの取得・既読管理 |
| [`Star`](star.md) | `Star` | スターの追加・削除 |
| [`Watch`](watch.md) | `Watch` | ウォッチの管理 |
| [`Document`](document.md) | `Document` | ドキュメントの管理 |
| [その他](others.md) | 多数 | カテゴリー、カスタムフィールド、優先度、解決状況 等 |

## 共通仕様

### レスポンス

全てのメソッドは `requests.Response` オブジェクトを返します。ファイルダウンロード系メソッドは `Tuple[str, Response]`（保存先パス, レスポンス）を返します。

### エラーハンドリング

APIリクエスト自体のHTTPエラーは `Response.ok` や `Response.status_code` で判定してください。パラメータの値が不正な場合は、APIリクエスト前に `ValueError` が発生します。
