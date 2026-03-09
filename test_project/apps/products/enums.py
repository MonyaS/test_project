from enum import Enum


class SortFieldEnum(Enum):
    AVG_PRICE = "avg_price"
    GROWING_RATE = "growing_rate"


class SortOrderEnum(Enum):
    ASC = "asc"
    DESC = "desc"
