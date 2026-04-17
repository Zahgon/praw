"""Provide the MoreComments class."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from praw.const import API_PATH
from praw.models.base import PRAWBase

if TYPE_CHECKING:
    import praw
    from praw import models
    from praw.models.comment_forest import CommentForest


class MoreComments(PRAWBase):
    """A class indicating there are more comments."""

    MAX_COMMENTS_IN_REPR = 4

    def __eq__(self, other: str | MoreComments) -> bool:
        """Return ``True`` if these :class:`.MoreComments` instances are the same."""
        if isinstance(other, self.__class__):
            return self.count == other.count and self.children == other.children
        return super().__eq__(other)

    def __hash__(self) -> int:
        """Return the hash of the current instance."""
        return hash(self.__class__.__name__) ^ hash(str(self))

    def __init__(self, reddit: praw.Reddit, _data: dict[str, Any]) -> None:
        """Initialize a :class:`.MoreComments` instance."""
        self.count = self.parent_id = None
        self.children = []
        super().__init__(reddit, _data=_data)
        self._comments = None
        self.submission = None

    def __lt__(self, other: MoreComments) -> bool:
        """Provide a sort order on the :class:`.MoreComments` object."""
        # To work with heapq a "smaller" item is the one with the most comments. We are
        # intentionally making the biggest element the smallest element to turn the
        # min-heap implementation in heapq into a max-heap.
        return self.count > other.count

    def __repr__(self) -> str:
        """Return an object initialization representation of the instance."""
        children = self.children[: self.MAX_COMMENTS_IN_REPR]
        if len(self.children) > self.MAX_COMMENTS_IN_REPR:
            children[-1] = "..."
        return f"<{self.__class__.__name__} count={self.count}, children={children!r}>"

    def _continue_comments(self, *, update: bool) -> list[CommentForest]:
        pass

    def _load_comment(self, comment_id: str) -> models.Comment:
        pass

    def comments(self, *, update: bool = True) -> list[CommentForest]:
        """Fetch and return the comments for a single :class:`.MoreComments` object."""
        pass
