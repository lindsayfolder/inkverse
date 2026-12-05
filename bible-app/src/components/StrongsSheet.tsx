import type { StrongsEntry } from "../lib/strongs";

export function StrongsSheet({ entry, onClose }: { entry: StrongsEntry | null; onClose: () => void }) {
  return (
    <div className={`strongs-sheet-wrap${entry ? " show" : ""}`} onClick={(e) => e.target === e.currentTarget && onClose()}>
      {entry && (
        <div className="strongs-sheet">
          <button type="button" className="strongs-sheet-close" aria-label="Close" onClick={onClose}>
            &#10005;
          </button>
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
