import { Capacitor } from "@capacitor/core";
import { Share } from "@capacitor/share";
import { Filesystem, Directory } from "@capacitor/filesystem";
import { Media } from "@capacitor-community/media";

// Sharing one or more verses, kept deliberately defensive: iOS Safari's
// navigator.share() only honors the "this call came from a real tap"
// check for a short window after the gesture, rejects (rather than
// resolves) when the user dismisses the share sheet, and has no timeout
// of its own — so a share mechanism that's careless about any of that
// can read to the user as the whole app freezing. The guards below each
// correspond to one of those failure modes:
//   - a module-level busy flag stops a double-tap from firing a second
//     share() while the first is still open (some browsers throw
//     InvalidStateError on overlapping calls; at best it's confusing)
//   - AbortError from a user-dismissed share sheet is treated as a normal
//     "cancelled" outcome, never surfaced as a failure
//   - image generation is wrapped in its own short timeout and never
//     allowed to hold up the actual share() call past ~800ms, since that
//     delay is what risks the gesture-expiry rejection above — holds
//     regardless of how many verses are selected, since card generation
//     is still just text layout (fast) even for a few dozen verses
//   - clipboard writeText is the final fallback for browsers with no
//     Web Share API at all (desktop Chrome/Firefox)
//   - nothing here retains a reference to the canvas, blob, or File past
//     the call: once shareVerses() resolves there's nothing left to grow
//     across repeated shares — each call starts from nothing and leaves
//     nothing behind for the next one to build on
//
// Native (Capacitor) is a separate path below, not a variant of the above:
// the Android WebView's navigator.share() support is unreliable (silently
// rejects on some devices, falling through to the clipboard-copy case
// above with no visible native share sheet at all — the actual bug report
// this split fixes), so native platforms go through @capacitor/share
// instead, which opens the real OS share sheet directly. Its files option
// only takes file:// URIs, not a Blob/File like the web API, so the
// rendered card has to be written to disk first via @capacitor/filesystem
// (base64, since native writeFile doesn't accept a Blob) before sharing,
// and cleaned up again right after — same "nothing left behind" rule as
// the web path, just with an actual file instead of an in-memory object to
// clean up.
export type ShareOutcome = "shared" | "copied" | "cancelled" | "unavailable" | "failed";

export interface ShareVersesInput {
  reference: string;
  verses: { n: number; text: string }[];
  // Drives the share-card date stamp's locale (Chinese translations get a
  // Chinese-formatted date, everything else stays English) -- optional
  // since not every caller cares, and English is a reasonable default.
  lang?: "en" | "web" | "zh-hant" | "zh-hans";
}

const isNative = Capacitor.isNativePlatform();
const platform = Capacitor.getPlatform();

let sharing = false;

function withTimeout<T>(promise: Promise<T>, ms: number): Promise<T> {
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => reject(new Error("timeout")), ms);
    promise.then(
      (v) => { clearTimeout(timer); resolve(v); },
      (e) => { clearTimeout(timer); reject(e); },
    );
  });
}

function isAbort(err: unknown): boolean {
  return err instanceof DOMException && err.name === "AbortError";
}

function buildShareText(input: ShareVersesInput): string {
  if (input.verses.length === 1) {
    return `"${input.verses[0].text}"\n— ${input.reference}`;
  }
  return `${input.verses.map((v) => `${v.n} ${v.text}`).join("\n\n")}\n— ${input.reference}`;
}

function blobToBase64(blob: Blob): Promise<string> {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onloadend = () => {
      const result = reader.result as string;
      // Strips the "data:image/png;base64," prefix FileReader adds —
      // Filesystem.writeFile wants the raw base64 payload.
      resolve(result.slice(result.indexOf(",") + 1));
    };
    reader.onerror = () => reject(reader.error);
    reader.readAsDataURL(blob);
  });
}

async function nativeShare(input: ShareVersesInput, shareText: string): Promise<ShareOutcome> {
  let cachePath: string | null = null;
  let fileUri: string | undefined;
  try {
    // Image sharing is a nice-to-have here too — same reasoning and same
    // 800ms budget as the web path above — but failing to write the file
    // falls through to a text-only share rather than giving up entirely.
    try {
      const file = await withTimeout(renderVerseCard(input), 800);
      if (file) {
        const data = await blobToBase64(file);
        const path = `share-${Date.now()}.png`;
        const written = await Filesystem.writeFile({ path, data, directory: Directory.Cache });
        cachePath = path;
        fileUri = written.uri;
      }
    } catch {
      cachePath = null;
      fileUri = undefined;
    }

    try {
      await Share.share(fileUri ? { files: [fileUri], text: shareText, title: input.reference } : { text: shareText, title: input.reference });
    } catch (err) {
      // The iOS plugin rejects with exactly this message when the user
      // dismisses the share sheet without picking anything — a normal
      // cancel, not a failure, same as the web path's AbortError case.
      if (err instanceof Error && err.message === "Share canceled") return "cancelled";
      throw err;
    }
    return "shared";
  } catch {
    return "failed";
  } finally {
    if (cachePath) Filesystem.deleteFile({ path: cachePath, directory: Directory.Cache }).catch(() => {});
  }
}

export async function shareVerses(input: ShareVersesInput): Promise<ShareOutcome> {
  if (sharing) return "failed";
  sharing = true;
  try {
    const shareText = buildShareText(input);

    if (isNative) return await nativeShare(input, shareText);

    const nav = navigator as Navigator & {
      share?: (data: ShareData) => Promise<void>;
      canShare?: (data: ShareData) => boolean;
    };

    if (nav.share) {
      // Image sharing is a nice-to-have, never a blocker: generation gets
      // a tight timeout, and any failure there (including the timeout
      // itself) just falls through to the plain text share below instead
      // of surfacing an error.
      try {
        const file = await withTimeout(renderVerseCard(input), 800);
        if (file && nav.canShare?.({ files: [file] })) {
          await nav.share({ files: [file], text: shareText, title: input.reference });
          return "shared";
        }
      } catch (err) {
        if (isAbort(err)) return "cancelled";
      }

      try {
        await nav.share({ text: shareText, title: input.reference });
        return "shared";
      } catch (err) {
        if (isAbort(err)) return "cancelled";
        // Not a cancel — fall through to clipboard rather than reporting
        // failure outright, since most share() rejections here are a
        // platform declining the specific payload, not a real error.
      }
    }

    if (navigator.clipboard?.writeText) {
      await navigator.clipboard.writeText(shareText);
      return "copied";
    }
    return "unavailable";
  } catch {
    return "failed";
  } finally {
    sharing = false;
  }
}

// Kept as a thin single-verse convenience wrapper — same call shape every
// existing call site already uses, unchanged output for the one-verse
// case (buildShareText and renderVerseCard both special-case length 1).
export function shareVerse(input: { reference: string; text: string; lang?: ShareVersesInput["lang"] }): Promise<ShareOutcome> {
  return shareVerses({ reference: input.reference, verses: [{ n: 0, text: input.text }], lang: input.lang });
}

// Dedicated "Save Image" button (see App.tsx): Android-only. @capacitor/share's
// generic file:// URI can't save straight to Photos (iOS treats it as a plain
// file, offering "Save to Files" rather than "Save Image"), but on iOS the
// Share sheet opened by nativeShare() above -- since it's handed an actual
// .png file -- already offers "Save Image" itself, so there's no separate
// save path needed there. Android's generic share sheet has no such
// save-to-gallery option, which is what this button is for.
export type SaveImageOutcome = "saved" | "failed";

const ANDROID_ALBUM_NAME = "Inkverse";
let androidAlbumPath: string | null = null;

async function ensureAndroidAlbum(): Promise<string> {
  if (androidAlbumPath) return androidAlbumPath;
  const { path: albumsRoot } = await Media.getAlbumsPath();
  const path = `${albumsRoot}/${ANDROID_ALBUM_NAME}`;
  try {
    await Media.createAlbum({ name: ANDROID_ALBUM_NAME });
  } catch {
    // Already exists from an earlier launch -- fine, same album either way.
  }
  androidAlbumPath = path;
  return path;
}

export async function saveVerseImage(input: ShareVersesInput): Promise<SaveImageOutcome> {
  if (platform !== "android") return "failed";
  try {
    const file = await renderVerseCard(input);
    if (!file) return "failed";
    const data = await blobToBase64(file);
    const dataUri = `data:image/png;base64,${data}`;
    const albumIdentifier = await ensureAndroidAlbum();
    await Media.savePhoto({ path: dataUri, fileName: `inkverse-${Date.now()}`, albumIdentifier });
    return "saved";
  } catch {
    return "failed";
  }
}

// Collapses a reader's tapped-in-any-order verse selection into the
// compact range notation apps conventionally share with ("1-3, 5" rather
// than "1, 2, 3, 5") — sorted and de-duplicated first since selection
// order shouldn't matter and a verse number is set-like (either tapped or
// not), not a sequence.
export function formatVerseRange(verseNumbers: number[]): string {
  const sorted = [...new Set(verseNumbers)].sort((a, b) => a - b);
  const parts: string[] = [];
  let start = sorted[0];
  let prev = sorted[0];
  for (let i = 1; i <= sorted.length; i++) {
    const n = sorted[i];
    if (n === prev + 1) {
      prev = n;
      continue;
    }
    parts.push(start === prev ? `${start}` : `${start}-${prev}`);
    if (n !== undefined) {
      start = n;
      prev = n;
    }
  }
  return parts.join(", ");
}

const CARD_WIDTH = 1080;
const MIN_CARD_HEIGHT = 1080;

// Chinese (and CJK generally) has no spaces between words, so splitting on
// whitespace alone — the usual approach — turns an entire verse into one
// giant unbreakable "word" that just overflows the canvas edge instead of
// wrapping, which is exactly what was happening here. Tokenizing CJK
// characters individually (correct for CJK line-breaking — it doesn't use
// word-spacing the way Latin scripts do) while keeping Latin runs intact
// as atomic words fixes Chinese without regressing English's existing
// word-boundary wrapping.
function tokenize(text: string): string[] {
  return text.match(/\s+|[㐀-鿿豈-﫿]|[^\s㐀-鿿豈-﫿]+/g) ?? [text];
}

function wrapLines(ctx: CanvasRenderingContext2D, text: string, maxWidth: number): string[] {
  const tokens = tokenize(text);
  const lines: string[] = [];
  let current = "";
  for (const token of tokens) {
    if (/^\s+$/.test(token)) {
      if (current) current += " ";
      continue;
    }
    const candidate = current + token;
    if (ctx.measureText(candidate).width > maxWidth && current.trim()) {
      lines.push(current.trimEnd());
      current = token;
    } else {
      current = candidate;
    }
  }
  if (current.trim()) lines.push(current.trimEnd());
  return lines;
}

// Reinforces the requested font weight with a thin stroke in the same
// color as the fill, Android only. Android's WebView doesn't synthesize
// bold for the CJK fallback font these generic serif stacks resolve to
// (Georgia/Times New Roman have no CJK glyphs at all, so Chinese text is
// always rendered by whatever fallback font the OS substitutes) --
// confirmed from a reader's own screenshots, bold English right next to
// visibly thin Chinese in the same card. iOS doesn't have this gap (the
// reader confirmed iOS already looked right), so this never touches iOS or
// web at all rather than risk darkening text that was already correct --
// an earlier, unconditional version of this made iOS/web text look
// noticeably heavier than before, which this avoids entirely.
function fillWeightedText(ctx: CanvasRenderingContext2D, text: string, x: number, y: number, fontSize: number): void {
  if (platform === "android") {
    ctx.lineWidth = fontSize * 0.012;
    ctx.strokeStyle = ctx.fillStyle as string;
    ctx.strokeText(text, x, y);
  }
  ctx.fillText(text, x, y);
}

// Deliberately uses generic system font stacks, not the app's custom
// webfonts — waiting on document.fonts.ready here would add an
// unbounded delay right before the share() call, which is exactly the
// kind of pre-share stall the gesture-expiry guard above exists to avoid.
async function renderVerseCard(input: ShareVersesInput): Promise<File | null> {
  const scratch = document.createElement("canvas").getContext("2d");
  if (!scratch) return null;

  const gold = getComputedStyle(document.documentElement).getPropertyValue("--gold").trim() || "#c97a12";
  // Both light and dark mode now use their own literal card colors rather
  // than the theme's own --paper-panel/--ink (light: a cream background
  // matching a reader's reference sample; dark: a deep-midnight-blue
  // background with its own gold/bronze accents, matching a later
  // reference sample -- see the palette below). --gold is kept as the
  // light-mode accent/border/badge color, since light mode wasn't asked to
  // change. Mirrors the :root[data-theme]/prefers-color-scheme logic used
  // throughout theme.css, just evaluated once here in JS.
  const themeAttr = document.documentElement.getAttribute("data-theme");
  const isLight = themeAttr === "light" || (themeAttr !== "dark" && !window.matchMedia("(prefers-color-scheme: dark)").matches);
  // Literal palettes for both modes now, at readers' requests (each
  // matching its own reference sample) -- replaces the earlier plain
  // theme-driven paper/ink/gold used here before. Light and dark each give
  // their own values for every role below; --gold survives only as the
  // light-mode badge color (multi-verse card), since neither reader's
  // request touched the verse-number badges.
  const cardBg = isLight ? "#F8F1E7" : "#0E223A";
  const glowColor = isLight ? "#FFF9F1" : "#163253";
  const verseInk = isLight ? "#38271E" : "#F0ECE4";
  const frameColor = isLight ? "#C77C16" : "#E7A233";
  const dividerColor = isLight ? "#D5A052" : "#F2B23E";
  const referenceColor = isLight ? "#B87519" : "#F2B23E";
  // The big decorative background quote glyph: a literal, fully-opaque
  // pale color in light mode (a reader's own "quotation watermark" swatch)
  // vs. the existing translucent gold wash in dark mode (unchanged, not
  // part of that request).
  const quoteWatermarkColor = isLight ? "#EED9B9" : "#F2B23E";
  const quoteWatermarkAlpha = isLight ? 1 : 0.1;
  // The small quote marks bookending the verse text itself: their own
  // distinct color in light mode (a reader's request) vs. the same color
  // as the verse text in dark mode (unchanged -- dark mode was never asked
  // to split these out).
  const smallQuoteColor = isLight ? "#493326" : verseInk;
  const badgeBg = isLight ? gold : "#5A432C";
  const badgeBgAlpha = isLight ? 0.16 : 1;
  const badgeTextColor = isLight ? gold : "#F7C14B";
  const margin = 96;
  const maxWidth = CARD_WIDTH - margin * 2;

  const single = input.verses.length === 1;

  // Footer (divider + reference) is sized into the centered group below
  // rather than anchored to the card's bottom edge, which is what used to
  // leave a large dead gap under short selections — see paintFooter.
  const FOOTER_BLOCK_HEIGHT = 140;

  if (single) {
    let fontSize = 58;
    let lines: string[] = [];
    do {
      scratch.font = `italic 600 ${fontSize}px Georgia, "Times New Roman", serif`;
      lines = wrapLines(scratch, input.verses[0].text, maxWidth);
      if (lines.length * (fontSize * 1.5) < MIN_CARD_HEIGHT - FOOTER_BLOCK_HEIGHT - 280) break;
      fontSize -= 4;
    } while (fontSize > 28);

    const lineHeight = fontSize * 1.5;
    const totalHeight = lines.length * lineHeight;
    // Grows past MIN_CARD_HEIGHT for a long verse that hit the font floor
    // above and still doesn't fit -- without this, the fixed-height card
    // below packed that overflow by shrinking the vertical-centering
    // math's own margin, which could go negative and push the decorative
    // quote mark (and even the first line of text) up behind the top
    // frame bar. Mirrors the multi-verse path's own Math.max growth below.
    const cardHeight = Math.max(MIN_CARD_HEIGHT, margin * 2 + totalHeight + FOOTER_BLOCK_HEIGHT);

    const canvas = document.createElement("canvas");
    canvas.width = CARD_WIDTH;
    canvas.height = cardHeight;
    const ctx = canvas.getContext("2d");
    if (!ctx) return null;
    paintFrame(ctx, CARD_WIDTH, cardHeight, cardBg, frameColor, glowColor);
    paintDateStamp(ctx, CARD_WIDTH, cardHeight, verseInk, input.lang);

    let y = (cardHeight - (totalHeight + FOOTER_BLOCK_HEIGHT)) / 2 + lineHeight * 0.3;

    paintQuoteMark(ctx, y + 40, quoteWatermarkColor, quoteWatermarkAlpha);

    ctx.textAlign = "center";
    ctx.textBaseline = "alphabetic";
    ctx.font = `italic 600 ${fontSize}px Georgia, "Times New Roman", serif`;
    lines.forEach((line, i) => {
      y += lineHeight;
      const openQuote = lines.length === 1 || i === 0;
      const closeQuote = lines.length === 1 || i === lines.length - 1;
      // The bookending “ ” marks get their own color (smallQuoteColor),
      // distinct from the verse text itself in light mode -- drawn as
      // separate fillText calls, centered as a group, rather than folded
      // into one colored string the way this used to work.
      const core = line;
      const openWidth = openQuote ? ctx.measureText("“").width : 0;
      const closeWidth = closeQuote ? ctx.measureText("”").width : 0;
      const coreWidth = (() => {
        ctx.font = `italic 600 ${fontSize}px Georgia, "Times New Roman", serif`;
        return ctx.measureText(core).width;
      })();
      const totalWidth = openWidth + coreWidth + closeWidth;
      let x = CARD_WIDTH / 2 - totalWidth / 2;
      ctx.textAlign = "left";
      if (openQuote) {
        ctx.fillStyle = smallQuoteColor;
        fillWeightedText(ctx, "“", x, y, fontSize);
        x += openWidth;
      }
      ctx.fillStyle = verseInk;
      fillWeightedText(ctx, core, x, y, fontSize);
      x += coreWidth;
      if (closeQuote) {
        ctx.fillStyle = smallQuoteColor;
        fillWeightedText(ctx, "”", x, y, fontSize);
      }
      ctx.textAlign = "center";
    });

    paintFooter(ctx, CARD_WIDTH, y + 70, input.reference, dividerColor, referenceColor);

    return toFile(canvas);
  }

  // Multiple verses: a left-aligned numbered list instead of a centered
  // quote, with the card's height growing to fit however many were
  // selected — capped at a sane font floor rather than an unbounded
  // shrink loop, so a very large selection still renders promptly instead
  // of the auto-shrink loop spinning toward an unreadably tiny size.
  const badgeRadius = 30;
  const numWidth = badgeRadius * 2 + 24;
  let fontSize = 40;
  let blocks: { num: string; lines: string[] }[] = [];
  let lineHeight = fontSize * 1.45;
  for (; fontSize >= 26; fontSize -= 2) {
    scratch.font = `600 ${fontSize}px Georgia, "Times New Roman", serif`;
    blocks = input.verses.map((v) => ({ num: String(v.n), lines: wrapLines(scratch, v.text, maxWidth - numWidth) }));
    lineHeight = fontSize * 1.45;
    const totalLines = blocks.reduce((sum, b) => sum + b.lines.length, 0);
    const contentHeight = totalLines * lineHeight + (blocks.length - 1) * (lineHeight * 0.4);
    if (contentHeight < 2400 || fontSize <= 26) break;
  }

  scratch.font = `600 ${fontSize}px Georgia, "Times New Roman", serif`;
  const totalLines = blocks.reduce((sum, b) => sum + b.lines.length, 0);
  const contentHeight = totalLines * lineHeight + (blocks.length - 1) * (lineHeight * 0.4);
  const groupHeight = contentHeight + FOOTER_BLOCK_HEIGHT;
  const cardHeight = Math.max(MIN_CARD_HEIGHT, margin * 2 + groupHeight);

  const canvas = document.createElement("canvas");
  canvas.width = CARD_WIDTH;
  canvas.height = cardHeight;
  const ctx = canvas.getContext("2d");
  if (!ctx) return null;
  paintFrame(ctx, CARD_WIDTH, cardHeight, cardBg, frameColor, glowColor);
  paintDateStamp(ctx, CARD_WIDTH, cardHeight, verseInk, input.lang);

  ctx.textBaseline = "alphabetic";
  let y = (cardHeight - groupHeight) / 2 + fontSize;
  for (const block of blocks) {
    const badgeCenterY = y - fontSize * 0.33;
    ctx.beginPath();
    ctx.fillStyle = badgeBg;
    ctx.globalAlpha = badgeBgAlpha;
    ctx.arc(margin + badgeRadius, badgeCenterY, badgeRadius, 0, Math.PI * 2);
    ctx.fill();
    ctx.globalAlpha = 1;

    ctx.fillStyle = badgeTextColor;
    ctx.font = `700 ${Math.round(fontSize * 0.85)}px Georgia, "Times New Roman", serif`;
    ctx.textAlign = "center";
    fillWeightedText(ctx, block.num, margin + badgeRadius, badgeCenterY + fontSize * 0.3, fontSize * 0.85);

    ctx.fillStyle = verseInk;
    ctx.font = `600 ${fontSize}px Georgia, "Times New Roman", serif`;
    ctx.textAlign = "left";
    for (const line of block.lines) {
      fillWeightedText(ctx, line, margin + numWidth, y, fontSize);
      y += lineHeight;
    }
    y += lineHeight * 0.4;
  }

  paintFooter(ctx, CARD_WIDTH, y + 40, input.reference, dividerColor, referenceColor);

  return toFile(canvas);
}

// Flat background, an optional soft radial glow behind the content (dark
// mode only, at a reader's request -- a literal center-lit gradient from
// glow to the flat background color, matching a reference sample), and the
// top/bottom border bars.
function paintFrame(ctx: CanvasRenderingContext2D, w: number, h: number, bg: string, borderColor: string, glow: string | null): void {
  ctx.fillStyle = bg;
  ctx.fillRect(0, 0, w, h);
  if (glow) {
    const radius = Math.max(w, h) * 0.65;
    const gradient = ctx.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, radius);
    gradient.addColorStop(0, glow);
    gradient.addColorStop(1, bg);
    ctx.fillStyle = gradient;
    ctx.fillRect(0, 0, w, h);
  }
  ctx.fillStyle = borderColor;
  ctx.fillRect(0, 0, w, 14);
  ctx.fillRect(0, h - 14, w, 14);
}

// Faint "shared on" date stamp in the bottom-right corner, at a reader's
// request -- a record of when the card was generated, not the verse's own
// date (there isn't one). Deliberately today's date at render time, not
// something passed in, since the point is "when this copy was shared".
// Chinese translations get a Chinese-formatted date (e.g. "2026年12月15日"),
// matching the reference text's own language -- everything else stays
// English, at a reader's follow-up request.
function paintDateStamp(ctx: CanvasRenderingContext2D, w: number, h: number, ink: string, lang: ShareVersesInput["lang"]): void {
  const isChinese = lang === "zh-hant" || lang === "zh-hans";
  const label = isChinese
    ? new Date().toLocaleDateString(lang === "zh-hant" ? "zh-TW" : "zh-CN", { year: "numeric", month: "long", day: "numeric" })
    : new Date().toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric" });
  ctx.save();
  ctx.globalAlpha = 0.3;
  // Chinese: letter-spacing only (the cursive stack's CJK fallback
  // otherwise renders glyphs cramped together) -- the earlier 5% darker
  // ink was reverted back to the plain, nearly-transparent original
  // color at a reader's request.
  ctx.fillStyle = ink;
  if (isChinese) ctx.letterSpacing = "4px";
  ctx.font = `italic 32px "Brush Script MT", "Segoe Script", "Apple Chancery", cursive`;
  ctx.textAlign = "right";
  ctx.textBaseline = "alphabetic";
  ctx.fillText(label, w - 56, h - 44);
  ctx.restore();
}

// Decorative quotation-mark watermark behind the single-verse quote text --
// a translucent gold wash in dark mode (unchanged), a literal fully-opaque
// pale color in light mode (a reader's own "quotation watermark" swatch).
function paintQuoteMark(ctx: CanvasRenderingContext2D, topY: number, color: string, alpha: number): void {
  ctx.save();
  ctx.globalAlpha = alpha;
  ctx.fillStyle = color;
  ctx.font = `900 340px Georgia, "Times New Roman", serif`;
  ctx.textAlign = "left";
  ctx.textBaseline = "alphabetic";
  ctx.fillText("“", 70, topY);
  ctx.restore();
}

// Thin divider + reference citation, sized as part of the centered content
// group rather than pinned to the card's bottom edge. The two now take
// separate colors -- a reader's light-mode request distinguishes the
// divider line from the reference text's own color; dark mode passes the
// same color for both, unchanged.
function paintFooter(ctx: CanvasRenderingContext2D, w: number, y: number, reference: string, dividerColor: string, referenceColor: string): void {
  ctx.strokeStyle = dividerColor;
  ctx.globalAlpha = 0.6;
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(w / 2 - 60, y);
  ctx.lineTo(w / 2 + 60, y);
  ctx.stroke();
  ctx.globalAlpha = 1;

  ctx.fillStyle = referenceColor;
  ctx.font = `700 42px Georgia, "Times New Roman", serif`;
  ctx.textAlign = "center";
  fillWeightedText(ctx, reference, w / 2, y + 62, 42);
}

async function toFile(canvas: HTMLCanvasElement): Promise<File | null> {
  const blob: Blob | null = await new Promise((resolve) => canvas.toBlob(resolve, "image/png"));
  if (!blob) return null;
  return new File([blob], "verses.png", { type: "image/png" });
}
