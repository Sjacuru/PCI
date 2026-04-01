"""
FILE: tci/components/c08_commands/module_007_01.py
MODULE: MODULE-007-01 — Command Intake Envelope (Voice + Direct)
EPIC: EPIC-007 — Voice & Direct Command Interface
RESPONSIBILITY: Accept commands via voice and direct entry and produce a normalized command submission envelope with actor, input mode, and timestamp.
EXPORTS: CommandSubmissionEnvelope; build_command_submission_envelope; intake_voice_command; intake_direct_command; process_command_intake
DEPENDS_ON: MODULE-007-02; MODULE-008-03
ACCEPTANCE_CRITERIA:
  - [ ] The system provides a voice input interface, transcribes audio, and processes the transcription to match supported actions/queries (FR-024).
  - [ ] The system routes the command to the appropriate supported handler when matched (FR-024).
  - [ ] Supported commands can be submitted as direct system input (text or form) (FR-025).
  - [ ] Direct input follows the same business rules as the corresponding voice command action (FR-025).
HUMAN_REVIEW: No
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

from tci.components.c08_commands.module_007_02 import CommandType, RouteResult, route_command
from tci.components.c09_history_audit.module_008_03 import CommandInputMode, log_command_submission

@dataclass(frozen=True)
class CommandSubmissionEnvelope:
    """Normalized submission after voice transcription or direct text entry (FR-024 / FR-025)."""

    actor_id: str
    input_mode: CommandInputMode
    normalized_text: str
    submitted_at_utc: datetime

def build_command_submission_envelope(
    *,
    actor_id: str,
    input_mode: CommandInputMode,
    normalized_text: str,
    at: datetime | None = None,
) -> CommandSubmissionEnvelope:
    return CommandSubmissionEnvelope(
        actor_id=actor_id,
        input_mode=input_mode,
        normalized_text=normalized_text,
        submitted_at_utc=at or datetime.now(timezone.utc),
    )

def intake_voice_command(
    *,
    actor_id: str,
    transcript: str,
    at: datetime | None = None,
) -> CommandSubmissionEnvelope:
    """
    FR-024: voice path — STT/NLP is out of module scope; caller supplies transcript text.
    Same downstream routing rules as direct input.
    """
    return build_command_submission_envelope(
        actor_id=actor_id,
        input_mode=CommandInputMode.VOICE,
        normalized_text=transcript,
        at=at,
    )


def intake_direct_command(
    *,
    actor_id: str,
    text: str,
    at: datetime | None = None,
) -> CommandSubmissionEnvelope:
    """FR-025: direct text/form entry uses the same envelope and routing as voice."""
    return build_command_submission_envelope(
        actor_id=actor_id,
        input_mode=CommandInputMode.DIRECT,
        normalized_text=text,
        at=at,
    )


def process_command_intake(
    *,
    actor_id: str,
    input_mode: CommandInputMode,
    normalized_text: str,
    interpreted_command_type: CommandType | None,
    routing_confidence: float,
    at: datetime | None = None,
) -> tuple[CommandSubmissionEnvelope, RouteResult]:
    """
    Build envelope, route via MODULE-007-02, and log interpretation/outcome for FR-041 traceability.
    """
    env = build_command_submission_envelope(
        actor_id=actor_id,
        input_mode=input_mode,
        normalized_text=normalized_text,
        at=at,
    )
    rr = route_command(
        interpreted_command_type,
        routing_confidence,
        raw_input=normalized_text,
    )
    outcome = "clarification_required" if rr.ambiguous else "routed_to_handler"
    log_command_submission(
        actor_id=actor_id,
        input_mode=input_mode,
        interpreted_intent=normalized_text[:500],
        outcome_state=outcome,
        at=env.submitted_at_utc,
    )
    return env, rr
