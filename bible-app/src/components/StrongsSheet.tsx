import type { StrongsEntry } from "../lib/strongs";

// Strong's numbers are prefixed by testament/language on their own (H for
// the Hebrew/Aramaic OT, G for the Greek NT) -- reading that first
// character rather than storing a separate field keeps the data from
// having two places that could disagree with each other.
function strongsLanguage(num: string): string {
  return num.startsWith("H") ? "Hebrew" : "Greek";
}

export function StrongsSheet({ entry, onClose }: { entry: StrongsEntry | null; onClose: () => void }) {
  return (
    <div className={`strongs-sheet-wrap${entry ? " show" : ""}`} onClick={(e) => e.target === e.currentTarget && onClose()}>
      {entry && (
        <div className="strongs-sheet">
          <button type="button" className="strongs-sheet-close" aria-label="Close" onClick={onClose}>
            &#10005;
          </button>
          <div className="strongs-sheet-lang">{strongsLanguage(entry.n)}</div>
          <div className="strongs-sheet-head">
            <span className="strongs-sheet-word">{entry.g}</span>
            <span className="strongs-sheet-num">{entry.n}</span>
          </div>
          <div className="strongs-sheet-translit">{entry.t}</div>
          <div className="strongs-sheet-gloss" dangerouslySetInnerHTML={{ __html: entry.gl }} />
        </div>
      )}
    </div>
  );
}
