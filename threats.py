"""Prioritize agent risks. Scores are illustrative ordinal estimates."""
RISKS = [
    ("Retrieved document", "Untrusted instructions", 4, 5, "Separate data from instructions", 2),
    ("Tool call", "Excessive permissions", 3, 5, "Allow only required operations", 1),
    ("Conversation log", "Personal data retained", 4, 4, "Redact before logging", 2),
    ("External message", "Unapproved recipient", 3, 4, "Confirm destination", 1),
]


def rank(rows):
    result = []
    for asset, risk, likelihood, impact, control, residual in rows:
        if not (1 <= residual <= likelihood <= 5 and 1 <= impact <= 5):
            raise ValueError(asset)
        result.append((likelihood * impact, residual * impact, asset, risk, control))
    return sorted(result, reverse=True)


if __name__ == "__main__":
    for before, after, asset, risk, control in rank(RISKS):
        print(f"{before:2} -> {after:2}  {asset} | {risk} | {control}")
