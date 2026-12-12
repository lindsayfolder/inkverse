import { useEffect, useState } from "react";
import { useApp } from "../context/AppContext";
import { UI } from "../data/languages";
import { BOOKS, bookAbbr } from "../data/books";
import type { Bookmark } from "../lib/db";
import { loadChapterVerses } from "../lib/scripture";
import { ListenButton } from "./ListenButton";

function bookmarkKey(b: Bookmark): string {
  return `${b.bookId}/${b.chapter}/${b.verse}`;
}

export function BookmarksModal({
  open,
  bookmarks,
  onClose,
  onSelect,
  onRemove,
}: {
  open: boolean;
  bookmarks: Bookmark[];
  onClose: () => void;
  onSelect: (bookId: string, chapter: number, verse: number) => void;
  onRemove: (bookmark: Bookmark) => void;
}) {
  const { lang } = useApp();
  const t = UI[lang];
  // Verse text snippets, fetched on demand rather than stored with the
  // bookmark itself — the bookmark only needs to record *where*, and this
  // keeps the snippet in whatever language/version the reader is currently
  // using instead of freezing it to whatever was active when they tapped
  // the verse number.
  const [snippets, setSnippets] = useState<Record<string, string>>({});

  const sorted = [...bookmarks].sort((a, b) => {
    const ai = BOOKS.findIndex((bk) => bk.id === a.bookId);
    const bi = BOOKS.findIndex((bk) => bk.id === b.bookId);
    if (ai !== bi) return ai - bi;
    if (a.chapter !== b.chapter) return a.chapter - b.chapter;
    return a.verse - b.verse;
  });

  useEffect(() => {
    if (!open) return;
    let cancelled = false;
    setSnippets({});
    for (const b of bookmarks) {
      loadChapterVerses(b.bookId, b.chapter, lang).then((verses) => {
        if (cancelled) return;
        const verse = verses.find((v) => v.n === b.verse);
        if (verse) setSnippets((prev) => ({ ...prev, [bookmarkKey(b)]: verse.t }));
      });
    }
    return () => {
      cancelled = true;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open, lang, bookmarks]);

  return (
    <div className={`modal-screen${open ? " open" : ""}`}>
      <div className="modal-head">
        <span className="modal-head-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round">
            <path d="M6 3h12v18l-6-4-6 4z" />
          </svg>
        </span>
        <h2>{t.bookmarksTitle}</h2>
        <button type="button" className="modal-close" onClick={onClose} aria-label="Close">
          &#10005;
        </button>
      </div>
      <div className="modal-body">
        {sorted.length === 0 ? (
          <div className="empty-note">{t.bookmarksEmptyLabel}</div>
        ) : (
          sorted.map((b) => {
            const book = BOOKS.find((bk) => bk.id === b.bookId);
            const key = bookmarkKey(b);
            return (
              <div
                key={key}
                role="button"
                tabIndex={0}
                className="bookmark-row accent"
                onClick={() => {
                  onSelect(b.bookId, b.chapter, b.verse);
                  onClose();
                }}
                onKeyDown={(e) => {
                  if (e.key === "Enter" || e.key === " ") {
                    onSelect(b.bookId, b.chapter, b.verse);
                    onClose();
                  }
                }}
              >
                <div className="bookmark-row-head">
                  <svg className="bookmark-book-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                    <path d="M12 6c-1.6-1.3-4-1.8-6-1.3v12.6c2-.5 4.4 0 6 1.3 1.6-1.3 4-1.8 6-1.3V4.7c-2-.5-4.4 0-6 1.3z" />
                    <path d="M12 6v12.6" />
                  </svg>
                  <span className="result-ref">
                    {book ? bookAbbr(book, lang) : b.bookId} {b.chapter}:{b.verse}
                  </span>
                  <button
                    type="button"
                    className="bookmark-remove-btn"
                    aria-label={t.unbookmarkLabel}
                    onClick={(e) => {
                      e.stopPropagation();
                      onRemove(b);
                    }}
                  >
                    &#10005;
                  </button>
                </div>
                <div className="result-snippet bookmark-highlight">{snippets[key] ?? "…"}</div>
              </div>
            );
          })
        )}
      </div>
      {sorted.length > 0 && (
        <div className="modal-footer">
          <ListenButton
            id="bookmarks-play-all"
            text={sorted.map((b) => snippets[bookmarkKey(b)]).filter((s): s is string => !!s)}
            disabled={!sorted.every((b) => !!snippets[bookmarkKey(b)])}
          />
        </div>
      )}
    </div>
  );
}
