"""Unit tests for asset state machine.

Tests for state transitions based on spec TRANS-001 to TRANS-015.
"""
import pytest
from app.domain.entities.enums import AssetStatus
from app.domain.state_machine import AssetStateMachine, InvalidStateTransitionError


class TestAssetStateMachine:
    """Test suite for AssetStateMachine."""

    def test_in_stock_can_borrow(self):
        """Test that IN_STOCK assets can be borrowed (RULE-003)."""
        # Given
        current_status = AssetStatus.IN_STOCK

        # When
        can_borrow = AssetStateMachine.can_borrow(current_status)

        # Then
        assert can_borrow is True

    def test_in_use_cannot_borrow(self):
        """Test that IN_USE assets cannot be borrowed."""
        # Given
        current_status = AssetStatus.IN_USE

        # When
        can_borrow = AssetStateMachine.can_borrow(current_status)

        # Then
        assert can_borrow is False

    def test_under_maintenance_cannot_borrow(self):
        """Test that UNDER_MAINTENANCE assets cannot be borrowed (RULE-004)."""
        # Given
        current_status = AssetStatus.UNDER_MAINTENANCE

        # When
        can_borrow = AssetStateMachine.can_borrow(current_status)

        # Then
        assert can_borrow is False

    def test_disposed_is_terminal(self):
        """Test that DISPOSED is a terminal state (RULE-005)."""
        # Given
        status = AssetStatus.DISPOSED

        # When
        is_terminal = AssetStateMachine.is_terminal_state(status)

        # Then
        assert is_terminal is True

    def test_valid_transition_in_stock_to_borrowed(self):
        """Test valid transition: IN_STOCK -> BORROWED (TRANS-005)."""
        # Given
        current = AssetStatus.IN_STOCK
        target = AssetStatus.BORROWED

        # When
        can_transition = AssetStateMachine.can_transition(current, target)

        # Then
        assert can_transition is True

    def test_invalid_transition_planned_to_borrowed(self):
        """Test invalid transition: PLANNED cannot go directly to BORROWED."""
        # Given
        current = AssetStatus.PLANNED
        target = AssetStatus.BORROWED

        # When
        can_transition = AssetStateMachine.can_transition(current, target)

        # Then
        assert can_transition is False

    def test_transition_from_terminal_raises_error(self):
        """Test that transitions from DISPOSED terminal state raise error."""
        # Given
        current = AssetStatus.DISPOSED
        target = AssetStatus.IN_STOCK

        # When/Then
        with pytest.raises(InvalidStateTransitionError) as exc_info:
            AssetStateMachine.validate_transition(current, target)

        assert exc_info.value.current_state == AssetStatus.DISPOSED
        assert exc_info.value.target_state == AssetStatus.IN_STOCK

    def test_received_to_in_stock_valid_transition(self):
        """Test valid transition: RECEIVED -> IN_STOCK (TRANS-003)."""
        # Given
        current = AssetStatus.RECEIVED
        target = AssetStatus.IN_STOCK

        # When
        can_transition = AssetStateMachine.can_transition(current, target)

        # Then
        assert can_transition is True

    def test_borrowed_to_in_stock_valid_transition(self):
        """Test valid transition: BORROWED -> IN_STOCK (TRANS-007)."""
        # Given
        current = AssetStatus.BORROWED
        target = AssetStatus.IN_STOCK

        # When
        can_transition = AssetStateMachine.can_transition(current, target)

        # Then
        assert can_transition is True

    def test_borrowed_to_under_maintenance_valid_transition(self):
        """Test valid transition: BORROWED -> UNDER_MAINTENANCE (TRANS-008)."""
        # Given
        current = AssetStatus.BORROWED
        target = AssetStatus.UNDER_MAINTENANCE

        # When
        can_transition = AssetStateMachine.can_transition(current, target)

        # Then
        assert can_transition is True

    def test_get_allowed_transitions_from_in_stock(self):
        """Test getting allowed transitions from IN_STOCK."""
        # Given
        current = AssetStatus.IN_STOCK

        # When
        allowed = AssetStateMachine.get_allowed_transitions(current)

        # Then
        expected = {
            AssetStatus.RESERVED,
            AssetStatus.IN_USE,
            AssetStatus.BORROWED,
            AssetStatus.IN_TRANSIT,
            AssetStatus.RETIRED,
        }
        assert set(allowed) == expected

    def test_borrow_forbidden_states(self):
        """Test that all non-IN_STOCK states are forbidden for borrowing."""
        # Given
        forbidden_statuses = AssetStateMachine.BORROW_FORBIDDEN_STATES

        # Then - all these should not allow borrowing
        for status in forbidden_statuses:
            assert AssetStateMachine.can_borrow(status) is False
