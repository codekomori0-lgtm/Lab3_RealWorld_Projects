from media_engine import run_stream
from access_control import compute_access_level, validate_access

SEED_NUM = 3
FAVORITE_ARTIST = "Jacques Arcadelt"

CONTROL_NUM = max(1, SEED_NUM)

limit = CONTROL_NUM + len(FAVORITE_ARTIST)
print("Computed Stream Limit:", limit)

total, records = run_stream(limit)

print("Total Plays:", total)
print("Records Processed:", records)

# Compute access level, threshold, and authorization decision
access_level = compute_access_level(CONTROL_NUM, FAVORITE_ARTIST)
threshold = CONTROL_NUM * 5
decision = validate_access(access_level, CONTROL_NUM)

print("Computed Access Level:", access_level)
print("Threshold Applied:", threshold)
print("Final Authorized Decision:", decision)