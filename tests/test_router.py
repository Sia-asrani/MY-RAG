from parser.chunk_router import detect_chunk_type

tests = [
    "4.8 Attendance Requirements",
    "4.8.2 Attendance below 75%",
    "Department of Hotel Management",
    "KEY FEATURES",
    "CORE COMPETENCIES",
    "HA1101 Food Production Foundation - I",
    "Some random sentence"
]

for test in tests:

    result = detect_chunk_type(test)

    print(f"{test}")
    print(f"-> {result}")
    print("-" * 50)