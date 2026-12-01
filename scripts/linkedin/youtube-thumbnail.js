import { writeFileSync, mkdtempSync } from 'fs';
import { join } from 'path';
import { tmpdir } from 'os';

// A post published through the API is text only: LinkedIn does not build the
// link card it shows when you paste a URL by hand, so a post about a YouTube
// video showed no picture at all (2026-12-01). When a post has no media of its
// own and links a YouTube video, post-standalone.js uploads the video's
// thumbnail as the post image.

const ID_PATTERN = /(?:youtu\.be\/|youtube\.com\/(?:watch\?(?:[^\s]*&)?v=|shorts\/|embed\/))([A-Za-z0-9_-]{11})/;

export function youtubeVideoId(text) {
  const m = text.match(ID_PATTERN);
  return m ? m[1] : null;
}

// maxresdefault does not exist for every video (404); hqdefault always does.
export function youtubeThumbnailUrls(id) {
  return [
    `https://i.ytimg.com/vi/${id}/maxresdefault.jpg`,
    `https://i.ytimg.com/vi/${id}/hqdefault.jpg`,
  ];
}

export async function downloadYoutubeThumbnail(id) {
  for (const url of youtubeThumbnailUrls(id)) {
    const res = await fetch(url);
    if (!res.ok) continue;
    const path = join(mkdtempSync(join(tmpdir(), 'yt-thumb-')), `${id}.jpg`);
    writeFileSync(path, Buffer.from(await res.arrayBuffer()));
    return { path, url };
  }
  throw new Error(`No thumbnail found for YouTube video ${id}`);
}
