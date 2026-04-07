# Git リポジトリ

`pybacklogpy.GitRepository` モジュール — Git リポジトリ情報の取得

```python
from pybacklogpy.GitRepository import GitRepository
```

## GitRepository クラス

### get_list_of_git_repositories

Git リポジトリ一覧を取得します。

- **API**: `GET /api/v2/projects/:projectIdOrKey/git/repositories`
- **ドキュメント**: [get-list-of-git-repositories](https://developer.nulab.com/ja/docs/backlog/api/2/get-list-of-git-repositories/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |

```python
git = GitRepository(config)
response = git.get_list_of_git_repositories('PROJECT')
```

---

### get_git_repository

Git リポジトリ情報を取得します。

- **API**: `GET /api/v2/projects/:projectIdOrKey/git/repositories/:repoIdOrName`
- **ドキュメント**: [get-git-repository](https://developer.nulab.com/ja/docs/backlog/api/2/get-git-repository/)

| 引数 | 型 | 必須 | 説明 |
|:---|:---|:---:|:---|
| `project_id_or_key` | `str` | :white_check_mark: | プロジェクトのIDまたはキー |
| `repo_id_or_name` | `str` | :white_check_mark: | リポジトリのIDまたは名前 |

```python
response = git.get_git_repository('PROJECT', 'my-repo')
```
