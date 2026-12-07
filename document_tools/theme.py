"""Centralized blue design tokens for PDF Hub's light and dark dashboards."""

SPACING = {"xs": 4, "sm": 8, "md": 12, "lg": 16, "xl": 24, "xxl": 32}
RADII = {"small": "12px", "medium": "16px", "large": "24px", "pill": "20px"}

THEMES = {
    "light": {
        "WINDOW": "#EDF3FC", "MESH_TOP": "#E7EEF9", "MESH_BOTTOM": "#F6F8FD",
        "MESH_BLOB_BLUE": "#8CB8F0", "MESH_BLOB_TEAL": "#91CBDB",
        "PANEL": "rgba(255,255,255,0.83)", "CARD": "#FFFFFF",
        "CARD_BORDER": "#E3EAF5", "HEADER_ROW": "#EFF3F9",
        "TEXT": "#20334F", "MUTED": "#556780", "BORDER": "#D7E1EF",
        "INPUT": "#FFFFFF", "BUTTON": "#F3F7FC", "BUTTON_TEXT": "#334B6C",
        "HOVER": "#E8F0FC", "PRESSED": "#DCE9FB", "DISABLED": "#EDF1F6",
        "NAV_SELECTED": "#DDEAFE", "NAV_SELECTED_TEXT": "#174586",
        "LIST_SELECTED": "#DDEAFE", "LIST_SELECTED_TEXT": "#163C76",
        "PRIMARY": "#2563EB", "PRIMARY_TEXT": "#FFFFFF", "PRIMARY_HOVER": "#1D4ED8",
        "SECONDARY": "#EFF5FE", "SECONDARY_TEXT": "#1C4D91",
        "PROGRESS_BG": "#DBE5F3", "FOCUS": "#3979EA",
        "HEADER": "#164472", "HEADER_TEXT": "#FFFFFF", "HEADER_MUTED": "#D7E5F7",
        "TOOLTIP": "#1C3454", "TOOLTIP_TEXT": "#FFFFFF",
        "DROP_BORDER": "#88ACDC", "SCROLL_THUMB": "#B7C6D9",
    },
    "dark": {
        "WINDOW": "#111B2B", "MESH_TOP": "#111D30", "MESH_BOTTOM": "#18283C",
        "MESH_BLOB_BLUE": "#285784", "MESH_BLOB_TEAL": "#286679",
        "PANEL": "rgba(33,48,71,0.84)", "CARD": "#1D2C41",
        "CARD_BORDER": "#334661", "HEADER_ROW": "#2B3E56",
        "TEXT": "#EDF3FC", "MUTED": "#B3C2D6", "BORDER": "#3A4D66",
        "INPUT": "#23344B", "BUTTON": "#2A405B", "BUTTON_TEXT": "#E7F0FD",
        "HOVER": "#344D6B", "PRESSED": "#405B7D", "DISABLED": "#26344A",
        "NAV_SELECTED": "#294A73", "NAV_SELECTED_TEXT": "#D4E9FF",
        "LIST_SELECTED": "#294A73", "LIST_SELECTED_TEXT": "#E1F0FF",
        "PRIMARY": "#60A5FA", "PRIMARY_TEXT": "#102239", "PRIMARY_HOVER": "#93C5FD",
        "SECONDARY": "#294361", "SECONDARY_TEXT": "#D5EAFF",
        "PROGRESS_BG": "#31435A", "FOCUS": "#8CBDF9",
        "HEADER": "#10243C", "HEADER_TEXT": "#FFFFFF", "HEADER_MUTED": "#C1D6EC",
        "TOOLTIP": "#263F5B", "TOOLTIP_TEXT": "#FFFFFF",
        "DROP_BORDER": "#608DBF", "SCROLL_THUMB": "#607992",
    },
}

for values in THEMES.values():
    values.update({
        "RADIUS_SMALL": RADII["small"],
        "RADIUS_MEDIUM": RADII["medium"],
        "RADIUS_LARGE": RADII["large"],
        "RADIUS_PILL": RADII["pill"],
    })
