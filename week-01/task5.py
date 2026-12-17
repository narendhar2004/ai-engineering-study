def generate_summary(*scores: float, pass_mark: float = 50.0, **metadata) -> dict:
    if not scores:
        return {}

    passed = sum(1 for s in scores if s>=pass_mark)
    failed = len(scores) - passed
    return {
        "min": min(scores),
        "max": max(scores),
        "avg": round(sum(scores)/len(scores), 2),
        "passed": passed,
        "failed": failed,
        "metadata": metadata
    }

report = generate_summary(78, 45, 92, 60, 38, student="Arun", subject="AI Foundations")
meta = report["metadata"]
print("=== Score Summary ===")
print(f"Student: {meta.get('student', 'N/A')} | Subject: {meta.get('subject', 'N/A')}")
print(f"Min: {report['min']} | Max: {report['max']} | Average: {report['avg']}")
print(f"Passed: {report['passed']} | Failed: {report['failed']}")
