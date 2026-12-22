"""Test doubles. FakeValidator is ONLY for unit-testing control flow; real validation
is covered by tests/integration with the SysML v2 Pilot Implementation."""

from __future__ import annotations

from req2sysml.schemas import Diagnostic, DiagnosticCategory, ValidationResult
from req2sysml.validation.base import Validator


class FakeValidator(Validator):
    name = "fake"

    def __init__(self, rule):
        self.rule = rule  # text -> list[str] error messages
        self.calls = 0

    def validate_text(self, text, source_id=None):
        self.calls += 1
        errors = self.rule(text)
        diags = [Diagnostic(severity="error", category=DiagnosticCategory.SYNTAX, message=m, line=1, column=1)
                 for m in errors]
        return ValidationResult(validator="fake", valid=not errors, syntax_ok=not errors, diagnostics=diags)
