from typing import List, Optional, Tuple

from requests import Response

from pybacklogpy.BacklogConfigure import BacklogConfigure
from pybacklogpy.modules import RequestSender


class Document:
    def __init__(self, config: Optional[BacklogConfigure] = None):
        self.base_path = 'documents'
        _config = config if config else None
        self.rs = RequestSender(_config)

    def get_document_list(self,
                          project_id: Optional[List[int]] = None,
                          keyword: Optional[str] = None,
                          created_user_id: Optional[int] = None,
                          sort: Optional[str] = None,
                          order: Optional[str] = 'desc',
                          offset: int = 0,
                          count: Optional[int] = 20,
                          ) -> Response:
        """
        ドキュメント一覧の取得
        https://developer.nulab.com/ja/docs/backlog/api/2/get-document-list/

        :param project_id: プロジェクトのID（複数指定可）
        :param keyword: 検索キーワード
        :param created_user_id: 作成者のユーザーID
        :param sort: ソート条件 "created" または "updated"
        :param order: "asc"または"desc" 指定が無い場合は"desc"
        :param offset: オフセット（必須）デフォルト: 0
        :param count: 取得上限(1-100) 指定が無い場合は20

        :return: レスポンス
        """

        path = self.base_path
        payloads = {}
        if project_id is not None:
            payloads['projectId[]'] = project_id
        if keyword is not None:
            payloads['keyword'] = keyword
        if created_user_id is not None:
            payloads['createdUserId'] = created_user_id
        if sort is not None:
            if sort not in {'created', 'updated'}:
                raise ValueError('sort は created または updated のみが使用できます')
            payloads['sort'] = sort
        if order is not None:
            if order not in {'desc', 'asc'}:
                raise ValueError('order は desc または asc のみが使用できます')
            payloads['order'] = order
        payloads['offset'] = offset
        if count is not None:
            if not 1 <= count <= 100:
                raise ValueError('count(取得上限)は1-100の範囲で指定してください')
            payloads['count'] = count

        return self.rs.send_get_request(path=path, url_param=payloads)

    # エイリアス: GET /api/v2/documents
    get_documents = get_document_list

    def add_document(self,
                     project_id: int,
                     title: str,
                     content: str,
                     emoji: Optional[str] = None,
                     add_last: Optional[bool] = None,
                     ) -> Response:
        """
        ドキュメントの追加
        https://developer.nulab.com/ja/docs/backlog/api/2/add-document/

        :param project_id: プロジェクトのID
        :param title: ドキュメントのタイトル
        :param content: ドキュメントの内容
        :param emoji: ドキュメントの絵文字アイコン
        :param add_last: Trueの場合、ドキュメントを末尾に追加する

        :return: レスポンス
        """

        path = self.base_path
        payloads = {
            'projectId': project_id,
            'title': title,
            'content': content,
        }
        if emoji is not None:
            payloads['emoji'] = emoji
        if add_last is not None:
            payloads['addLast'] = add_last

        return self.rs.send_post_request(path=path, request_param=payloads)

    def get_document(self,
                     document_id: int,
                     ) -> Response:
        """
        ドキュメント情報の取得
        https://developer.nulab.com/ja/docs/backlog/api/2/get-document/

        :param document_id: ドキュメントのID

        :return: レスポンス
        """

        path = self.base_path + '/{document_id}'.format(document_id=document_id)

        return self.rs.send_get_request(path=path, url_param={})

    def get_document_tree(self,
                          project_id_or_key: str,
                          ) -> Response:
        """
        ドキュメントツリーの取得
        https://developer.nulab.com/ja/docs/backlog/api/2/get-document-tree/

        :param project_id_or_key: プロジェクトのID または プロジェクトキー（必須）

        :return: レスポンス
        """

        path = self.base_path + '/tree'
        payloads = {
            'projectIdOrKey': project_id_or_key,
        }

        return self.rs.send_get_request(path=path, url_param=payloads)

    def get_document_attachments(self,
                                 document_id: int,
                                 attachment_id: int,
                                 ) -> Tuple[str, Response]:
        """
        ドキュメント添付ファイルの取得
        https://developer.nulab.com/ja/docs/backlog/api/2/get-document-attachments/

        :param document_id: ドキュメントのID
        :param attachment_id: 添付ファイルのID

        :return: (保存されたファイルのPATH, レスポンス)
        """

        path = self.base_path + '/{document_id}/attachments/{attachment_id}'.format(
            document_id=document_id, attachment_id=attachment_id)

        return self.rs.get_file(path=path, url_param={})

    def delete_document(self,
                        document_id: int,
                        ) -> Response:
        """
        ドキュメントの削除
        https://developer.nulab.com/ja/docs/backlog/api/2/delete-document/

        :param document_id: ドキュメントのID

        :return: レスポンス
        """

        path = self.base_path + '/{document_id}'.format(document_id=document_id)

        return self.rs.send_delete_request(path=path, request_param={})
