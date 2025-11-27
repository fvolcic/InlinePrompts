"""Tests for inline_prompts package."""

import inline_prompts


def test_version():
    """Test that version is defined."""
    assert inline_prompts.__version__ == "0.1.0"

def test_simple_inline_prompt():
    """Test simple inline prompt"""
    prompt = inline_prompts.inline_prompt("""
    Hello.
    How are you?
    """)

    expect = "Hello.\nHow are you?"

    assert prompt == expect

def test_inline_prompt_with_indentation():
    """Test inline prompt with indentation"""
    prompt = inline_prompts.inline_prompt("""
        This is a test.
            This line is indented.
        Back to previous indentation.
    """)

    expect = "This is a test.\n    This line is indented.\nBack to previous indentation."

    assert prompt == expect

def test_inline_prompt_with_blank_lines():
    """Test inline prompt with blank lines"""
    prompt = inline_prompts.inline_prompt("""
    First line.

    Second line after a blank line.

        Indented line after another blank line.
    """)

    expect = "First line.\n\nSecond line after a blank line.\n\n    Indented line after another blank line."

    assert prompt == expect

def test_inline_prompt_with_no_leading_trailing_newlines():
    """Test inline prompt with no leading/trailing newlines"""
    prompt = inline_prompts.inline_prompt("""This is a single line prompt.""")

    expect = "This is a single line prompt."

    assert prompt == expect

def test_inline_prompt_with_extra_leading_newline():
    """Test inline prompt with extra leading newline"""
    prompt = inline_prompts.inline_prompt("""


    Leading newlines should be removed.
    """)

    expect = "Leading newlines should be removed."

    assert prompt == expect

def test_inline_prompt_with_extra_trailing_newline():
    """Test inline prompt with extra trailing newline"""
    prompt = inline_prompts.inline_prompt("""
    Trailing newlines should be removed.


    """)

    expect = "Trailing newlines should be removed."

    assert prompt == expect

def test_inline_prompt_with_first_line_indented():
    """Test inline prompt with first line indented"""
    prompt = inline_prompts.inline_prompt("""
        First line is indented.
    Second line is not.
    """)

    expect = "    First line is indented.\nSecond line is not."

    assert prompt == expect