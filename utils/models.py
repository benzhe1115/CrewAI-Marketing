from typing import Any


def stringify_crew_output(output: Any) -> str:
    if output is None:
        return ""

    raw = getattr(output, "raw", None)
    if raw:
        return str(raw)

    result = getattr(output, "result", None)
    if result:
        return str(result)

    return str(output)
