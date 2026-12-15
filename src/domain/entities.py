from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum


class UserStatus(StrEnum):
    ACTIVE = "active"
    DELETED = "deleted"


@dataclass
class User:
    id: int
    name: str
    email: str
    password: str
    created_at: datetime
    status: UserStatus = UserStatus.ACTIVE

    def soft_delete(self) -> None:
        self.status = UserStatus.DELETED


@dataclass
class TokenPair:
    access_token: str
    refresh_token: str
