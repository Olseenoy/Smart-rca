def rule_based_root_cause(issue, machine):
    """
    Rule-based root cause analysis based on issue and machine.
    Returns: (root_cause, priority)
    """
    issue = issue.lower().strip() if isinstance(issue, str) else ""
    machine = machine.lower().strip() if isinstance(machine, str) else ""
    
    if "low overlap" in issue:
        return "short end hook length", "High"
    elif "seam thickness" in issue:
        return "tightness/openness of the operation roller", "High"
    elif "lacquer" in issue:
        if "uncured" in issue:
            return "inadequate oven heating temperature", "Medium"
        return "mispositioning of powder arm", "Medium"
    elif "label" in issue:
        return "unbalanced machine settings", "Medium"
    elif "pressure" in issue or "thermal shock" in issue:
        return "stop in pressure fluctuation", "Low"
    else:
        return "unknown", "Low"

def llm_root_cause_analysis(issue, machine, root_cause):
    """
    LLM-based root cause analysis for unknown or ambiguous root causes.
    Placeholder for Grok API integration.
    """
    if root_cause in ["unknown", "yet to be ascertained"]:
        # Placeholder for LLM API call
        # Replace with actual xAI Grok API call (refer to https://x.ai/api)
        prompt = (
            f"Given the issue '{issue}' on machine '{machine}', analyze the potential root cause "
            "and suggest corrective actions in the context of a canning and packaging process."
        )
        # Simulated LLM response (replace with actual API call)
        return (
            f"Potential root cause for '{issue}' on '{machine}': Possible misalignment or wear in the machine components. "
            "Recommended actions: Inspect and realign the affected components, perform maintenance checks, "
            "and ensure proper calibration."
        )
    return root_cause