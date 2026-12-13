import { test } from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { pickDuePost, addDays } from './pick-due-post.mjs';

const S = [
  { date: '2026-12-07', file: 'a.txt' },
  { date: '2026-12-10', file: 'b.txt' },
  { date: '2026-12-12', file: 'c.txt' },
  { date: '2026-12-13', file: 'd.txt' },
  { date: '2026-12-15', file: 'e.txt' },
];

test('a normal day posts today\'s entry', () => {
  const { entry } = pickDuePost(S, '2026-12-13', ['2026-12-10', '2026-12-12']);
  assert.equal(entry.file, 'd.txt');
});

test('a day whose cron never came is posted at the next run, oldest first', () => {
  // 2026-12-10 had no run: on 12-12 both 12-10 and 12-12 are due.
  const r = pickDuePost(S, '2026-12-12', []);
  assert.equal(r.entry.file, 'b.txt');
  assert.deepEqual(r.waiting.map(e => e.file), ['c.txt']);
  // the afternoon run, after 12-10 got its artifact, posts 12-12
  assert.equal(pickDuePost(S, '2026-12-12', ['2026-12-10']).entry.file, 'c.txt');
});

test('a posted entry is never picked again', () => {
  assert.equal(pickDuePost(S, '2026-12-13', ['2026-12-10', '2026-12-12', '2026-12-13']).entry, null);
});

test('an attempted-but-failed entry is not retried automatically and does not block newer ones', () => {
  // 12-12 failed (attempt artifact, no posted artifact): it may have reached LinkedIn,
  // or it may fail forever. The run moves on to 12-13.
  const r = pickDuePost(S, '2026-12-13', ['2026-12-10'], 3, { attemptedDates: ['2026-12-10', '2026-12-12'] });
  assert.equal(r.entry.file, 'd.txt');
  assert.deepEqual(r.skipped.map(e => e.file), ['c.txt']);
});

test('retry_date re-posts exactly that entry, even outside the window, but never a posted one', () => {
  const opts = { attemptedDates: ['2026-12-07'], retryDate: '2026-12-07' };
  assert.equal(pickDuePost(S, '2026-12-13', [], 3, opts).entry.file, 'a.txt');
  assert.equal(pickDuePost(S, '2026-12-13', ['2026-12-07'], 3, opts).entry, null);
  assert.equal(pickDuePost(S, '2026-12-13', [], 3, { retryDate: '2026-12-08' }).entry, null);
});

test('retry_date older than the artifact retention, or in the future, is refused', () => {
  // 12-07 is 7 days before 12-14: its posted marker may have expired
  const old = pickDuePost(S, '2026-12-14', [], 3, { retryDate: '2026-12-07' });
  assert.equal(old.entry, null);
  assert.match(old.refused, /must be between 2026-12-08 and 2026-12-14/);
  assert.ok(pickDuePost(S, '2026-12-13', [], 3, { retryDate: '2026-12-15' }).refused);
});

test('entries outside the lookback window or in the future never come out', () => {
  // 12-07 is 6 days before 12-13: outside the default 3-day window
  assert.equal(pickDuePost([S[0], S[4]], '2026-12-13', []).entry, null);
});

test('"posted": true is respected even without an artifact', () => {
  assert.equal(pickDuePost([{ date: '2026-12-13', file: 'x.txt', posted: true }], '2026-12-13', []).entry, null);
});

test('a late cron arriving after midnight UTC still posts the previous day', () => {
  assert.equal(pickDuePost(S, '2026-12-14', ['2026-12-10', '2026-12-12']).entry.file, 'd.txt');
});

test('addDays crosses month and year boundaries', () => {
  assert.equal(addDays('2027-01-01', -3), '2026-12-29');
  assert.equal(addDays('2026-02-28', 1), '2026-03-01');
});

test('the CLI prints date<TAB>file, reads POSTED_DATES and prints nothing when idle', () => {
  const dir = mkdtempSync(join(tmpdir(), 'pick-due-'));
  const file = join(dir, 'schedule.json');
  writeFileSync(file, JSON.stringify(S));
  const cli = new URL('./pick-due-post.mjs', import.meta.url).pathname;
  const run = (posted, extra = {}) => execFileSync('node', [cli, file, '2026-12-13'],
    { env: { ...process.env, POSTED_DATES: posted, ...extra }, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] });
  assert.equal(run('2026-12-10'), '2026-12-12\tc.txt\n');
  assert.equal(run('2026-12-10', { ATTEMPTED_DATES: '2026-12-12' }), '2026-12-13\td.txt\n');
  assert.equal(run('2026-12-10', { ATTEMPTED_DATES: '2026-12-12', RETRY_DATE: '2026-12-12' }), '2026-12-12\tc.txt\n');
  assert.equal(run('2026-12-10 2026-12-12 2026-12-13'), '');
  assert.throws(() => run('', { RETRY_DATE: '2026-12-01' }), /status 1|Command failed/);
});
