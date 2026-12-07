"""Reusable QSS renderer driven exclusively by shared theme tokens."""

import re

from document_tools.theme import THEMES

QSS_TEMPLATE = r"""
        QMainWindow, QWidget {
            background: $WINDOW;
            color: $TEXT;
            font-family: "Segoe UI", "Inter", sans-serif;
            font-size: 13px;
        }
        QLabel { background: transparent; }
        QFrame#headerCard { background: $HEADER; border: none; border-radius: $RADIUS_LARGE; }
        QLabel#brandMark { background: transparent; }
        QLabel#appTitle { color: $HEADER_TEXT; font-size: 20px; font-weight: 700; }
        QLabel#subtitle { color: $HEADER_MUTED; font-size: 12px; }
        QLabel#muted, QLabel#intro { color: $MUTED; }
        QFrame#sidePanel {
            background: $PANEL;
            border: 1px solid $BORDER;
            border-radius: $RADIUS_LARGE;
        }
        QScrollArea#navigationScroll, QScrollArea#contentScrollArea,
        QStackedWidget#pageStack, QWidget#navigationContent { background: transparent; border: none; }
        QPushButton#navButton {
            background: transparent; color: $MUTED; border: none;
            border-radius: $RADIUS_PILL; padding: 10px 14px; text-align: left; font-weight: 500;
        }
        QPushButton#navButton:hover:!checked { background: $BUTTON; color: $TEXT; }
        QPushButton#navButton:checked {
            background: $NAV_SELECTED; color: $NAV_SELECTED_TEXT; font-weight: 600;
        }
        QLabel#sectionTitle { color: $TEXT; font-size: 20px; font-weight: 600; }
        QListWidget {
            background: $INPUT; color: $TEXT; border: 1px solid $BORDER;
            border-radius: $RADIUS_MEDIUM; padding: 8px; outline: none;
        }
        QListWidget::item {
            background: transparent; padding: 8px 10px; margin: 2px 0; border-radius: 7px;
        }
        QListWidget::item:selected { background: $LIST_SELECTED; color: $LIST_SELECTED_TEXT; }
        QListWidget::item:hover:!selected { background: $BUTTON; }
        QListWidget#reorderPageList::item {
            background: #FFFFFF; color: #172B4D; border: 1px solid $BORDER;
            border-radius: 6px; padding: 6px; margin: 3px;
        }
        QListWidget#reorderPageList::item:selected {
            background: #FFFFFF; color: #172B4D; border: 2px solid $PRIMARY;
        }
        QLabel#pagePreview {
            background: #FFFFFF; color: #172B4D; border: 1px solid $BORDER;
            border-radius: 8px; padding: 8px;
        }
        QPushButton {
            background: $BUTTON; color: $BUTTON_TEXT; border: 1px solid $BORDER;
            border-radius: $RADIUS_PILL; padding: 10px 16px; font-weight: 500; min-height: 20px;
        }
        QPushButton:hover { background: $HOVER; }
        QPushButton:pressed { background: $PRESSED; }
        QPushButton:disabled { color: $MUTED; background: $DISABLED; }
        QPushButton#primaryButton {
            background: $PRIMARY; color: $PRIMARY_TEXT; border-color: $PRIMARY;
            padding: 11px 20px; font-weight: 600;
        }
        QPushButton#primaryButton:hover { background: $PRIMARY_HOVER; border-color: $PRIMARY_HOVER; }
        QPushButton#secondaryButton {
            background: $SECONDARY; color: $SECONDARY_TEXT; border-color: $BORDER;
        }
        QPushButton#primaryButton:disabled, QPushButton#secondaryButton:disabled {
            background: $DISABLED; color: $MUTED; border-color: $BORDER;
        }
        QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox {
            background: $INPUT; color: $TEXT; border: 1px solid $BORDER;
            border-radius: $RADIUS_PILL; padding: 9px 14px; min-height: 20px;
        }
        QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus {
            border-color: $FOCUS;
        }
        QComboBox QAbstractItemView {
            background: $PANEL; color: $TEXT;
            selection-background-color: $NAV_SELECTED;
            selection-color: $NAV_SELECTED_TEXT; border: 1px solid $BORDER;
        }
        QToolButton#infoButton {
            color: $MUTED; background: $BUTTON; border: 1px solid $BORDER;
            border-radius: 14px; min-width: 28px; min-height: 28px; font-weight: 700;
        }
        QLabel#statusLabel { color: $MUTED; font-size: 12px; }
        QProgressBar { border: none; background: $PROGRESS_BG; border-radius: 6px; height: 8px; }
        QProgressBar::chunk { background: $PRIMARY; border-radius: 6px; }
        QToolTip { color: $TOOLTIP_TEXT; background: $TOOLTIP; border: 1px solid $BORDER; padding: 5px; }
        QTableWidget { background: $CARD; color: $TEXT; gridline-color: transparent; border: none; border-radius: $RADIUS_MEDIUM; alternate-background-color: $CARD; selection-background-color: $LIST_SELECTED; selection-color: $LIST_SELECTED_TEXT; }
        QHeaderView::section { background: $HEADER_ROW; color: $MUTED; border: none; border-bottom: 1px solid $BORDER; padding: 9px; font-weight: 600; }
        
        QWidget#centralBackdrop { background: transparent; }
        QWidget#contentCard {
            background: $CARD; border: 1px solid $CARD_BORDER;
            border-radius: $RADIUS_LARGE;
        }
        QListWidget#dropFileList, QListWidget#imageDropList {
            border: 2px dashed $DROP_BORDER;
            border-radius: $RADIUS_MEDIUM;
        }
        QLineEdit#dropPathEdit {
            border: 1px dashed $DROP_BORDER; background: $INPUT;
        }
        QLineEdit#dropPathEdit:hover, QListWidget#dropFileList:hover {
            border-color: $PRIMARY;
        }
        QPushButton:focus, QToolButton:focus {
            border: 1px solid $FOCUS;
        }
        QScrollBar:vertical {
            background: transparent; width: 8px; margin: 0; border: none;
        }
        QScrollBar::handle:vertical {
            background: $SCROLL_THUMB; border-radius: 4px; min-height: 24px;
        }
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
            height: 0; border: none; background: transparent;
        }
        QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical { background: transparent; }
        QScrollBar:horizontal {
            background: transparent; height: 8px; margin: 0; border: none;
        }
        QScrollBar::handle:horizontal {
            background: $SCROLL_THUMB; border-radius: 4px; min-width: 24px;
        }
        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
            width: 0; border: none; background: transparent;
        }
        QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal { background: transparent; }
        QCheckBox { spacing: 9px; background: transparent; }
        """


def build_stylesheet(theme: str = "light") -> str:
    palette = THEMES.get(theme, THEMES["light"])
    style = re.sub(
        r"\$([A-Z_]+)",
        lambda match: palette.get(match.group(1), match.group(0)),
        QSS_TEMPLATE,
    )
    if re.search(r"\$[A-Z_]+", style):
        raise ValueError("Unresolved stylesheet token")
    return style
