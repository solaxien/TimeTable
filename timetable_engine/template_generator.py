from copy import copy
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


CORE_COLUMNS = [
    "Course ID",
    "Course Name",
    "Semester",
    "Section",
    "L Hours",
    "T Hours",
    "P Hours",
    "Main Teacher",
    "Needs Lab",
    "Lab Assistant Required",
]
BLOCK_COLUMNS = ["Block Name", "Semester", "Section", "Day", "Start Slot", "End Slot"]
LECTURER_COLUMNS = [
    "Lecturer ID",
    "Lecturer Name",
    "Position",
    "Department",
    "Available Days",
    "Unavailable Slots",
]
WORK_HOURS_COLUMNS = ["Position", "Max Weekly Hours"]

LISTS = {
    "Sections": ["4A AIML", "4B AIML", "4C CSE", "All"],
    "Days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    "Slots": ["1", "2", "3", "4", "5", "6", "7"],
    "YesNo": ["Yes", "No"],
    "Positions": ["Assistant Professor", "Associate Professor", "Professor", "Dean"],
    "Departments": ["SoCSE", "SoECE", "SoME", "SoBT"],
    "Semesters": [str(i) for i in range(1, 9)],
}

DEFAULT_WORK_HOURS = [
    ("Assistant Professor", 14),
    ("Associate Professor", 12),
    ("Professor", 10),
    ("Dean", 4),
]

EXAMPLE_ROWS = {
    "Core Subjects": [
        ["CS2024", "OOP with Java", "4", "4A AIML", 2, 1, 2, "Dr. Priya", "Yes", "Yes"]
    ],
    "Minors": [["University Minors", "4", "All", "Tuesday", "5", "7"]],
    "Electives": [["University Electives", "4", "All", "Wednesday", "5", "6"]],
    "Lecturers": [
        ["F001", "Dr. Priya Nandihal", "Associate Professor", "SoCSE", "Mon,Tue,Wed,Thu,Fri", "-"]
    ],
}

HEADER_FILL = PatternFill("solid", fgColor="123C3A")
HEADER_FONT = Font(color="F8FAFC", bold=True)
INPUT_FILL = PatternFill("solid", fgColor="F8FAFC")
EXAMPLE_FILL = PatternFill("solid", fgColor="E0F2FE")
LOCKED_FILL = PatternFill("solid", fgColor="E2E8F0")
THIN_BORDER = Border(
    left=Side(style="thin", color="94A3B8"),
    right=Side(style="thin", color="94A3B8"),
    top=Side(style="thin", color="94A3B8"),
    bottom=Side(style="thin", color="94A3B8"),
)


def generate_excel_template(
    output_path,
    department,
    academic_year,
    semester,
    blank_rows=100,
    include_work_hours=True,
):
    output_path = Path(output_path)
    wb = Workbook()
    wb.remove(wb.active)
    _build_input_sheet(
        wb,
        "Core Subjects",
        CORE_COLUMNS,
        blank_rows,
        EXAMPLE_ROWS["Core Subjects"],
        validations={
            "Semester": "Semesters",
            "Section": "Sections",
            "Needs Lab": "YesNo",
            "Lab Assistant Required": "YesNo",
        },
    )
    _build_input_sheet(
        wb,
        "Minors",
        BLOCK_COLUMNS,
        blank_rows,
        EXAMPLE_ROWS["Minors"],
        validations={
            "Semester": "Semesters",
            "Section": "Sections",
            "Day": "Days",
            "Start Slot": "Slots",
            "End Slot": "Slots",
        },
    )
    _build_input_sheet(
        wb,
        "Electives",
        BLOCK_COLUMNS,
        blank_rows,
        EXAMPLE_ROWS["Electives"],
        validations={
            "Semester": "Semesters",
            "Section": "Sections",
            "Day": "Days",
            "Start Slot": "Slots",
            "End Slot": "Slots",
        },
    )
    _build_input_sheet(
        wb,
        "Lecturers",
        LECTURER_COLUMNS,
        blank_rows,
        EXAMPLE_ROWS["Lecturers"],
        validations={
            "Position": "Positions",
            "Department": "Departments",
        },
    )

    if include_work_hours:
        _build_input_sheet(
            wb,
            "Work Hours",
            WORK_HOURS_COLUMNS,
            max(blank_rows, len(DEFAULT_WORK_HOURS) + 20),
            DEFAULT_WORK_HOURS,
            validations={"Position": "Positions"},
        )

    lists_ws = wb.create_sheet("Lists")
    _populate_lists_sheet(lists_ws)
    lists_ws.sheet_state = "veryHidden"
    _protect_workbook(wb)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
    return output_path


def _populate_lists_sheet(ws):
    ws.sheet_view.showGridLines = True
    for col_index, (heading, values) in enumerate(LISTS.items(), start=1):
        cell = ws.cell(row=1, column=col_index, value=heading)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        for row_index, value in enumerate(values, start=2):\r\n            ws.cell(row=row_index, column=col_index, value=value)
        ws.column_dimensions[get_column_letter(col_index)].width = max(16, len(heading) + 2)


def _build_input_sheet(wb, title, columns, blank_rows, examples, validations):
    ws = wb.create_sheet(title)
    ws.freeze_panes = "A2"
    ws.sheet_view.showGridLines = True

    for col_index, heading in enumerate(columns, start=1):
        cell = ws.cell(row=1, column=col_index, value=heading)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = THIN_BORDER
        ws.column_dimensions[get_column_letter(col_index)].width = max(14, min(28, len(heading) + 8))

    for row_index, row in enumerate(examples, start=2):
        for col_index, value in enumerate(row, start=1):
            cell = ws.cell(row=row_index, column=col_index, value=value)
            cell.fill = EXAMPLE_FILL
            cell.border = THIN_BORDER

    first_input_row = 2
    last_input_row = blank_rows + 1
    for row in ws.iter_rows(
        min_row=first_input_row,
        max_row=last_input_row,
        min_col=1,
        max_col=len(columns),
    ):
        for cell in row:
            if cell.value is None:
                cell.fill = INPUT_FILL
            cell.border = THIN_BORDER

    _add_table(ws, title, len(columns), last_input_row)
    _add_validations(ws, columns, validations, first_input_row, last_input_row)
    _style_required_blank_rows(ws, len(columns), last_input_row)


def _add_table(ws, title, column_count, last_row):
    table_name = "".join(ch for ch in title.title() if ch.isalnum()) + "Table"
    ref = f"A1:{get_column_letter(column_count)}{last_row}"
    table = Table(displayName=table_name, ref=ref)
    table.tableStyleInfo = TableStyleInfo(
        name="TableStyleMedium2",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False,
    )
    ws.add_table(table)


def _add_validations(ws, columns, validations, first_row, last_row):
    for column_name, list_name in validations.items():
        column_index = columns.index(column_name) + 1
        list_column = list(LISTS.keys()).index(list_name) + 1
        values_count = len(LISTS[list_name])
        formula = f"'Lists'!${get_column_letter(list_column)}$2:${get_column_letter(list_column)}${values_count + 1}"
        validation = DataValidation(
            type="list",
            formula1=formula,
            allow_blank=True,
            showErrorMessage=True,
            errorTitle="Invalid value",
            error=f"Choose a value from the {list_name} dropdown.",
        )
        ws.add_data_validation(validation)
        validation.add(f"{get_column_letter(column_index)}{first_row}:{get_column_letter(column_index)}{last_row}")


def _style_required_blank_rows(ws, column_count, last_row):
    formula = f'COUNTA($A2:${get_column_letter(column_count)}2)>0'
    rule = FormulaRule(formula=[formula], fill=copy(INPUT_FILL))
    ws.conditional_formatting.add(f"A2:{get_column_letter(column_count)}{last_row}", rule)
`r`n





