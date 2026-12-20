"""Synthetic media pipeline state demo."""
STAGES=("script","voice","render","thumbnail","upload","review")
def next_stage(completed):
    for stage in STAGES:
        if stage not in completed:
            return stage
    return "done"
def pipeline_status(item):
    if item.get("failed_stage"):
        return {"status":"needs_review","stage":item["failed_stage"]}
    stage=next_stage(set(item.get("completed",[])))
    return {"status":"complete" if stage=="done" else "in_progress","next_stage":stage}
