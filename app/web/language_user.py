from fastapi import Request

SUPPORTED_LANGUAGE = {"uk", "en", "de"}

def get_browser_language(request: Request):
    header = request.headers.get("Accept-Language")

    if not header:
        return None

    for language in header.split(","):
        language = language.split(";")[0].strip()

        language = language.strip("-")

        if language in SUPPORTED_LANGUAGE:
            return language

    return None