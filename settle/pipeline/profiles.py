"""Pipeline profiles.

unit      fast pure-function runs (tests, notebooks)
backfill  reruns over the archived journal, which the archiver already de-duplicated
release   the scheduled daily statement, reading the live at-least-once feed
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Profile:
    name: str
    dedupe: bool


UNIT = Profile("unit", dedupe=False)
BACKFILL = Profile("backfill", dedupe=False)
RELEASE = Profile("release", dedupe=True)

_BY_NAME = {profile.name: profile for profile in (UNIT, BACKFILL, RELEASE)}


def by_name(name: str) -> Profile:
    return _BY_NAME[name]
