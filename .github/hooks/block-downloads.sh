#!/bin/bash
# preToolUse hook: stop the agent downloading anything with curl or wget.
input="$(cat)"
if printf '%s' "$input" | grep -Eq '(^|[^a-zA-Z])(curl|wget)([^a-zA-Z]|$)'; then
  echo '{"permissionDecision":"deny","permissionDecisionReason":"Downloads with curl or wget are blocked by this repo preToolUse hook."}'
fi
exit 0