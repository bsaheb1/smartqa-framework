"""
AI Test Case Generator
======================
Uses Claude (Anthropic API) to generate BDD-style test cases
from plain English feature descriptions.

Usage:
    python ai_testgen/generate_tests.py

Requirements:
    pip install anthropic
    export ANTHROPIC_API_KEY=your_key_here
"""

import os
import anthropic
from datetime import datetime


def generate_test_cases(
    feature_description: str,
    output_format: str = "gherkin",
    num_cases: int = 5
) -> str:
    """
    Generate test cases using Claude AI from a feature description.

    Args:
        feature_description: Plain English description of the feature to test
        output_format: 'gherkin' for BDD scenarios or 'pytest' for Python test stubs
        num_cases: Number of test cases to generate

    Returns:
        Generated test cases as a string
    """
    client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

    if output_format == "gherkin":
        prompt = f"""You are a senior QA automation engineer with 12+ years of experience.
Generate exactly {num_cases} detailed Gherkin BDD test scenarios for the following feature.

Feature: {feature_description}

Rules:
- Cover happy path, negative cases, and edge cases
- Use clear Given/When/Then format
- Be specific with test data
- Return ONLY the Gherkin scenarios, no explanations

Format:
Scenario: [scenario title]
  Given [precondition]
  When [action]
  Then [expected result]
"""
    else:  # pytest format
        prompt = f"""You are a senior QA automation engineer with 12+ years of experience.
Generate exactly {num_cases} pytest test function stubs with docstrings for the following feature.

Feature: {feature_description}

Rules:
- Cover happy path, negative cases, and edge cases
- Include descriptive docstrings
- Use Playwright with Python syntax
- Return ONLY the Python code, no explanations
"""

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}]
    )

    return message.content[0].text


def save_generated_tests(feature: str, content: str, fmt: str):
    """Save generated tests to a file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    ext = "feature" if fmt == "gherkin" else "py"
    filename = f"ai_testgen/generated_{timestamp}.{ext}"

    with open(filename, "w") as f:
        if fmt == "gherkin":
            f.write(f"Feature: {feature}\n\n")
        f.write(content)

    print(f"\n✅ Saved to: {filename}")
    return filename


def main():
    print("=" * 60)
    print("🤖 SmartQA — AI Test Case Generator")
    print("   Powered by Claude (Anthropic)")
    print("=" * 60)

    # Check API key
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("\n⚠️  Set your API key: export ANTHROPIC_API_KEY=your_key_here")
        print("   Get a free key at: https://console.anthropic.com\n")
        return

    # Example features to generate tests for
    features = [
        {
            "description": "User registration with email and password validation on an e-commerce site",
            "format": "gherkin",
            "count": 5
        },
        {
            "description": "Product search with filters for category, price range, and ratings",
            "format": "pytest",
            "count": 4
        }
    ]

    for feature in features:
        print(f"\n📋 Feature: {feature['description']}")
        print(f"   Format: {feature['format'].upper()} | Cases: {feature['count']}")
        print("-" * 60)

        generated = generate_test_cases(
            feature_description=feature["description"],
            output_format=feature["format"],
            num_cases=feature["count"]
        )

        print(generated)
        save_generated_tests(feature["description"][:30], generated, feature["format"])

    print("\n" + "=" * 60)
    print("✨ AI test generation complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
