---
icon: lucide/rocket
---

# PyBacklogPy (V2対応版)

**Backlog API v2** にアクセスするための Python ラッパーライブラリです。

---

## 特徴

- :zap: **シンプルなインターフェース** — Backlog API の各エンドポイントを Python メソッドとして直接呼び出し
- :package: **包括的なカバレッジ** — スペース・ユーザー・プロジェクト・課題・Wiki・Git・プルリクエスト等を網羅
- :shield: **型ヒント対応** — 全メソッドに引数の型ヒントと日本語 docstring を提供
- :sparkles: **最新 Python 対応** — `requests` ライブラリの最新バージョンと互換

## クイックスタート

```python
from pybacklogpy.BacklogConfigure import BacklogConfigure
from pybacklogpy.Project import Project

# 設定
config = BacklogConfigure(
    api_url='your-space.backlog.com',
    api_key='YOUR_API_KEY'
)

# プロジェクト一覧を取得
project = Project(config)
response = project.get_project_list()
print(response.json())
```

## ドキュメント構成

| セクション | 内容 |
|:---|:---|
| [はじめに](getting-started.md) | インストール・設定・基本的な使い方 |
| [API リファレンス](api/index.md) | 全クラス・メソッドの詳細 |
