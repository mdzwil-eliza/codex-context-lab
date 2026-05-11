from typing import Literal

InvoiceState = Literal["draft", "pending", "paid", "void"]


class InvoiceStateMachine:
    """Validate and apply invoice state transitions."""

    _allowed: dict[InvoiceState, set[InvoiceState]] = {
        "draft": {"pending", "void"},
        "pending": {"paid", "void"},
        "paid": set(),
        "void": set(),
    }

    @classmethod
    def can_transition(cls, current: InvoiceState, target: InvoiceState) -> bool:
        return target == current or target in cls._allowed[current]

    @classmethod
    def transition(cls, current: InvoiceState, target: InvoiceState) -> InvoiceState:
        if not cls.can_transition(current, target):
            raise ValueError(f"Cannot transition invoice from {current} to {target}")
        return target
