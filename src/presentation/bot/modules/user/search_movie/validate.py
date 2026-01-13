def validate_search_query(value: str) -> str:
    query = value.strip()

    if not query:
        raise ValueError("Введите название фильма")

    if len(query) < 2:
        raise ValueError("Минимум 2 символа")

    return query