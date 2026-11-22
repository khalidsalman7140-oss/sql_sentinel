"""Authenticated, non-persistent static classification. No URL fetching or code execution."""

from urllib.parse import parse_qsl, urlsplit
from fastapi import Depends, HTTPException, Request
from pydantic import BaseModel, Field
from typing import Literal
from input_formats import extract


class Submission(BaseModel):
    mode: Literal["text", "sql", "code", "logs", "lines", "url", "http", "json", "form"]
    content: str = Field(min_length=1, max_length=20000)


def fields_for(mode, content):
    if mode == "url":
        parsed = urlsplit(content.strip())
        if (
            parsed.scheme not in {"http", "https"}
            or not parsed.hostname
            or parsed.username
            or parsed.password
        ):
            raise ValueError("Provide an absolute HTTP(S) URL without credentials")
        fields = [("path", parsed.path)] if parsed.path not in ("", "/") else []
        fields += [
            (f"query field {i+1}", value)
            for i, (_, value) in enumerate(parse_qsl(parsed.query, max_num_fields=63))
            if value.strip()
        ]
    elif mode in ("lines", "logs"):
        fields = [
            (f"line {i+1}", line)
            for i, line in enumerate(content.splitlines())
            if line.strip()
        ]
    else:
        fields = extract("text" if mode in ("text", "sql", "code") else mode, content)
    if not 1 <= len(fields) <= 64:
        raise ValueError("Expected 1 to 64 nonempty text fields")
    return fields


def install(app, admin, rate):
    @app.post("/api/security-analysis")
    def analyze(payload: Submission, request: Request, session=Depends(admin)):
        rate("manual-analysis", 20)
        try:
            fields = fields_for(payload.mode, payload.content)
        except (ValueError, RecursionError, UnicodeError):
            raise HTTPException(
                422, "Invalid input for the selected format or analysis limits exceeded"
            ) from None
        result = request.app.state.detector.analyze(fields)
        result["severity"] = (
            "high" if result["label"] == "SQL Injection" else "informational"
        )
        result["recommendations"] = (
            [
                "Verify parameterized queries and review the identified input location. A model signal is not proof of compromise."
            ]
            if result["severity"] == "high"
            else [
                "A Normal score does not establish safety. Continue using parameterized queries and input validation."
            ]
        )
        # Report location and explanatory n-grams, but never return complete raw values.
        return result
