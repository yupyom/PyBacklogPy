from typing import Optional

from requests import Response

from pybacklogpy.BacklogConfigure import BacklogConfigure
from pybacklogpy.modules import RequestSender


class Activity:
    def __init__(self, config: Optional[BacklogConfigure] = None):
        self.base_path = 'activities'
        _config = config if config else None
        self.rs = RequestSender(_config)

    def get_activity(self,
                     activity_id: int,
                     ) -> Response:
        """
        アクティビティの取得
        https://developer.nulab.com/ja/docs/backlog/api/2/get-activity/

        :param activity_id: アクティビティのID

        :return: レスポンス
        """

        path = self.base_path + '/{activity_id}'.format(activity_id=activity_id)

        return self.rs.send_get_request(path=path, url_param={})
