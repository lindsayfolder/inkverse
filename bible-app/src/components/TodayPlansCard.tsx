import { BOOKS } from "../data/books";
import { fmt, type LangKey, type UiStrings } from "../data/languages";
import type { TodayPlanEntry } from "../lib/readingPlans";

// Sits above the chapter header on every tab, not inside a modal -- the
// whole point is surfacing "what's next in your plans" the moment the app
// opens, instead of it staying invisible until the drawer's Plans item is
// tapped. Self-regulating: it has no dismiss state of its own, because an
// entry's own existence here is already "not done yet" -- marking a day
// complete (from here or from the Plans modal) removes it on the next
// render without anything extra to track.
export function TodayPlansCard({
  entries,
  lang,
  t,
  onGoToChapter,
  onMarkDayComplete,
  onCatchUp,
}: {
  entries: TodayPlanEntry[];
  lang: LangKey;
  t: UiStrings;
  onGoToChapter: (bookId: string, chapter: number) => void;
  onMarkDayComplete: (planId: string, dayIndex: number) => void;
  onCatchUp: (planId: string) => void;
}) {
  if (entries.length === 0) return null;

  return (
    <div className="today-plan-card">
      <div className="today-plan-title">{t.todayCardTitle}</div>
      {entries.map((entry) => {
        const total = entry.plan.days.length;
        return (
          <div key={entry.plan.id} className="today-plan-row">
            <div className="today-plan-row-head">
              <span className="today-plan-name">{entry.plan.title[lang]}</span>
              {entry.streak > 0 && (
                <span className="today-plan-streak">🔥 {fmt(t.todayStreakTpl, { n: entry.streak })}</span>
              )}
            </div>
            <div className="today-plan-day">{fmt(t.planDayTpl, { d: entry.dayIndex + 1, total })}</div>
            <div className="today-plan-readings">
              {entry.readings.map((r, i) => {
                const book = BOOKS.find((b) => b.id === r.bookId);
                return (
                  <button
                    key={i}
                    type="button"
                    className="today-plan-reading-chip"
                    onClick={() => onGoToChapter(r.bookId, r.chapter)}
                  >
                    {book ? book.label[lang] : r.bookId} {r.chapter}
                  </button>
                );
              })}
            </div>
            <div className="today-plan-actions">
              <button
                type="button"
                className="today-plan-mark-btn"
                onClick={() => onMarkDayComplete(entry.plan.id, entry.dayIndex)}
              >
                {t.todayMarkDoneButton}
              </button>
              {entry.daysBehind > 0 && (
                <button type="button" className="today-plan-catchup-btn" onClick={() => onCatchUp(entry.plan.id)}>
                  {fmt(t.todayBehindTpl, { n: entry.daysBehind })} · {t.todayCatchUpButton}
                </button>
              )}
            </div>
          </div>
        );
      })}
    </div>
  );
}
