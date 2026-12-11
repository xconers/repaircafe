# === Stage 52: Профили пользователей ===
# Project: RepairCafe
"""RepairCafe user profiles module.

Profiles are self-contained records for users of the RepairCafe application.
This module defines a Profile dataclass, a simple in-memory registry, and
helpers to register profiles and switch the active one.
"""

from dataclasses import dataclass, field
from typing import Dict, Optional


@dataclass
class Profile:
    """A user profile with an identifier and display name."""

    user_id: int
    name: str

    def __post_init__(self) -> None:
        if self.user_id <= 0 or not self.name:
            raise ValueError("user_id must be positive and name must be non-empty")


class ProfileRegistry:
    """Keeps a collection of profiles and tracks the active one."""

    def __init__(self) -> None:
        self._profiles: Dict[int, Profile] = {}
        self._active_id: Optional[int] = None

    def register(self, profile: Profile) -> None:
        """Add a profile. Raises if the identifier is already used."""
        if profile.user_id in self._profiles:
            raise KeyError(f"Profile {profile.user_id} already exists")
        self._profiles[profile.user_id] = profile

    def switch_active(self, user_id: int) -> Profile:
        """Set the active profile and return it. Raises if unknown."""
        if user_id not in self._profiles:
            raise KeyError(f"No profile with id {user_id}")
        self._active_id = user_id
        return self._profiles[user_id]

    @property
    def active(self) -> Optional[Profile]:
        """Return the active profile or None if none is set."""
        if self._active_id is None:
            return None
        return self._profiles.get(self._active_id)

    @property
    def all(self) -> Dict[int, Profile]:
        """Return a copy of the profile mapping keyed by id."""
        return dict(self._profiles)
