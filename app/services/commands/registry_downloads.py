# SPDX-FileCopyrightText: 2026 mmayhew
# SPDX-License-Identifier: AGPL-3.0-only

"""Download client option checks for command-registry launches."""

import re


# Both clients accept grouped switches. Stop at value-taking flags so an
# attached filename or user-agent isn't mistaken for more switches.
_CURL_CONFIG_SHORT = re.compile(r"^-[012346:#afgijklnpqsvBGIJLMNORSVZ]*K")
_WGET_UNSAFE_SHORT = re.compile(r"^-[EbKcdxFh46mprLqSHNvV]*[ke]")
_WGET_UNSAFE_OPTIONS = (
    "--config", "--execute", "--convert-links", "--convert-file-only",
    "--local-encoding", "--remote-encoding",
)


def download_option_restriction_reason(tokens: list[str]) -> str:
    """Keep user-supplied download options out of affected client modes."""
    root = tokens[0].lower() if tokens else ""
    if root not in {"curl", "wget"}:
        return ""
    for index, token in enumerate(tokens[1:], 1):
        flag, attached, value = token.partition("=")
        if root == "wget":
            if _WGET_UNSAFE_SHORT.match(token) or (
                flag.startswith("--") and len(flag) > 2 and any(name.startswith(flag) for name in _WGET_UNSAFE_OPTIONS)
            ):
                return "wget doesn't allow link conversion, encoding overrides or custom configuration."
            continue

        # A config file can set the default protocol outside command validation.
        # Account for abbreviated long names and curl's --expand-<option> form.
        option = flag[2:].removeprefix("expand-") if flag.startswith("--") else ""
        if _CURL_CONFIG_SHORT.match(token) or (option.startswith("conf") and "config".startswith(option)):
            return "curl doesn't allow custom configuration files."
        if option.startswith("proto-d") and "proto-default".startswith(option):
            if not attached:
                value = tokens[index + 1] if index + 1 < len(tokens) else ""
            if value.lower() not in {"http", "https"}:
                return "curl --proto-default only accepts http or https. Use an explicit URL scheme."
    return ""
