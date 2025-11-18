from __future__ import annotations
from typing import TypedDict, Literal, Optional, Union, Set
from app.types import FieldType, FieldUIType


# Base Cell Value

TextSegmentType = Literal["text"]
UrlSegmentType = Literal["url"]
MentionSegmentType = Literal["mention"]
SegmentType = Union[
    TextSegmentType,
    UrlSegmentType,
    MentionSegmentType,
]
DocumentMentionType = Literal["Docx", "Sheet", "Bitable"]
MentionType = Union[Literal["User"], DocumentMentionType]


class BaseSegment(TypedDict):
    type: SegmentType
    text: str


class TextSegment(BaseSegment):
    type: TextSegmentType


class UrlSegment(BaseSegment):
    type: UrlSegmentType
    link: str


class MentionSegment(BaseSegment):
    type: MentionSegmentType
    mentionType: MentionType
    token: str


class UserMentionSegment(MentionSegment):
    mentionType: Literal["User"]
    name: str
    mentionNotify: bool


class DocumentMentionSegment(MentionSegment):
    mentionType: DocumentMentionType


class BaseUser(TypedDict):
    avatar_url: str
    email: str
    id: str
    name: str
    en_name: str


class FileItemValue(TypedDict):
    size: Optional[int] = None
    name: Optional[str] = None
    type: Literal["url", "file"]
    file_token: Optional[str] = None
    path: str
    """Local path or url of the file"""


class UrlCellValue(TypedDict):
    link: str
    text: str


class AttachmentItem(TypedDict):
    file_token: str
    name: str
    size: int
    type: str
    url: str
    tmp_url: str


class SingleOrDuplexLinkCellValue(TypedDict):
    link_record_ids: list[str]


class FormulaOrLookupCellValue(TypedDict):
    type: FieldType
    ui_type: FieldUIType
    value: list[BasicBaseCellValue]


class locationCellValue(TypedDict):
    location: str
    pname: str
    cityname: str
    adname: str
    address: str
    name: str
    full_address: str


class ChatGroupItem(TypedDict):
    name: str
    avatar_url: str
    id: str


SegmentItem = Union[
    TextSegment,
    UrlSegment,
    UserMentionSegment,
    DocumentMentionSegment,
]
SegmentsCellValue = list[SegmentItem]
NumberCellValue = Union[int, float]
SingleSelectCellValue = str
MultiSelectCellValue = list[str]
DatetimeCellValue = int
CheckboxCellValue = bool
UserCellValue = list[BaseUser]
PhoneCellValue = str
AttachmentCellValue = list[AttachmentItem]
ChatGroupCellValue = list[ChatGroupItem]
CreatedOrModifiedTimeCellValue = int
CreatedOrModifiedUserCellValue = BaseUser
AutoNumberCellValue = str
BasicBaseCellValue = Union[
    SegmentsCellValue,
    NumberCellValue,
    SingleSelectCellValue,
    DatetimeCellValue,
    CheckboxCellValue,
    BaseUser,
    PhoneCellValue,
    UrlCellValue,
    AttachmentItem,
    SingleOrDuplexLinkCellValue,
    locationCellValue,
    ChatGroupItem,
    SegmentItem,
]
BaseCellValue = Union[
    SegmentsCellValue,
    NumberCellValue,
    SingleSelectCellValue,
    MultiSelectCellValue,
    DatetimeCellValue,
    CheckboxCellValue,
    UserCellValue,
    PhoneCellValue,
    UrlCellValue,
    AttachmentCellValue,
    SingleOrDuplexLinkCellValue,
    locationCellValue,
    ChatGroupCellValue,
    CreatedOrModifiedTimeCellValue,
    FormulaOrLookupCellValue,
    CreatedOrModifiedUserCellValue,
    AutoNumberCellValue,
]

# Cell parsed value

SegmentsParsedValue = str
NumberParsedValue = Union[int, float]
SingleSelectParsedValue = str
MultiSelectParsedValue = Set[str]
DatetimeParsedValue = int
CheckboxParsedValue = bool
UserParsedValue = Set[str]
PhoneParsedValue = str
AttachmentParsedValue = list[FileItemValue]
ChatGroupParsedValue = Set[str]
CreatedOrModifiedTimeParsedValue = int
CreatedOrModifiedUserParsedValue = str
AutoNumberParsedValue = str
FormulaOrLookupParsedValue = str
SingleOrDuplexLinkParsedValue = Set[str]
UrlParsedValue = UrlCellValue
ParsedValue = Union[
    SegmentsParsedValue,
    NumberParsedValue,
    SingleSelectParsedValue,
    MultiSelectParsedValue,
    DatetimeParsedValue,
    CheckboxParsedValue,
    UserParsedValue,
    PhoneParsedValue,
    AttachmentParsedValue,
    SingleOrDuplexLinkCellValue,
    locationCellValue,
    ChatGroupParsedValue,
    CreatedOrModifiedTimeParsedValue,
    CreatedOrModifiedUserParsedValue,
    AutoNumberParsedValue,
    FormulaOrLookupParsedValue,
]

# Base write Value


class HasIdWriteItem(TypedDict):
    id: str


class AttachmentWriteItem(TypedDict):
    file_token: str


SegmentsWriteValue = str
NumberWriteValue = Union[int, float]
SingleSelectWriteValue = str
MultiSelectWriteValue = list[str]
DatetimeWriteValue = int
CheckboxWriteValue = bool
UserWriteValue = list[HasIdWriteItem]
PhoneWriteValue = str
UrlWriteValue = UrlCellValue
AttachmentWriteValue = list[AttachmentWriteItem]
SingleOrDuplexLinkWriteValue = list[str]
LocationWriteValue = str
ChatGroupWriteValue = list[HasIdWriteItem]
"""The latitude and longitude coordinates, for example: "116.397755,39.903179" """
CellWriteValue = Union[
    SegmentsWriteValue,
    NumberWriteValue,
    SingleSelectWriteValue,
    MultiSelectWriteValue,
    DatetimeWriteValue,
    CheckboxWriteValue,
    UserWriteValue,
    PhoneWriteValue,
    UrlWriteValue,
    AttachmentWriteValue,
    SingleOrDuplexLinkWriteValue,
    LocationWriteValue,
    ChatGroupWriteValue,
]
