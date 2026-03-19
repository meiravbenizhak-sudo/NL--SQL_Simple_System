def validate_sql(query):

    forbidden = ["DROP", "DELETE", "INSERT", "UPDATE"]

    for word in forbidden:
        if word in query.upper():
            raise ValueError("Unsafe SQL detected")

    return True