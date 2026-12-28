# Exact local state contracts

Each element is form-associated with a normalized value, disabled state, and user-only composed bubbling threadwing-change {value,previous,action}. Arrays and objects are cloned. Programmatic state and native form reset are silent. First connected committed state becomes reset default; disabled omits form value.

| Mechanism | Initial | Form and guard |
|---|---|---|
| Matrix Slate | cells1..6, transposed false | integer canonical cells0–9 and transpose flag, JSON |
| Union Spool | [10,35], [25,55], [70,90] | three normalized pairs and computed union, JSON |
| Index Drawer | query/selected empty | six fixed fictional suggestions, query limit40 UTF-16, JSON |
| Page Slicer | page1, size3 | size3/4/6, page bounded, retain anchor, JSON |
| Radix Press | number42, radix16 | canonical integer0–4095, radix2/8/10/16, JSON |
| Draft Seal | amber,3,center | committed tone/weight/align, independent draft, JSON |
| Curve String | y1=30,y2=70,t=50 | integer ordinates/progress0–100; actual cubic evaluation, JSON |
| Date Span | 2028-02-28…2028-03-01 | valid ordered ISO dates within 2028, JSON |

Matrix cells remain original row-major; transpose display order [0,3,1,4,2,5] and readonly nested matrix; native edit maps by canonical index. Restore numbers preserves orientation. Union ignores zero-length intervals, merges nonempty touching/overlapping ranges and sums lengths; host pair sorts and native endpoint edits clamp to peer. Readonly merged arrays fresh.

Index query editing clears selected; filtered suggestions are case-insensitive substring of fixed labels. Arrow Down/Up changes transient active option, Enter commits that suggestion, Escape closes list. Pointer/touch choice commits exact label. Transient list state is not form. Selection/query are both local value. Page Size change uses old first index and floor(index/newSize)+1; fixed twelve-item list, readonly slice.

Radix canonical number is distinct from reverse numeral draft. Only supported radix characters and value≤4095 accepted. Invalid draft retained with aria-invalid and status, no committed change/form update; valid edit or decimal/radix/programmatic reset clears error. No real credential or calculator security claims. Draft Seal transient draft getter cloned; actual form retains committed value until successful Apply. Dirty compares whole normalized object; Cancel does not emit; host value/attribute and native reset discard draft. 

Curve String uses y cubic with t normalized0–1: 3(1−t)²ty1 + 3(1−t)t²y2 + 100t³. Fixed x handles at⅓ and⅔ give linear x≈t, actual SVG path and marker. Abstract UI interpolation, not physical trajectory. Date Span actual UTC arithmetic counts inclusive days and Monday–Friday subset; no holiday/calendar external state. Dates bounded fictional leap year2028, native crossing clamps to peer, host setter sorts; no real bookings.
