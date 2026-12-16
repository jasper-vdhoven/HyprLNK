class LNK:
    def __init__(
        self,
        header,
        link_target_id_list,
        link_info,
        string_data,
        extra_data,
        remaining_bytes,
        has_remaining_bytes,
    ):
        self.Header = header
        self.LinkTargetIDList = link_target_id_list
        self.LinkInfo = link_info
        self.StringData = string_data
        self.ExtraData = extra_data
        self.remaining_bytes = remaining_bytes
        self.has_remaining_bytes: bool = has_remaining_bytes
        self.messages = []
        self.errors = []


class AnalysisMessage:
    def __init__(self, level, message):
        self.level = level
        self.message = message
