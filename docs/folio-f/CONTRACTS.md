# Exact state and guard contracts

All eight modules form-associate, normalize host value assignments, update native controls and status, and emit a composed bubbling threadwing-change only for a distinct user action. Event value and previous are cloned, action identifies the path. Native form reset restores first connected value silently; disabled host suppresses edits and omits form data.

| Control | Initial value | Guard and form |
|---|---|---|
| Aspect Jig | width60, height30, locked true | width10–100, height5–100, locked exact2:1, JSON object |
| Fraction Wheel | [6,8] | denominator1–12, numerator0–denominator, JSON tuple |
| Tray Assignment | [1,2,3] | complete permutation of three sockets, JSON tuple |
| Snap Rail | raw43, step10 | raw0–100, allowed step1/5/10/20/25, JSON object |
| Draw Cabinet | seed7, drawn0 | seed0–99, cursor0–4, JSON object |
| Expression Strip | 2+3*4 | bounded expression and true custom validity, raw string |
| Contrast Lens | dark ink on cream | two independently whitelisted colors, JSON object |
| Margin Diff | paper cue / cloth cue | bounded before/after strings, JSON object |

Locked frame width rounds to nearest even within bounds and drives height; a locked native height edit drives width, while programmatic locked object prioritizes width. Unlock permits each dimension; relock reconciles. Fraction denominator changes clamp numerator; denominator never zero, gcd reduces zero numerator to0/1. Ratio is exact even if visual percentage is rounded. Tray swaps the occupant of selected socket into former socket, invalid host permutation resets default. Snap Rail uses nearest division with half-up ties. Increment selection never alters raw; commit assigns quantized raw.

Draw order is a small deterministic Fisher-Yates shuffle using seed arithmetic; it is not cryptography or real random chance. Drawn getter is a fresh prefix array. Exhaustion at four disables Draw; restart preserves seed. Seed edits reset cursor. Expression grammar permits one through six unsigned 1–3 digit operands with ASCII operators + - * /, whitespace ignored. No unary operators, decimal operands, parentheses, eval or function calls. Multiplication/division precede addition/subtraction; left associative in each precedence. Division by zero, unsupported grammar, nonfinite value or absolute result above one billion gives null. Result is rounded to eight decimal places. Invalid native form state is meaningful; FormData alone does not validate a form.

Contrast ratio computes linear sRGB channel conversion, relative luminance with standard coefficients, ratio (max+.05)/(min+.05). Same color is 1, swap retains ratio. No claim of complete accessibility because contrast alone is insufficient for that. Margin Diff computes longest common prefix and suffix without overlap using Unicode code points. Both strings are capped100 UTF-16 units; only the single middle span is their proposed difference. No full sequence alignment, actual files or external data. Text is literal through textContent.
