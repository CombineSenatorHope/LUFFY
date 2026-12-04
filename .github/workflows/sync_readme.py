#!/usr/bin/env python3
"""Apply the main-to-dev TODO synchronization to README.md."""
import pathlib
import subprocess


def main() -> None:
    baseline = subprocess.check_output(
        ["git", "show", "origin/main:README.md"],
        text=True,
        encoding="utf-8",
    )
    lines = baseline.splitlines(keepends=True)

    removals = [
        "- [ ] **luffy/deepscaler/utils.py:45** - Implement OpenAI API client initialization",
        "- [ ] **luffy/deepscaler/utils.py:46** - Add proper authentication handling",
        "- [ ] **luffy/deepscaler/utils.py:47** - Implement exponential backoff retry logic for rate limits",
        "- [ ] **luffy/deepscaler/utils.py:48** - Add comprehensive error handling for different API errors",
        "- [ ] **luffy/deepscaler/utils.py:49** - Implement response parsing and validation",
        "- [ ] **luffy/verl/verl/protocol.py:114** - Implement batch dimension folding for efficient processing",
        "- [ ] **luffy/verl/verl/protocol.py:115** - Add validation for batch size compatibility",
        "- [ ] **luffy/verl/verl/protocol.py:116** - Handle edge cases where batch_size is not divisible by new_batch_size",
        "- [ ] **luffy/verl/verl/protocol.py:131** - Implement batch dimension unfolding functionality",
        "- [ ] **luffy/verl/verl/protocol.py:132** - Add support for variable batch dimensions",
        "- [ ] **luffy/verl/verl/protocol.py:134** - Handle non-tensor batch data reshaping properly",
    ]

    updates = [
        (
            "- [ ] **luffy/deepscaler/utils.py:50** - Add logging for API calls and errors",
            "- [ ] **luffy/deepscaler/utils.py:45** - Add logging for API calls and errors",
        ),
        (
            "- [ ] **luffy/deepscaler/utils.py:51** - Support batch processing for multiple prompts",
            "- [ ] **luffy/deepscaler/utils.py:46** - Support batch processing for multiple prompts",
        ),
        (
            "- [ ] **luffy/deepscaler/utils.py:52** - Add timeout configuration for API calls",
            "- [ ] **luffy/deepscaler/utils.py:47** - Add timeout configuration for API calls",
        ),
        (
            "- [ ] **luffy/deepscaler/utils.py:88** - Implement Vertex AI initialization and authentication",
            "- [ ] **luffy/deepscaler/utils.py:107** - Implement Vertex AI initialization and authentication",
        ),
        (
            "- [ ] **luffy/deepscaler/utils.py:89** - Configure safety settings for content generation",
            "- [ ] **luffy/deepscaler/utils.py:108** - Configure safety settings for content generation",
        ),
        (
            "- [ ] **luffy/deepscaler/utils.py:90** - Set up GenerativeModel with proper system instructions",
            "- [ ] **luffy/deepscaler/utils.py:109** - Set up GenerativeModel with proper system instructions",
        ),
        (
            "- [ ] **luffy/deepscaler/utils.py:91** - Implement retry logic with exponential backoff",
            "- [ ] **luffy/deepscaler/utils.py:110** - Implement retry logic with exponential backoff",
        ),
        (
            "- [ ] **luffy/deepscaler/utils.py:92** - Add comprehensive error handling for API access issues",
            "- [ ] **luffy/deepscaler/utils.py:111** - Add comprehensive error handling for API access issues",
        ),
        (
            "- [ ] **luffy/deepscaler/utils.py:93** - Handle rate limiting and quota management",
            "- [ ] **luffy/deepscaler/utils.py:112** - Handle rate limiting and quota management",
        ),
        (
            "- [ ] **luffy/deepscaler/utils.py:94** - Implement response validation and text extraction",
            "- [ ] **luffy/deepscaler/utils.py:113** - Implement response validation and text extraction",
        ),
        (
            "- [ ] **luffy/deepscaler/utils.py:95** - Add support for different generation configurations",
            "- [ ] **luffy/deepscaler/utils.py:114** - Add support for different generation configurations",
        ),
        (
            "- [ ] **luffy/verl/verl/protocol.py:117** - Optimize memory usage during tensor reshaping",
            "- [ ] **luffy/verl/verl/protocol.py:114** - Optimize memory usage during tensor reshaping",
        ),
        (
            "- [ ] **luffy/verl/verl/protocol.py:118** - Add support for different tensor types and shapes",
            "- [ ] **luffy/verl/verl/protocol.py:115** - Add support for different tensor types and shapes",
        ),
        (
            "- [ ] **luffy/verl/verl/protocol.py:133** - Optimize tensor view operations for performance",
            "- [ ] **luffy/verl/verl/protocol.py:136** - Optimize tensor view operations for performance",
        ),
        (
            "- [ ] **luffy/verl/verl/protocol.py:135** - Add error handling for invalid batch dimensions",
            "- [ ] **luffy/verl/verl/protocol.py:137** - Add error handling for invalid batch dimensions",
        ),
        (
            "- [ ] **luffy/verl/verl/protocol.py:156** - (zhangchi.usc1992) add consistency check",
            "- [ ] **luffy/verl/verl/protocol.py:169** - (zhangchi.usc1992) add consistency check",
        ),
        (
            "- [ ] **luffy/verl/verl/protocol.py:252** - we can actually lift this restriction if needed",
            "- [ ] **luffy/verl/verl/protocol.py:265** - we can actually lift this restriction if needed",
        ),
        (
            "- [ ] **luffy/verl/verl/protocol.py:338** - (zhangchi.usc1992) whether to copy",
            "- [ ] **luffy/verl/verl/protocol.py:351** - (zhangchi.usc1992) whether to copy",
        ),
    ]

    removal_set = set(removals)
    update_map = dict(updates)
    output = []
    removed = 0
    updated = 0

    for line in lines:
        body = line[:-1] if line.endswith("\n") else line
        if body in removal_set:
            removed += 1
            continue
        if body in update_map:
            newline = "\n" if line.endswith("\n") else ""
            output.append(update_map[body] + newline)
            updated += 1
            continue
        output.append(line)

    if removed != len(removals):
        raise SystemExit(f"Removed {removed} lines, expected {len(removals)}")
    if updated != len(updates):
        raise SystemExit(f"Updated {updated} lines, expected {len(updates)}")

    pathlib.Path("README.md").write_text("".join(output), encoding="utf-8", newline="")
    print(f"README synchronized: removed={removed}, updated={updated}")


if __name__ == "__main__":
    main()
