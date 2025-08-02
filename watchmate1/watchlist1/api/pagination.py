from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination, CursorPagination

# 1. PageNumberPagination
class WatchListPageNumberPagination(PageNumberPagination):
    page_size = 2  # default items per page
    page_query_param = 'page'  # e.g. ?page=2
    max_page_size = 100  # optional
    page_size_query_param = 'page_size'  # optional: to let client set page size

# 2. LimitOffsetPagination
class WatchListLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 3  # e.g. ?limit=3&offset=0
    max_limit = 100

# 3. CursorPagination
class WatchListCursorPagination(CursorPagination):
    page_size = 3
    ordering = 'id'  # required; must be a sortable, unique field like 'created_at' or 'id'