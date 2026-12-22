"""
Application configuration, visual theme parameters, and global constants.
"""

APP_NAME_FA = "آزمایشگاه مجازی فیزیک"
APP_SUBTITLE_FA = "مجموعه شبیه‌سازهای تعاملی فیزیک"
APP_NAME_EN = "Virtual Physics Laboratory"
APP_SUBTITLE_EN = "Interactive Physics Simulation Suite"
APP_VERSION = "1.1.0"

# Window Settings (Optimized for 1280x720, 1366x768 & low-res displays)
WINDOW_DEFAULT_WIDTH = 1160
WINDOW_DEFAULT_HEIGHT = 650
WINDOW_MIN_WIDTH = 900
WINDOW_MIN_HEIGHT = 560

# Theme Settings
APPEARANCE_MODE = "Dark"  # "Dark" or "Light"
DEFAULT_COLOR_THEME = "blue"

# Color Palette (Tailwind / Slate / Cyan Modern Dark)
BG_MAIN = "#0a1422"             # Deep slate dark background
BG_HEADER = "#14263b"           # Header / toolbar dark
BG_CARD = "#14263b"             # Card base
BG_CARD_HOVER = "#1e344d"       # Card hover
BG_SIDEBAR = "#0d1d30"          # Filter sidebar / panel
BG_INPUT = "#14263b"            # Search entry background

BORDER_COLOR = "#354e69"        # Subtle card border
BORDER_ACTIVE = "#70def6"       # Focused/active border

TEXT_PRIMARY = "#edf6ff"        # High-contrast white
TEXT_SECONDARY = "#acbed4"      # Medium muted
TEXT_MUTED = "#90a8c2"          # Low-contrast helper text

ACCENT_BLUE = "#155e78"         # Primary blue
ACCENT_BLUE_HOVER = "#267d97"
ACCENT_CYAN = "#06b6d4"         # Cyan highlight
ACCENT_EMERALD = "#10b981"      # Running status green
ACCENT_AMBER = "#f59e0b"        # Warning / attention
ACCENT_ROSE = "#f43f5e"         # Error / danger

STATUS_RUNNING_BG = "#064e3b"   # Emerald badge bg
STATUS_RUNNING_TEXT = "#34d399" # Emerald badge text

# Polling Interval
STATUS_CHECK_INTERVAL_MS = 1000
