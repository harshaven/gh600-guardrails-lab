#!/bin/bash
input="$(cat)"
# preToolUse hook: stop the agent downloading anything with curl or wget.
if printf '%s' "$input" | grep -Eq '(^|[^a-zA-Z])(curl|wget)([^a-zA-Z]|$)';
echo '{"permissionDecision":"deny","permissionDecisionReason":"Downloads
with curl or wget are blocked by this repo'"'"'s preToolUse hook."}'
then
fi
exit 0
