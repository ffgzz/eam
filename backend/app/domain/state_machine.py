"""Asset State Machine.

This module implements the asset state machine based on spec.ir.yaml transitions.
All state transitions must go through this machine - no hardcoded transitions allowed.

State transitions (TRANS-001 to TRANS-015):
- PLANNED -> ORDERED (TRANS-001)
- ORDERED -> RECEIVED (TRANS-002)
- RECEIVED -> IN_STOCK (TRANS-003) - acceptance
- RECEIVED -> PLANNED (TRANS-004) - return to supplier
- IN_STOCK -> BORROWED (TRANS-005) - borrow
- IN_STOCK -> IN_USE (TRANS-006) - assign
- BORROWED -> IN_STOCK (TRANS-007) - normal return
- BORROWED -> UNDER_MAINTENANCE (TRANS-008) - damaged return
- BORROWED -> LOST (TRANS-009) - missing/lost return
- UNDER_MAINTENANCE -> IN_STOCK (TRANS-010) - repair complete
- UNDER_MAINTENANCE -> RETIRED (TRANS-011) - cannot repair
- IN_STOCK -> RETIRED (TRANS-012) - retire
- RETIRED -> DISPOSED (TRANS-013) - dispose
- IN_STOCK -> IN_TRANSIT (TRANS-014) - transfer
- IN_TRANSIT -> IN_STOCK (TRANS-015) - transfer receive

Borrow rules (RULE-003, RULE-004):
- Only IN_STOCK assets can be borrowed
- UNDER_MAINTENANCE, QUARANTINED, RETIRED, DISPOSED, LOST, STOLEN are forbidden
"""
from typing import Dict, List, Set
from app.domain.entities.enums import AssetStatus


class InvalidStateTransitionError(Exception):
    """Raised when an invalid state transition is attempted."""

    def __init__(self, current_state: AssetStatus, target_state: AssetStatus):
        self.current_state = current_state
        self.target_state = target_state
        super().__init__(
            f"Invalid state transition from {current_state} to {target_state}"
        )


class AssetStateMachine:
    """Asset state machine that validates and executes state transitions."""

    # Define allowed transitions: current_state -> set of allowed target states
    TRANSITIONS: Dict[AssetStatus, Set[AssetStatus]] = {
        AssetStatus.PLANNED: {AssetStatus.ORDERED},
        AssetStatus.ORDERED: {AssetStatus.RECEIVED},
        AssetStatus.RECEIVED: {AssetStatus.IN_STOCK, AssetStatus.PLANNED},
        AssetStatus.IN_STOCK: {
            AssetStatus.RESERVED,
            AssetStatus.IN_USE,
            AssetStatus.BORROWED,
            AssetStatus.IN_TRANSIT,
            AssetStatus.RETIRED,
        },
        AssetStatus.RESERVED: {AssetStatus.IN_USE, AssetStatus.IN_STOCK},
        AssetStatus.IN_USE: {AssetStatus.IN_STOCK, AssetStatus.UNDER_MAINTENANCE},
        AssetStatus.BORROWED: {
            AssetStatus.IN_STOCK,
            AssetStatus.UNDER_MAINTENANCE,
            AssetStatus.LOST,
        },
        AssetStatus.IN_TRANSIT: {AssetStatus.IN_STOCK, AssetStatus.IN_USE},
        AssetStatus.UNDER_MAINTENANCE: {
            AssetStatus.IN_STOCK,
            AssetStatus.QUARANTINED,
            AssetStatus.RETIRED,
        },
        AssetStatus.QUARANTINED: {AssetStatus.IN_STOCK, AssetStatus.RETIRED},
        AssetStatus.RETIRED: {AssetStatus.DISPOSED},
        AssetStatus.LOST: {AssetStatus.IN_STOCK, AssetStatus.RETIRED},
        AssetStatus.STOLEN: {AssetStatus.RETIRED},
        # Terminal states - no transitions allowed
        AssetStatus.DISPOSED: set(),
    }

    # States that are forbidden for borrowing (RULE-003, RULE-004)
    BORROW_FORBIDDEN_STATES: Set[AssetStatus] = {
        AssetStatus.PLANNED,
        AssetStatus.ORDERED,
        AssetStatus.RECEIVED,
        AssetStatus.RESERVED,
        AssetStatus.IN_USE,
        AssetStatus.BORROWED,
        AssetStatus.IN_TRANSIT,
        AssetStatus.UNDER_MAINTENANCE,
        AssetStatus.QUARANTINED,
        AssetStatus.RETIRED,
        AssetStatus.DISPOSED,
        AssetStatus.LOST,
        AssetStatus.STOLEN,
    }

    @classmethod
    def can_transition(
        cls, current_state: AssetStatus, target_state: AssetStatus
    ) -> bool:
        """Check if a state transition is allowed.

        Args:
            current_state: Current asset state
            target_state: Target state to transition to

        Returns:
            True if transition is allowed, False otherwise
        """
        allowed_states = cls.TRANSITIONS.get(current_state, set())
        return target_state in allowed_states

    @classmethod
    def validate_transition(
        cls, current_state: AssetStatus, target_state: AssetStatus
    ) -> None:
        """Validate a state transition and raise error if invalid.

        Args:
            current_state: Current asset state
            target_state: Target state to transition to

        Raises:
            InvalidStateTransitionError: If transition is not allowed
        """
        if not cls.can_transition(current_state, target_state):
            raise InvalidStateTransitionError(current_state, target_state)

    @classmethod
    def can_borrow(cls, current_state: AssetStatus) -> bool:
        """Check if an asset in given state can be borrowed.

        Only IN_STOCK assets can be borrowed (RULE-003).

        Args:
            current_state: Current asset state

        Returns:
            True if asset can be borrowed, False otherwise
        """
        return current_state == AssetStatus.IN_STOCK

    @classmethod
    def get_allowed_transitions(
        cls, current_state: AssetStatus
    ) -> List[AssetStatus]:
        """Get list of allowed target states from current state.

        Args:
            current_state: Current asset state

        Returns:
            List of allowed target states
        """
        return list(cls.TRANSITIONS.get(current_state, set()))

    @classmethod
    def is_terminal_state(cls, state: AssetStatus) -> bool:
        """Check if a state is a terminal state.

        DISPOSED is the only terminal state (RULE-005).

        Args:
            state: Asset state to check

        Returns:
            True if state is terminal, False otherwise
        """
        return state == AssetStatus.DISPOSED
