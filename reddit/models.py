"""
This module contains classes used to represent a saved post or comment on reddit.
"""

from dataclasses import dataclass, asdict
from enum import Enum

class ContentType(Enum):
    """
    Users can save either a comment or a post.
    This class encapsulates those options.
    """
    Comment = "t1"
    Post = "t3"

@dataclass
class SavedContent:
    """
    Data class for representing a saved post or comment.
    """
    

    contentType: str 
    """
    Users can save either posts and comments.
    This field distinguishes whether the current saved object
    is a post or a comment.
    """

    subreddit: str 
    """
    The subreddit in which the saved content was posted
    """
  
    title: str
    """
    The title of the post for the saved content
    """
 
    url: str
    """
    A url linking to the saved post or comment
    """

    _REDDIT_BASE_URL = "https://www.reddit.com" 

    @classmethod
    def from_comment(cls, saved_data: dict):
        """
        :param saved_data Map representing singular saved
        post or comment

        """
        return cls(
            ContentType.Comment.name,
            saved_data["subreddit"],
            saved_data["link_title"],
            cls._REDDIT_BASE_URL + saved_data["permalink"]
        )
    
    @classmethod
    def from_post(cls, saved_data: dict):
        return cls(
            ContentType.Post.name,
            saved_data["subreddit"],
            saved_data["title"],
            cls._REDDIT_BASE_URL + saved_data["permalink"]
        )
    
    @classmethod
    def from_dict(cls, data: dict):
        """
        Create an instance of SavedContent from a dictionary.
        Assumes dictionary keys match field names.
        """
        return cls(**data)
    
    def to_dict(self):
        return asdict(self)  # Converts the dataclass to a dictionary