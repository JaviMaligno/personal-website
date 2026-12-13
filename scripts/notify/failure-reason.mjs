#!/usr/bin/env node
// Turn the log of a failed run into the lines that explain *why* it failed, for the
// Telegram notice sent by .github/workflows/notify-failure.yml.
//
// Usage: gh run view <id> --log-failed | node scripts/notify/failure-reason.mjs
// Prints zero or more lines; empty output means "no reason found".
//
// WHY: on 2026-12-12 two LinkedIn video posts failed with EXPIRED_ACCESS_TOKEN and
// the notice only said "«LinkedIn Scheduled Posts» ha fallado". An expired token has
// to be known at the moment of the message, not after opening the run.

import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

// `gh run view --log-failed` prefixes each line with "job<TAB>step<TAB>timestamp ".
export function stripPrefix(line) {
  const parts = line.split('\t');
  const msg = parts.length >= 3 ? parts.slice(2).join('\t') : line;
  return msg.replace(/^﻿?\d{4}-\d{2}-\d{2}T[\d:.]+Z ?/, '').trim();
}

const LINKEDIN_TOKEN = /EXPIRED_ACCESS_TOKEN|REVOKED_ACCESS_TOKEN|"serviceErrorCode":\s*65602|token used in the request has (expired|been revoked)/i;
// Only the API error lines the LinkedIn scripts print, never any line that merely
// mentions "linkedin" and 401 (paths such as public/linkedin, file counts).
const LINKEDIN_401 = /(registration|creation|upload|initialize upload|post|refresh) failed \(401\)|api\.linkedin\.com\S*[^\n]*\b401\b/i;
const RATE_LIMIT = /\b429\b[^\n]*(Retry later|Too Many Requests|rate)|rate limit/i;
const DEVTO_401 = /dev\.to[^\n]*\b401\b|\b401\b[^\n]*dev\.to|DEVTO_API_KEY[^\n]*(invalid|unauthori)/i;
const NOISE = /Process completed with exit code|^##\[error\]$|issue creation failed/;
const ERROR_LINE = /❌|##\[error\]|::error|\bError\b:|\bFAILED\b/;

// GitHub re-prints each step's script in cyan (ESC[36;1m ... ESC[0m) before running it;
// those lines are source code, not output, and must never be read as the error.
const isEchoedSource = l => l.includes('\u001b[36;1m') || l.includes('[36;1m');

export function failureReason(rawLog) {
  const lines = rawLog.split('\n').map(stripPrefix).filter(l => l && !isEchoedSource(l));
  const log = lines.join('\n');
  const out = [];

  const post = log.match(/Found scheduled post: (\S+)/);
  const article = log.match(/Article: `([^`]+)`/);
  // Workflows print the exact retry command on a line "↻ <command>".
  const retryLine = lines.find(l => l.startsWith('↻ '));
  const retry = retryLine ? `Reintentar (tras comprobar que no salió): ${retryLine.slice(2).trim()}` : '';

  // Each fact appears once. Only the LinkedIn token pattern is precise enough to
  // replace the raw error line; the looser 401/429 hints go after it, so a wrong
  // match can never hide the real error (or which service failed).
  const token = LINKEDIN_TOKEN.test(log) || LINKEDIN_401.test(log);
  if (token) out.push('🔑 Token de LinkedIn caducado: no se ha publicado nada.');

  if (post) out.push(`Post: ${post[1]}`);
  if (article) out.push(`Artículo: ${article[1]}`);

  if (!token) {
    const first = lines.find(l => ERROR_LINE.test(l) && !NOISE.test(l));
    if (first) {
      const clean = first.replace(/^##\[error\]/, '').replace(/^::error[^:]*::/, '');
      out.push(`Motivo: ${clean.length > 300 ? clean.slice(0, 300) + '…' : clean}`);
    }
    if (DEVTO_401.test(log)) out.push('Pista: DEVTO_API_KEY rechazada (401).');
    else if (RATE_LIMIT.test(log)) out.push('Pista: límite de peticiones (429), reintentar más tarde.');
  }

  if (token) {
    out.push('1. Renovar: node scripts/linkedin-oauth-setup.js + gh secret set LINKEDIN_ACCESS_TOKEN');
    out.push(retry ? `2. ${retry}` : '2. Reintentar la publicación (o mover la fecha del post)');
  } else if (retry) {
    out.push(retry);
  }
  return out.join('\n');
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) {
  let log = '';
  try { log = readFileSync(0, 'utf8'); } catch { /* no stdin */ }
  const reason = failureReason(log);
  if (reason) process.stdout.write(reason + '\n');
}
