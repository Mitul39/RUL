"""
Copilot service — deterministic, template-based natural-language generation.

No LLM, no external API calls, no network access.
All output is composed from formatted string templates using the ML model's
own outputs (RUL, health probabilities, sensor degradation, readiness).
"""


def generate_explanation(
    engine_id: str,
    rul: float,
    health_probs: list,
    top_sensors: list[str],
    readiness: dict,
) -> str:
    """
    Compose a natural-language readiness explanation for a single engine.

    Parameters
    ----------
    engine_id    : str   — engine identifier
    rul          : float — predicted RUL (cycles)
    health_probs : list  — [P(Healthy), P(Warning), P(Critical)] from model head
    top_sensors  : list  — up to 3 sensor names with highest degradation magnitude
    readiness    : dict  — output of mission.get_readiness()

    Returns
    -------
    str — human-readable explanation paragraph
    """
    status = readiness["status"]
    cycles_to_mission = readiness["cycles_to_mission"]
    fails_before_mission = readiness["fails_before_mission"]

    # Health label derived from probabilities (index 0=Healthy, 1=Warning, 2=Critical)
    health_labels = ["Healthy", "Warning", "Critical"]
    health_idx = int(max(range(len(health_probs)), key=lambda i: health_probs[i]))
    health_label = health_labels[health_idx] if health_idx < len(health_labels) else "Unknown"
    health_pct = health_probs[health_idx] * 100 if health_probs else 0.0

    # Sensor list text
    if top_sensors:
        sensor_text = ", ".join(top_sensors[:3])
    else:
        sensor_text = "no dominant sensors identified"

    # Mission window sentence
    if fails_before_mission:
        mission_sentence = (
            f"This engine is projected to reach end-of-life in {rul:.0f} cycles, "
            f"which is before the next mission window ({cycles_to_mission} cycles away) — "
            f"immediate action is required."
        )
    elif cycles_to_mission <= 0:
        mission_sentence = (
            f"The mission window has already been reached; "
            f"the engine has {rul:.0f} cycles of predicted life remaining."
        )
    else:
        margin = rul - cycles_to_mission
        mission_sentence = (
            f"The engine is expected to survive the next mission window "
            f"({cycles_to_mission} cycles away) with a margin of approximately "
            f"{margin:.0f} cycles."
        )

    explanation = (
        f"Engine {engine_id} is classified {status}. "
        f"Predicted remaining useful life is {rul:.0f} cycles "
        f"(health state: {health_label}, {health_pct:.0f}% confidence), "
        f"with degradation concentrated in {sensor_text}. "
        f"{mission_sentence}"
    )
    return explanation
