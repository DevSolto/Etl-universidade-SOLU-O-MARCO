from typing import TypedDict, Optional, List


University = TypedDict(
    'University',
    {
        'name': str,
        'country': str,
        'state-province': Optional[str],
        'web_pages': List[str],
        'domains': List[str],
    },
    total=False,
)

