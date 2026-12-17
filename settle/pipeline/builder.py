from .core import Pipeline
from .profiles import Profile
from .stages import dedupe_by_event_id, in_window, posted_only


def build_pipeline(profile: Profile, start: str, end: str) -> Pipeline:
    pipeline = Pipeline(profile.name)
    pipeline.add(posted_only)
    pipeline.add(in_window(start, end))
    if profile.dedupe:
        pipeline.add(dedupe_by_event_id)
    return pipeline
