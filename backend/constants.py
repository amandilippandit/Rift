"""Application-wide constants for the detection engine."""

# Scoring thresholds
SUSPICION_REPORTING_THRESHOLD = 55
HIGH_PRIORITY_SCORE = 90.0
MEMBER_MINIMUM_SCORE = 65.0
S1_RISK_THRESHOLD = 50

# Ring risk scores
CYCLE_BASE_RISK = 90.0
CYCLE_PER_MEMBER_BONUS = 2.0
SMURF_FAN_IN_OUT_RISK = 95.0
SMURF_BASE_RISK = 85.0
SHELL_BASE_RISK = 80.0
SHELL_OVERLAP_THRESHOLD = 0.5

# Rapid exit score
RAPID_EXIT_SCORE = 95.0

# API settings
API_TITLE = "Money Muling Detection Engine"
API_VERSION = "2.1.0"
DEFAULT_SAMPLE_PATH = "data/test_complex_scenarios.csv"
