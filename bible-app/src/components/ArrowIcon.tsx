// A drawn arrow instead of the Unicode &larr;/&rarr; glyph every nav/back
// button used to render as plain text. Android's WebView was substituting
// a thin fallback font for that one character specifically -- the
// surrounding bold label text renders at full weight right next to it, just
// not the arrow glyph itself -- so no CSS font-weight on the button ever
// touched it. A vector path has no font to fall back on, and fill="currentColor"
// keeps it matching whatever color each button already uses (azure, ink,
// gold-strong, etc.) without needing a prop for it.
export function ArrowIcon({ dir }: { dir: "left" | "right" }) {
  return (
    <svg
      aria-hidden="true"
      width="1em"
      height="1em"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="2.75"
      strokeLinecap="round"
      strokeLinejoin="round"
      style={{ display: "inline-block", verticalAlign: "-0.125em", flex: "none" }}
    >
      {dir === "left" ? <path d="M19 12H5M12 19l-7-7 7-7" /> : <path d="M5 12h14M12 5l7 7-7 7" />}
    </svg>
  );
}
