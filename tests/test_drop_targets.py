"""Regression coverage for all external file and directory drop targets."""

from __future__ import annotations

from pathlib import Path

import pytest
from PySide6.QtCore import QMimeData, QUrl
from PySide6.QtWidgets import QApplication

from document_tools.gui import DocumentToolsWindow, DropPathEdit, FileDropList, GradientBackdrop, ProfileDropButton
from document_tools.styles import build_stylesheet


@pytest.fixture(scope="module")
def qt_app():
    app = QApplication.instance()
    if app is None:
        app = QApplication([])
    return app


PDF_FIELDS = (
    "mix_first_path", "mix_second_path", "insert_target_path", "insert_source_path",
    "extract_path", "delete_pages_path", "rotate_path", "split_path",
    "reorder_path", "stamp_path", "optimize_path", "pipeline_path", "pdf_to_images_path",
)
DIRECTORY_FIELDS = (
    "split_directory", "batch_source_directory", "batch_output_directory",
    "pdf_to_images_directory", "convert_directory",
)


def _mime(*paths: Path) -> QMimeData:
    mime = QMimeData()
    mime.setUrls([QUrl.fromLocalFile(str(path)) for path in paths])
    return mime


def test_drop_path_edit_accepts_only_one_existing_expected_path(qt_app, tmp_path):
    pdf = tmp_path / "document.PDF"
    pdf.write_bytes(b"%PDF-sample")
    image = tmp_path / "image.png"
    image.write_bytes(b"not a pdf")
    pdf_field = DropPathEdit("pdf")
    folder_field = DropPathEdit("directory")
    assert pdf_field._path_from_mime(_mime(pdf), check_exists=True) == str(pdf.resolve())
    assert pdf_field._path_from_mime(_mime(image), check_exists=True) is None
    assert pdf_field._path_from_mime(_mime(pdf, image), check_exists=True) is None
    assert folder_field._path_from_mime(_mime(tmp_path), check_exists=True) == str(tmp_path.resolve())
    assert folder_field._path_from_mime(_mime(pdf), check_exists=True) is None


def test_file_lists_filter_external_files_by_type(qt_app, tmp_path):
    pdf = tmp_path / "a.pdf"
    picture = tmp_path / "a.JPG"
    pdf.touch()
    picture.touch()
    pdfs = FileDropList({".pdf"})
    images = FileDropList({".jpg", ".jpeg"})
    assert pdfs._paths_from_mime(_mime(pdf, picture), check_exists=True) == [str(pdf.resolve())]
    assert images._paths_from_mime(_mime(pdf, picture), check_exists=True) == [str(picture.resolve())]


def test_every_input_tab_exposes_matching_drag_drop_fields(qt_app):
    window = DocumentToolsWindow()
    try:
        for name in PDF_FIELDS:
            field = getattr(window, name)
            assert isinstance(field, DropPathEdit), name
            assert field.kind == "pdf"
            assert field.acceptDrops()
        for name in DIRECTORY_FIELDS:
            field = getattr(window, name)
            assert isinstance(field, DropPathEdit), name
            assert field.kind == "directory"
        assert isinstance(window.pdf_list, FileDropList)
        assert isinstance(window.convert_list, FileDropList)
        assert isinstance(window.tabs.stack.widget(11).widget().findChild(ProfileDropButton), ProfileDropButton)
    finally:
        window.close()


def test_blue_themes_have_no_unresolved_qss_tokens():
    for theme in ("light", "dark"):
        stylesheet = build_stylesheet(theme)
        assert "$" not in stylesheet
        assert "QLineEdit#dropPathEdit" in stylesheet
        assert "QWidget#contentCard" in stylesheet


def test_mesh_backdrop_renders_without_qt_painter_errors(qt_app):
    for theme in ("light", "dark"):
        backdrop = GradientBackdrop(theme)
        backdrop.resize(360, 240)
        pixmap = backdrop.grab()
        assert not pixmap.isNull()
        backdrop.close()
