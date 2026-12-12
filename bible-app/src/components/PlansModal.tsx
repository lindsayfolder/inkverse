import { useEffect, useState } from "react";
import { useApp } from "../context/AppContext";
import { fmt, UI } from "../data/languages";
import { BOOKS } from "../data/books";
import { READING_PLANS } from "../data/readingPlans";
import type { PlanProgress } from "../lib/db";
import { getProgress, nextIncompleteDay, computeStreak, daysBehind, groupReadings } from "../lib/readingPlans";
import { ArrowIcon } from "./ArrowIcon";
import { BookIcon } from "./BookIcon";

export function PlansModal({
  open,
  plans,
  onClose,
  onStart,
  onRestart,
  onMarkDayComplete,
  onGoToChapter,
  onCatchUp,
  onCancel,
}: {
  open: boolean;
  plans: PlanProgress[];
  onClose: () => void;
  onStart: (planId: string) => void;
  onRestart: (planId: string) => void;
  onMarkDayComplete: (planId: string, dayIndex: number) => void;
  onGoToChapter: (bookId: string, chapter: number) => void;
  onCatchUp: (planId: string) => void;
  onCancel: (planId: string) => void;
}) {
  const { lang } = useApp();
  const t = UI[lang];
  const [selectedPlanId, setSelectedPlanId] = useState<string | null>(null);
  const [viewedDayIndex, setViewedDayIndex] = useState(0);
  const [dayGridOpen, setDayGridOpen] = useState(false);

  const plan = READING_PLANS.find((p) => p.id === selectedPlanId) ?? null;
  const progress = plan ? getProgress(plans, plan.id) : undefined;

  // Jump the detail view to the first not-yet-completed day whenever a
  // different plan is opened, or the plan is (re)started — not on every
  // progress update, which would yank the reader back to "today" the
  // moment they finish marking a day complete while browsing other days.
  useEffect(() => {
    if (plan) setViewedDayIndex(nextIncompleteDay(plan, progress));
    setDayGridOpen(false);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selectedPlanId, progress?.startedAt]);

  if (!plan) {
    const rows = READING_PLANS.map((p) => {
      const prog = getProgress(plans, p.id);
      const total = p.days.length;
      const done = prog?.completedDays.length ?? 0;
      const isDone = !!prog?.completedAt;
      const pct = total > 0 ? Math.round((done / total) * 100) : 0;
      const streak = computeStreak(prog);
      return { p, prog, total, done, isDone, pct, streak };
    });
    const inProgressRows = rows.filter((r) => r.prog && !r.isDone);
    const completedRows = rows.filter((r) => r.isDone);
    const moreRows = rows.filter((r) => !r.prog);

    return (
      <div className={`modal-screen${open ? " open" : ""}`}>
        <div className="modal-head">
          <h2 className="plan-modal-title">{t.plansTitle}</h2>
          <button type="button" className="modal-close" onClick={onClose} aria-label="Close">
            &#10005;
          </button>
        </div>
        <div className="modal-body plans-body">
          {inProgressRows.length > 0 && (
            <div className="plans-group">
              <div className="plans-group-head"><span>{t.plansInProgressGroupLabel}</span><div className="plans-group-line" /></div>
              {inProgressRows.map(({ p, done, total, pct, streak }) => (
                <div
                  key={p.id}
                  role="button"
                  tabIndex={0}
                  className="plan-card"
                  onClick={() => setSelectedPlanId(p.id)}
                  onKeyDown={(e) => {
                    if (e.key === "Enter" || e.key === " ") setSelectedPlanId(p.id);
                  }}
                >
                  <div className="plan-top">
                    <div className="plan-badge">🔥</div>
                    <div className="plan-title">{p.title[lang]}</div>
                    <div className="plan-chevron"><ArrowIcon dir="right" /></div>
                  </div>
                  <div className="plan-bar">
                    <div className="plan-fill" style={{ width: `${pct}%` }} />
                  </div>
                  <div className="plan-bottom">
                    <span className="plan-pct">
                      {fmt(t.planProgressTpl, { done, total })} · {pct}%
                      {streak > 0 && <span className="plan-list-streak"> 🔥 {streak}</span>}
                    </span>
                    <button
                      type="button"
                      className="plan-trash"
                      aria-label={t.planCancelShortButton}
                      onClick={(e) => {
                        e.stopPropagation();
                        onCancel(p.id);
                      }}
                    >
                      🗑
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}

          {completedRows.length > 0 && (
            <div className="plans-group">
              <div className="plans-group-head"><span>{t.plansCompletedGroupLabel}</span><div className="plans-group-line" /></div>
              {completedRows.map(({ p }) => (
                <div
                  key={p.id}
                  role="button"
                  tabIndex={0}
                  className="plan-card"
                  onClick={() => setSelectedPlanId(p.id)}
                  onKeyDown={(e) => {
                    if (e.key === "Enter" || e.key === " ") setSelectedPlanId(p.id);
                  }}
                >
                  <div className="plan-top">
                    <div className="plan-badge done">🏆</div>
                    <div className="plan-title">{p.title[lang]}</div>
                    <div className="plan-chevron"><ArrowIcon dir="right" /></div>
                  </div>
                  <div className="plan-done-row">
                    <span>🎉 {t.planCompletedLabel}</span>
                    <button
                      type="button"
                      className="plan-trash"
                      aria-label={t.planCancelShortButton}
                      onClick={(e) => {
                        e.stopPropagation();
                        onCancel(p.id);
                      }}
                    >
                      🗑
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}

          {moreRows.length > 0 && (
            <div className="plans-group">
              <div className="plans-group-head"><span>{t.plansMoreGroupLabel}</span><div className="plans-group-line" /></div>
              {moreRows.map(({ p }) => (
                <div
                  key={p.id}
                  role="button"
                  tabIndex={0}
                  className="plan-card plan-card--more"
                  onClick={() => setSelectedPlanId(p.id)}
                  onKeyDown={(e) => {
                    if (e.key === "Enter" || e.key === " ") setSelectedPlanId(p.id);
                  }}
                >
                  <div className="plan-top">
                    <div className="plan-badge book">📖</div>
                    <div className="plan-title">{p.title[lang]}</div>
                    <div className="plan-chevron"><ArrowIcon dir="right" /></div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    );
  }

  const total = plan.days.length;
  const done = progress?.completedDays.length ?? 0;
  const isCompleted = !!progress?.completedAt;
  const pct = total > 0 ? Math.round((done / total) * 100) : 0;
  const dayReadings = plan.days[viewedDayIndex] ?? [];
  const dayGroups = groupReadings(dayReadings);
  const dayAlreadyDone = !!progress?.completedDays.includes(viewedDayIndex);
  const streak = computeStreak(progress);
  const behind = progress && !isCompleted ? daysBehind(plan, progress) : 0;

  return (
    <div className={`modal-screen${open ? " open" : ""}`}>
      <div className="modal-head">
        <h2 className="plan-modal-title">{plan.title[lang]}</h2>
        <button type="button" className="modal-close" onClick={onClose} aria-label="Close">
          &#10005;
        </button>
      </div>
      <div className="modal-body">
        <div className="plan-detail-head-row">
          <button type="button" className="back-tab" onClick={() => setSelectedPlanId(null)}>
            <ArrowIcon dir="left" /> {t.planBackLabel}
          </button>
          {progress && !isCompleted && (
            <button
              type="button"
              className="plan-cancel-link"
              onClick={() => {
                onCancel(plan.id);
                setSelectedPlanId(null);
              }}
            >
              {t.planCancelButton}
            </button>
          )}
        </div>
        <div className="caption-box">{plan.description[lang]}</div>

        {progress && (
          <>
            <div className="plan-progress-bar">
              <div className="plan-progress-fill" style={{ width: `${pct}%` }} />
            </div>
            <div className="section-label">
              <span>{fmt(t.planProgressTpl, { done, total })}</span>
              <span>{pct}%</span>
            </div>
            {streak > 0 && <div className="plan-streak-row">🔥 {fmt(t.todayStreakTpl, { n: streak })}</div>}
            {behind > 0 && (
              <button type="button" className="plan-catchup-btn" onClick={() => onCatchUp(plan.id)}>
                {fmt(t.todayBehindTpl, { n: behind })} · {t.todayCatchUpButton}
              </button>
            )}
          </>
        )}

        {!progress ? (
          <button type="button" className="goto-chapter-btn" onClick={() => onStart(plan.id)}>
            {t.planStartButton}
          </button>
        ) : isCompleted ? (
          <>
            <div className="caption-box callout">{t.planCompletedLabel} 🎉</div>
            <button type="button" className="goto-chapter-btn" onClick={() => onRestart(plan.id)}>
              {t.planRestartButton}
            </button>
          </>
        ) : (
          <>
            <div className="section-label">
              <span>
                {fmt(t.planDayTpl, { d: viewedDayIndex + 1, total })}
                {dayGroups.length > 1 && ` · ${fmt(t.planPassagesCountTpl, { n: dayGroups.length })}`}
              </span>
            </div>
            <div className="plan-reading-list">
              {dayGroups.map((g, i) => {
                const book = BOOKS.find((b) => b.id === g.bookId);
                const label = book ? book.label[lang] : g.bookId;
                const isRange = g.endChapter > g.startChapter;
                return (
                  <button
                    key={i}
                    type="button"
                    className="plan-reading-group"
                    onClick={() => {
                      onGoToChapter(g.bookId, g.startChapter);
                      onClose();
                    }}
                  >
                    <span className="plan-reading-icon"><BookIcon /></span>
                    <span className="plan-reading-ref">
                      {label} {isRange ? `${g.startChapter}–${g.endChapter}` : g.startChapter}
                    </span>
                    {isRange && (
                      <span className="plan-reading-count">
                        {fmt(t.planChaptersCountTpl, { n: g.endChapter - g.startChapter + 1 })}
                      </span>
                    )}
                  </button>
                );
              })}
            </div>
            <div className="plan-steps">
              <div className="plan-step"><span className="plan-step-num">1</span><span>{t.planStep1Label}</span></div>
              <div className="plan-step"><span className="plan-step-num">2</span><span>{t.planStep2Label}</span></div>
            </div>
            <button
              type="button"
              className="goto-chapter-btn plan-mark-complete-btn"
              disabled={dayAlreadyDone}
              onClick={() => {
                onMarkDayComplete(plan.id, viewedDayIndex);
                // Advance the view to the next not-yet-completed day right
                // away, computed locally rather than waiting for the
                // parent's progress prop to round-trip back down — that
                // update lands a render later, which would otherwise leave
                // the view stuck showing a just-disabled button with no
                // visible next step. Doesn't touch the separate
                // selectedPlanId-keyed reset effect above, which only
                // needs to fire on open/(re)start, not on every day marked.
                const updated = [...(progress?.completedDays ?? []), viewedDayIndex];
                const next = plan.days.findIndex((_, i) => !updated.includes(i));
                if (next !== -1) setViewedDayIndex(next);
              }}
            >
              {dayAlreadyDone ? t.planMarkedCompleteLabel : t.planMarkCompleteButton}
            </button>
          </>
        )}

        {progress && (
          <div className="plan-jump-wrap">
            <button type="button" className="plan-jump-row" onClick={() => setDayGridOpen((v) => !v)}>
              <span className="plan-jump-label">{t.planJumpToDayLabel}</span>
              <span className={`plan-jump-chevron${dayGridOpen ? " open" : ""}`}>▾</span>
            </button>
            {dayGridOpen && (
              <div className="plan-day-grid">
                {plan.days.map((_, i) => (
                  <button
                    key={i}
                    type="button"
                    className={`plan-day-chip${progress?.completedDays.includes(i) ? " done" : ""}${i === viewedDayIndex ? " active" : ""}`}
                    onClick={() => {
                      setViewedDayIndex(i);
                      setDayGridOpen(false);
                    }}
                  >
                    {i + 1}
                  </button>
                ))}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
