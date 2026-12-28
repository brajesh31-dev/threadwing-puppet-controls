# Accessible interaction

Original decorative imagery has empty alt text; native inputs and status values communicate actual state. Matrix cells have dynamic row/column accessible labels and actual order reflects transposition; standard number inputs and a checkbox for orientation. Union Spool uses six labeled native number fields, text status for merged spans and coverage; color-only strip geometry is not required for interpretation.

Index Drawer implements native text combobox with listbox, aria-expanded, aria-controls, aria-activedescendant and selected option status. Keyboard Up/Down moves active candidate, Enter commits, Escape dismisses. Native text editing remains possible; pointer and touch option choice share actual state. Blur closes list. The local status describes selected label and match count. Manual screen reader review is distinct from browser assertions.

Page Slicer has labeled size select and previous/next native buttons with accurate boundaries. Actual numbered list starts at slice index. Radix Press names decimal, radix and reverse numeral inputs; invalid reverse draft has aria-invalid and textual reason. Draft Seal labels all fields, exposes whether draft is dirty and provides Apply and Cancel with return to tone focus; native form value is committed only. Curve String has three labeled ranges and numeric evaluated output. Date Span has two native labeled date inputs and exact day count/weekday status; no date visual-only interpretation.

All transitions reduced under prefers-reduced-motion; no audio. Browser tests verify DOM/keyboard/pointer/touch state and form behavior; they do not certify full accessibility compliance.
