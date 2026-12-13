#!/usr/bin/env node
// Pick the scheduled LinkedIn post that the next run of
// .github/workflows/linkedin-scheduled-posts.yml should publish.
//
// Rule: the OLDEST entry of scripts/linkedin/posts/schedule.json that is due
// (today - LOOKBACK_DAYS <= date <= today), not marked `"posted": true`, and with
// no `linkedin-posted-<date>` artifact. One post per run.
//
// WHY: the workflow used to post only the entry dated exactly "today". On
// 2026-12-10 no cron run came at all and that day's video was silently lost; on
// 2026-12-12 the post failed (expired token) and nothing retried it. Keying on
// "due" makes a dropped or failed day go out at the next run. The window is short
// (and below the artifacts' 7-day retention) so an old post never surfaces weeks late.
//
// Usage: node scripts/linkedin/pick-due-post.mjs <schedule.json> <today YYYY-MM-DD>
//   env POSTED_DATES  space-separated dates that already have an artifact
//   env LOOKBACK_DAYS default 3
// Prints `date<TAB>file` of the entry to post, or nothing. Warnings go to stderr.

import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

export const DEFAULT_LOOKBACK_DAYS = 3;

export function addDays(isoDate, days) {
  const d = new Date(`${isoDate}T00:00:00Z`);
  d.setUTCDate(d.getUTCDate() + days);
  return d.toISOString().slice(0, 10);
}

export function pickDuePost(schedule, today, postedDates, lookbackDays = DEFAULT_LOOKBACK_DAYS) {
  const posted = new Set(postedDates);
  const from = addDays(today, -lookbackDays);
  const pending = schedule
    .filter(e => e.date >= from && e.date <= today && !e.posted && !posted.has(e.date))
    .sort((a, b) => a.date.localeCompare(b.date));
  return { entry: pending[0] ?? null, waiting: pending.slice(1) };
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
  const { entry, waiting } = pickDuePost(schedule, today, postedDates, lookback);
  for (const w of waiting) console.error(`⏳ Also due, left for the next run: ${w.date} ${w.file}`);
  if (entry) process.stdout.write(`${entry.date}\t${entry.file}\n`);
}
