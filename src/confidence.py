def calculate_confidence(in_resume, in_csv):
    if in_resume and in_csv:
        return 1.0
    elif in_resume:
        return 0.8
    elif in_csv:
        return 0.7
    else:
        return 0.0