ingestion_status = {
    "state": "idle",      # idle | uploading | processing | ready | error
    "current_file": None,
    "step": None
}
def update_status(state, current_file=None, step=None):
    ingestion_status["state"] = state
    ingestion_status["current_file"] = current_file
    ingestion_status["step"] = step