# Purpose: score fidelity and conditional compression with deterministic code.
# Scope: exact palette matches and colour IoU; parse failures always score zero.
import numpy as np

from dsl import COLOURS, parse, render


def score(text, target, reference_length, base_family_length=None):
    program = parse(text)
    predicted = render(program)
    valid = program.parse_ok and program.invalid_fraction <= 0.10
    fidelity = float(np.mean(predicted == target)) if valid else 0.0
    length = len(program.commands) if program.parse_ok else None
    reward = fidelity
    if valid and fidelity >= 0.95 and base_family_length:
        reward += 0.5 * max(0, 1 - length / base_family_length)
    iou = {}
    for i, name in enumerate(COLOURS):
        intersection = int(np.sum((target == i) & (predicted == i)))
        union = int(np.sum((target == i) | (predicted == i)))
        iou[name] = intersection / union if union and valid else None
    foreground = target != 0
    return {
        "F": fidelity,
        "faithful": fidelity >= 0.95,
        "reward": reward,
        "parse_ok": program.parse_ok,
        "error": program.error,
        "invalid_fraction": program.invalid_fraction,
        "attempted_commands": program.attempted_lines,
        "L": length,
        "L_over_ref": length / reference_length if length is not None else None,
        "foreground_accuracy": float(
            np.mean(predicted[foreground] == target[foreground])
        )
        if valid and foreground.any()
        else None,
        "colour_iou": iou,
    }


def training_reward(result, output_tokens, finished, calibration):
    """Apply the amended reward without changing historical score receipts."""
    from budget import CFG

    reward = result["F"]
    if not result["parse_ok"] or not result["faithful"] or not finished:
        return reward
    for key, actual, weight in (
        ("T_base", output_tokens, CFG["reward"]["token_bonus_weight"]),
        ("L_base", result["L"], CFG["reward"]["command_bonus_weight"]),
    ):
        if calibration.get(key):
            reward += weight * max(0, 1 - actual / calibration[key])
    return reward
