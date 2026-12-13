#!/usr/bin/env node
// Pick the scheduled LinkedIn post that the next run of
// .github/workflows/linkedin-scheduled-posts.yml should publish.
//
// Rule: the OLDEST entry of scripts/linkedin/posts/schedule.json that is due
// (today - LOOKBACK_DAYS <= date <= today), not marked `"posted": true`, and never
// ATTEMPTED: no `linkedin-attempt-<date>` artifact (uploaded before LinkedIn is
// called) and no `linkedin-posted-<date>`. One post per run.
//
// An attempted entry is never retried automatically: a post that LinkedIn accepted
// before the run failed would go out again on every run, and an entry that always
// fails would block the newer ones. A failed entry is retried by hand with
// RETRY_DATE (workflow_dispatch input retry_date), which skips only the attempt
// check and the window, never the posted one.
//
// WHY: the workflow used to post only the entry dated exactly "today". On
// 2026-12-10 no cron run came at all and that day's video was silently lost; on
// 2026-12-12 the post failed (expired token). Keying on "due" makes a day whose run
// never came go out at the next run; a failed day is retried by hand (retry_date),
// as the Telegram failure notice says. The window is short (and below the
// artifacts' 7-day retention) so an old post never surfaces weeks late.
//
// Usage: node scripts/linkedin/pick-due-post.mjs <schedule.json> <today YYYY-MM-DD>
//   env POSTED_DATES     space-separated dates with a linkedin-posted-<date> artifact
//   env ATTEMPTED_DATES  space-separated dates with a linkedin-attempt-<date> artifact
//   env RETRY_DATE       optional: post exactly this date's entry (<= 6 days old) if not posted
//   env LOOKBACK_DAYS default 3
// Prints `date<TAB>file` of the entry to post, or nothing. Warnings go to stderr.

import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

export const DEFAULT_LOOKBACK_DAYS = 3;
// Artifacts are kept 7 days: past that, "not posted" can no longer be told from
// "posted and its marker expired", so a retry could post twice.
export const MAX_RETRY_AGE_DAYS = 6;

export function addDays(isoDate, days) {
  const d = new Date(`${isoDate}T00:00:00Z`);
  d.setUTCDate(d.getUTCDate() + days);
  return d.toISOString().slice(0, 10);
}

export function pickDuePost(schedule, today, postedDates, lookbackDays = DEFAULT_LOOKBACK_DAYS,
  { attemptedDates = [], retryDate = '' } = {}) {
  const posted = new Set(postedDates);
  if (retryDate) {
    if (retryDate < addDays(today, -MAX_RETRY_AGE_DAYS) || retryDate > today) {
      return { entry: null, waiting: [], skipped: [],
        refused: `retry_date ${retryDate} must be between ${addDays(today, -MAX_RETRY_AGE_DAYS)} and ${today}; for an older entry, check LinkedIn and give it a new date in schedule.json` };
    }
    const entry = schedule.find(e => e.date === retryDate && !e.posted && !posted.has(e.date));
    return { entry: entry ?? null, waiting: [], skipped: [] };
  }
  const attempted = new Set(attemptedDates);
  const from = addDays(today, -lookbackDays);
  const due = schedule
    .filter(e => e.date >= from && e.date <= today && !e.posted && !posted.has(e.date))
    .sort((a, b) => a.date.localeCompare(b.date));
  const pending = due.filter(e => !attempted.has(e.date));
  return { entry: pending[0] ?? null, waiting: pending.slice(1), skipped: due.filter(e => attempted.has(e.date)) };
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) {
  const [schedulePath, today] = process.argv.slice(2);
  if (!schedulePath || !/^\d{4}-\d{2}-\d{2}$/.test(today ?? '')) {
    console.error('Usage: node scripts/linkedin/pick-due-post.mjs <schedule.json> <YYYY-MM-DD>');
    process.exit(2);
  }
  const schedule = JSON.parse(readFileSync(schedulePath, 'utf8'));
  const postedDates = (process.env.POSTED_DATES ?? '').split(/\s+/).filter(Boolean);
  const lookback = Number(process.env.LOOKBACK_DAYS ?? DEFAULT_LOOKBACK_DAYS);
  const split = v => (v ?? '').split(/\s+/).filter(Boolean);
  const { entry, waiting, skipped, refused } = pickDuePost(schedule, today, postedDates, lookback, {
    attemptedDates: split(process.env.ATTEMPTED_DATES),
    retryDate: (process.env.RETRY_DATE ?? '').trim(),
  });
  if (refused) {
    console.error(`❌ ${refused}`);
    process.exit(1);
  }
  for (const w of waiting) console.error(`⏳ Also due, left for the next run: ${w.date} ${w.file}`);
  for (const k of skipped) console.error(`⚠️  ${k.date} ${k.file} was attempted and failed; not retried automatically (retry_date=${k.date}).`);
  if (entry) process.stdout.write(`${entry.date}\t${entry.file}\n`);
}
