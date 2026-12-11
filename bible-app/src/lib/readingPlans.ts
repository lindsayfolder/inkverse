import { READING_PLANS, type ReadingPlan, type PlanReading } from "../data/readingPlans";
import type { PlanProgress } from "./db";

export function findPlan(planId: string): ReadingPlan | undefined {
  return READING_PLANS.find((p) => p.id === planId);
}

export function getProgress(plans: PlanProgress[], planId: string): PlanProgress | undefined {
  return plans.find((p) => p.planId === planId);
}

// The day to show by default when opening a plan: the first day not yet
// checked off, or the last day if every day is (covers a fully completed
// plan, where there's no "next" day left to point at).
export function nextIncompleteDay(plan: ReadingPlan, progress: PlanProgress | undefined): number {
  if (!progress) return 0;
  const idx = plan.days.findIndex((_, i) => !progress.completedDays.includes(i));
  return idx === -1 ? plan.days.length - 1 : idx;
}

export interface ReadingGroup {
  bookId: string;
  startChapter: number;
  endChapter: number;
}

// Collapses a day's flat chapter list into runs of consecutive chapters in
// the same book -- a day that's actually "Mark 1, 2, 3, 4, 5, 6, 7, 8"
// reads (and scrolls) as one row, "Mark 1-8", instead of eight separate
// ones. A day spanning two books (e.g. the end of Matthew into Mark) still
// comes out as two rows, one per book.
export function groupReadings(readings: PlanReading[]): ReadingGroup[] {
  const groups: ReadingGroup[] = [];
  for (const r of readings) {
    const last = groups[groups.length - 1];
    if (last && last.bookId === r.bookId && r.chapter === last.endChapter + 1) {
      last.endChapter = r.chapter;
    } else {
      groups.push({ bookId: r.bookId, startChapter: r.chapter, endChapter: r.chapter });
    }
  }
  return groups;
}

// Starting an already-started plan restarts it (one record per plan — see
// PlanProgress's own doc in db.ts for why this is a deliberate design
// choice, not a limitation): a fresh startedAt and an empty completedDays,
// discarding whatever progress or completedAt it had before.
export function startOrRestartPlan(plans: PlanProgress[], planId: string): PlanProgress[] {
  const now = Date.now();
  const fresh: PlanProgress = { planId, startedAt: now, lastActivityAt: now, completedDays: [] };
  return [...plans.filter((p) => p.planId !== planId), fresh];
}

// completedDays and completedDates are kept as two parallel arrays (not one
// array of {day, date} objects) to avoid touching the existing field's
// shape -- sorted together as pairs so index i still lines up across both.
function sortedPairs(progress: Pick<PlanProgress, "completedDays" | "completedDates" | "lastActivityAt">) {
  const pairs = progress.completedDays.map((day, i) => ({
    day,
    date: progress.completedDates?.[i] ?? progress.lastActivityAt,
  }));
  pairs.sort((a, b) => a.day - b.day);
  return pairs;
}

export function markDayComplete(
  plans: PlanProgress[],
  planId: string,
  dayIndex: number,
): { plans: PlanProgress[]; justCompleted: boolean } {
  const plan = findPlan(planId);
  if (!plan) return { plans, justCompleted: false };
  const now = Date.now();
  const existing = getProgress(plans, planId) ?? { planId, startedAt: now, lastActivityAt: now, completedDays: [] };
  if (existing.completedDays.includes(dayIndex)) return { plans, justCompleted: false };
  const pairs = sortedPairs(existing);
  pairs.push({ day: dayIndex, date: now });
  pairs.sort((a, b) => a.day - b.day);
  const completedDays = pairs.map((p) => p.day);
  const completedDates = pairs.map((p) => p.date);
  const justCompleted = completedDays.length >= plan.days.length;
  const next: PlanProgress = { ...existing, completedDays, completedDates, lastActivityAt: now, completedAt: justCompleted ? now : undefined };
  return { plans: [...plans.filter((p) => p.planId !== planId), next], justCompleted };
}

const DAY_MS = 24 * 60 * 60 * 1000;

// Where the plan's calendar-paced schedule "expects" the reader to be today,
// purely from elapsed time since startedAt -- not from how many days are
// actually marked complete. Used only to detect/quantify "behind schedule";
// a reader who reads ahead of this isn't capped by it anywhere.
export function expectedDayIndex(plan: ReadingPlan, progress: PlanProgress, now = Date.now()): number {
  const elapsed = Math.floor((now - progress.startedAt) / DAY_MS);
  return Math.min(plan.days.length - 1, Math.max(0, elapsed));
}

export function daysBehind(plan: ReadingPlan, progress: PlanProgress, now = Date.now()): number {
  return Math.max(0, expectedDayIndex(plan, progress, now) - nextIncompleteDay(plan, progress));
}

// Mirrors the leading Bible app's own "Catch Me Up": it does not retroactively
// mark skipped days as read (that would misrepresent what was actually read,
// and would falsely inflate the streak below). It just slides the plan's own
// start date forward so "expected today" lines back up with the reader's
// actual next incomplete day -- the backlog is forgiven, not faked.
export function catchUpPlan(plans: PlanProgress[], planId: string, now = Date.now()): PlanProgress[] {
  const plan = findPlan(planId);
  const existing = getProgress(plans, planId);
  if (!plan || !existing || existing.completedAt) return plans;
  const next = nextIncompleteDay(plan, existing);
  const updated: PlanProgress = { ...existing, startedAt: now - next * DAY_MS, lastActivityAt: now };
  return [...plans.filter((p) => p.planId !== planId), updated];
}

// Abandons an in-progress plan outright -- there was previously no way to
// do this at all (only Start, and Restart once finished), so a plan a
// reader no longer wants just sat there indefinitely. Drops the whole
// record, same as it never having been started; starting it again later
// begins fresh at day 0, same as startOrRestartPlan.
export function cancelPlan(plans: PlanProgress[], planId: string): PlanProgress[] {
  return plans.filter((p) => p.planId !== planId);
}

function localDateKey(ts: number): string {
  const d = new Date(ts);
  return `${d.getFullYear()}-${d.getMonth()}-${d.getDate()}`;
}

// Consecutive calendar days (local time), ending today or yesterday, with at
// least one day marked complete -- the streak only actually breaks once a
// full day has passed with nothing read, same as most streak-based apps:
// reading again tomorrow still continues today's streak even if it's not
// read yet *today* at the moment this is called.
export function computeStreak(progress: PlanProgress | undefined, now = Date.now()): number {
  if (!progress?.completedDates?.length) return 0;
  const days = new Set(progress.completedDates.map(localDateKey));
  let streak = 0;
  let cursor = now;
  if (!days.has(localDateKey(cursor))) cursor -= DAY_MS;
  while (days.has(localDateKey(cursor))) {
    streak++;
    cursor -= DAY_MS;
  }
  return streak;
}

export interface TodayPlanEntry {
  plan: ReadingPlan;
  progress: PlanProgress;
  dayIndex: number;
  readings: PlanReading[];
  streak: number;
  daysBehind: number;
}

// One entry per plan still in progress (not yet completed), each pointing at
// that plan's own next not-yet-read day -- not a literal calendar "today"
// per plan, just "the next thing to read in it," which disappears from this
// list the moment it's marked done, with no separate dismiss state needed.
export function getTodayEntries(plans: PlanProgress[], now = Date.now()): TodayPlanEntry[] {
  const entries: TodayPlanEntry[] = [];
  for (const progress of plans) {
    if (progress.completedAt) continue;
    const plan = findPlan(progress.planId);
    if (!plan) continue;
    const dayIndex = nextIncompleteDay(plan, progress);
    entries.push({
      plan,
      progress,
      dayIndex,
      readings: plan.days[dayIndex] ?? [],
      streak: computeStreak(progress, now),
      daysBehind: daysBehind(plan, progress, now),
    });
  }
  return entries;
}
