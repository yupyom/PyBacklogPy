from typing import Optional

from requests import Response

from pybacklogpy.BacklogConfigure import BacklogConfigure
from pybacklogpy.modules import RequestSender


class RateLimit:
    def __init__(self, config: Optional[BacklogConfigure] = None):
        self.base_path = 'rateLimit'
        _config = config if config else None
        self.rs = RequestSender(_config)

    def get_rate_limit(self) -> Response:
        """
        レート制限情報の取得
        https://developer.nulab.com/ja/docs/backlog/api/2/get-rate-limit/

        :return: レスポンス
        """

        path = self.base_path

        return self.rs.send_get_request(path=path, url_param={})
