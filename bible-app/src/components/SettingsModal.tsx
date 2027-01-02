import { useEffect, useState, type ReactNode } from "react";
import { Capacitor } from "@capacitor/core";
import { useApp } from "../context/AppContext";
import { UI, LANGUAGES, fmt } from "../data/languages";
import { GENESIS_1 } from "../data/genesis1";
import { tts, type VoiceInfo } from "../lib/tts";
import { isReminderPermissionDenied, openNotificationSettings } from "../lib/planReminder";
import type { RetentionUnit } from "../lib/db";

const isNative = Capacitor.isNativePlatform();

const CHECK_PATH = "M5 13l4 4L19 7";

function CheckIcon() {
  return (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={3} strokeLinecap="round" strokeLinejoin="round">
      <path d={CHECK_PATH} />
    </svg>
  );
}

function Switch({ checked, onChange, label }: { checked: boolean; onChange: (v: boolean) => void; label: string }) {
  return (
    <label className="settings-switch">
      <input type="checkbox" checked={checked} onChange={(e) => onChange(e.target.checked)} aria-label={label} />
      <span className="settings-switch-track">
        <span className="settings-switch-knob">
          <CheckIcon />
        </span>
      </span>
    </label>
  );
}

function Badge({ variant, children }: { variant: string; children: ReactNode }) {
  return <div className={`settings-badge settings-badge--${variant}`}>{children}</div>;
}

const ICONS = {
  textSize: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round">
      <path d="M4 18V9l3-5 3 5v9M4 13h6" />
      <path d="M14 18l3.2-9h.6L21 18" />
      <path d="M15.2 15h4.6" />
    </svg>
  ),
  theme: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round">
      <circle cx="12" cy="12" r="4.2" />
      <path d="M12 3v2.4M12 18.6V21M4.2 12H6.6M17.4 12h2.4M6 6l1.6 1.6M16.4 16.4L18 18M18 6l-1.6 1.6M7.6 16.4L6 18" />
    </svg>
  ),
  voice: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round">
      <rect x="9" y="3" width="6" height="11" rx="3" />
      <path d="M5.5 11a6.5 6.5 0 0013 0" />
      <path d="M12 17.5V21M9 21h6" />
    </svg>
  ),
  speed: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round">
      <circle cx="12" cy="12" r="9" />
      <path d="M12 7v5l3.5 2" />
    </svg>
  ),
  offline: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round">
      <path d="M7 17a4 4 0 01-.6-7.96A5 5 0 0116.9 8.6 3.6 3.6 0 0116.5 17H7z" />
      <path d="M9.5 13l2 2 3.5-3.5" />
    </svg>
  ),
  book: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round">
      <path d="M12 6c-1.6-1.3-4-1.8-6-1.3v12.6c2-.5 4.4 0 6 1.3 1.6-1.3 4-1.8 6-1.3V4.7c-2-.5-4.4 0-6 1.3z" />
      <path d="M12 6v12.6" />
    </svg>
  ),
  bookRed: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round">
      <path d="M12 6c-1.6-1.3-4-1.8-6-1.3v12.6c2-.5 4.4 0 6 1.3 1.6-1.3 4-1.8 6-1.3V4.7c-2-.5-4.4 0-6 1.3z" />
      <path d="M8 9h2M14 9h2" strokeWidth={2.4} />
    </svg>
  ),
  link: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round">
      <rect x="3.5" y="8.5" width="7" height="7" rx="3" />
      <rect x="13.5" y="8.5" width="7" height="7" rx="3" />
      <path d="M10.5 12h3" />
    </svg>
  ),
  sliders: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round">
      <path d="M4 18h3M4 13h6M4 8h9" />
      <circle cx="10" cy="18" r="1.6" fill="currentColor" stroke="none" />
      <circle cx="14" cy="13" r="1.6" fill="currentColor" stroke="none" />
      <circle cx="17" cy="8" r="1.6" fill="currentColor" stroke="none" />
    </svg>
  ),
  bell: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round">
      <path d="M6 10a6 6 0 0112 0c0 3 1 4.5 1.6 5.5H4.4C5 14.5 6 13 6 10z" />
      <path d="M10 18.5a2 2 0 004 0" />
    </svg>
  ),
  note: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round">
      <path d="M6 4h9l3 3v13H6z" />
      <path d="M15 4v3h3" />
      <path d="M9 11h6M9 14.5h6" />
    </svg>
  ),
  refresh: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round">
      <path d="M19 8a7.4 7.4 0 00-13.8-2M5 4v4h4" />
      <path d="M5 16a7.4 7.4 0 0013.8 2M19 20v-4h-4" />
    </svg>
  ),
  info: (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round">
      <circle cx="12" cy="12" r="8.5" />
      <path d="M12 11v5.2" />
      <circle cx="12" cy="8" r="0.15" fill="currentColor" strokeWidth={2.6} />
    </svg>
  ),
  chevron: (
    <svg className="settings-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2} strokeLinecap="round" strokeLinejoin="round">
      <path d="M9 5l7 7-7 7" />
    </svg>
  ),
};

export function SettingsModal({ open, onClose, onOpenCredits }: { open: boolean; onClose: () => void; onOpenCredits: () => void }) {
  const {
    lang,
    settings,
    updateSettings,
    offlineReady,
    offlineCount,
    offlineTotal,
    updateAvailable,
    checkingForUpdate,
    checkForUpdate,
    applyUpdate,
  } = useApp();
  const t = UI[lang];

  // Voices load asynchronously on some browsers (empty on first paint,
  // populated once "voiceschanged" fires), so this re-reads the list on
  // that event rather than assuming it's ready immediately.
  const speechLang = LANGUAGES.find((l) => l.key === lang)?.speechLang ?? "en-US";
  const langPrefix = speechLang.split("-")[0];
  const [voices, setVoices] = useState<VoiceInfo[]>(() => tts.listVoices(langPrefix));
  useEffect(() => {
    setVoices(tts.listVoices(langPrefix));
    return tts.subscribeVoicesChanged(() => setVoices(tts.listVoices(langPrefix)));
  }, [langPrefix]);

  // On native, the device's voice catalog is otherwise only read once at
  // app startup, so a voice downloaded afterward in the phone's own voice
  // settings wouldn't appear here until the app fully relaunched. Opening
  // Settings is the moment that matters, so it re-queries the catalog
  // then — subscribeVoicesChanged above is what redraws the list once
  // that resolves.
  useEffect(() => {
    if (open) tts.refreshNativeVoices();
  }, [open]);
  // If the saved choice no longer appears in the (now novelty-filtered)
  // voice list — e.g. it was a novelty voice picked before that filter
  // existed — treat it as unset rather than showing a dropdown selection
  // that doesn't match any option.
  const savedVoiceURI = settings.voiceByLang[lang] ?? "";
  const chosenVoiceURI = voices.some((v) => v.voiceURI === savedVoiceURI) ? savedVoiceURI : "";

  // Buffered separately from settings.planRetention.amount: committing
  // Math.max(1, ...) on every keystroke made the field impossible to
  // clear and retype into, since a controlled input immediately snaps
  // back to displaying "1" the instant the user deletes the digit,
  // before they get a chance to type a new one. This lets the field
  // sit empty (or mid-edit) while typing, and only clamps/commits a
  // real value to settings once there's a valid number to commit — or
  // falls back to the last saved value on blur if left empty/invalid.
  const [retentionAmountText, setRetentionAmountText] = useState(String(settings.planRetention.amount));
  useEffect(() => {
    setRetentionAmountText(String(settings.planRetention.amount));
  }, [settings.planRetention.amount]);

  const [noteRetentionAmountText, setNoteRetentionAmountText] = useState(String(settings.noteRetention.amount));
  useEffect(() => {
    setNoteRetentionAmountText(String(settings.noteRetention.amount));
  }, [settings.noteRetention.amount]);

  // Re-checked each time Settings opens (not just once) since the reader may
  // have just come back from changing it by hand in system Settings -- see
  // lib/planReminder.ts for why this app can't prompt for it again itself.
  const [reminderPermDenied, setReminderPermDenied] = useState(false);
  useEffect(() => {
    if (!open || !settings.planReminderEnabled) return;
    isReminderPermissionDenied().then(setReminderPermDenied);
  }, [open, settings.planReminderEnabled]);

  return (
    <div className={`modal-screen settings-modal${open ? " open" : ""}`}>
      <div className="modal-head">
        <h2>{t.drawerSettings}</h2>
        <button type="button" className="modal-close" onClick={onClose} aria-label="Close">
          &#10005;
        </button>
      </div>
      <div className={`modal-body settings-body${lang === "zh-hant" || lang === "zh-hans" ? " zh" : ""}`}>

        <div className="settings-group">
          <div className="settings-group-head">
            {ICONS.textSize}
            <h3>{t.settingsDisplayGroupLabel}</h3>
          </div>
          <div className="settings-card">

            <div className="settings-item">
              <div className="settings-row1">
                <Badge variant="gold">{ICONS.textSize}</Badge>
                <div className="settings-text-col"><div className="settings-title">{t.fontSizeLabel}</div></div>
              </div>
              <input
                className="settings-slider"
                type="range"
                min={0.85}
                max={5}
                step={0.05}
                value={settings.fontScale}
                onChange={(e) => {
                  const v = Number(e.target.value);
                  updateSettings({ fontScale: v });
                  document.documentElement.style.setProperty("--font-scale", String(v));
                }}
              />
              <div className="font-preview">{`1:1  ${GENESIS_1[lang].verses[0].t}`}</div>
            </div>

            <div className="settings-item">
              <div className="settings-row1">
                <Badge variant="azure">{ICONS.theme}</Badge>
                <div className="settings-text-col"><div className="settings-title">{t.themeLabel}</div></div>
              </div>
              <div className="seg-row">
                {(["light", "dark", "auto"] as const).map((choice) => (
                  <button
                    key={choice}
                    type="button"
                    className={`seg-btn${settings.theme === choice ? " active" : ""}`}
                    onClick={() => updateSettings({ theme: choice })}
                  >
                    {choice === "light" ? t.themeLight : choice === "dark" ? t.themeDark : t.themeAuto}
                  </button>
                ))}
              </div>
            </div>

          </div>
        </div>

        <div className="settings-card">
          <div className="settings-item">
            <div className="settings-row1">
              <Badge variant="blue">{ICONS.voice}</Badge>
              <div className="settings-text-col"><div className="settings-title">{t.voiceLabel}</div></div>
            </div>
            {isNative && voices.length > 0 && <div className="empty-note">{t.voiceNativeHintLabel}</div>}
            {voices.length > 0 ? (
              <div className="voice-row">
                <select
                  className="voice-select"
                  value={chosenVoiceURI}
                  onChange={(e) => updateSettings({ voiceByLang: { ...settings.voiceByLang, [lang]: e.target.value || undefined } })}
                >
                  <option value="">{t.voiceAutoLabel}</option>
                  {voices.map((v) => (
                    <option key={v.voiceURI} value={v.voiceURI}>
                      {v.name}
                    </option>
                  ))}
                </select>
                <button
                  type="button"
                  className="voice-preview-btn"
                  onClick={() => tts.toggle("voice-preview", GENESIS_1[lang].verses[0].t, lang, chosenVoiceURI || undefined)}
                >
                  {t.voicePreviewLabel}
                </button>
              </div>
            ) : (
              <div className="empty-note">{t.voiceNoneLabel}</div>
            )}
          </div>

          <div className="settings-item">
            <div className="settings-row1">
              <Badge variant="blue">{ICONS.speed}</Badge>
              <div className="settings-text-col"><div className="settings-title">{t.speechRateLabel}</div></div>
              <div className="settings-right"><span className="speech-rate-value">{settings.speechRate.toFixed(2)}x</span></div>
            </div>
            <input
              className="settings-slider"
              type="range"
              min={0.2}
              max={1.2}
              step={0.05}
              value={settings.speechRate}
              onChange={(e) => updateSettings({ speechRate: Number(e.target.value) })}
            />
            <div className="speech-rate-labels">
              <span>{t.speechRateSlowerLabel}</span>
              <span>{t.speechRateNormalLabel}</span>
              <span>{t.speechRateFasterLabel}</span>
            </div>
          </div>
        </div>

        <div className="settings-card">
          <div className="settings-item">
            <div className="settings-row1">
              <Badge variant="green">{ICONS.offline}</Badge>
              <div className="settings-text-col"><div className="settings-title">{t.offlineStatusLabel}</div></div>
            </div>
            <div className={`offline-status${offlineReady ? " ready" : ""}`}>
              <span className="dot" />
              {offlineReady ? t.offlineReadyLabel : fmt(t.offlinePreparingTpl, { n: offlineCount, total: offlineTotal })}
            </div>
          </div>
        </div>

        <div className="settings-group">
          <div className="settings-group-head">
            {ICONS.book}
            <h3>{t.settingsReadingGroupLabel}</h3>
          </div>
          <div className="settings-card">

            <div className="settings-item">
              <div className="settings-row1">
                <Badge variant="gold">{ICONS.book}</Badge>
                <div className="settings-text-col">
                  <div className="settings-title">{t.planRetentionSectionLabel}</div>
                  <div className="settings-subtitle">{t.planRetentionToggleLabel}</div>
                </div>
                <div className="settings-right">
                  <Switch
                    checked={settings.planRetention.enabled}
                    onChange={(v) => updateSettings({ planRetention: { ...settings.planRetention, enabled: v } })}
                    label={t.planRetentionToggleLabel}
                  />
                </div>
              </div>
              {settings.planRetention.enabled && (
                <div className="retention-detail-row">
                  <span>{t.planRetentionAfterLabel}</span>
                  <input
                    type="number"
                    min={1}
                    className="retention-amount-input"
                    value={retentionAmountText}
                    onChange={(e) => {
                      const text = e.target.value;
                      setRetentionAmountText(text);
                      const n = Number(text);
                      if (text !== "" && Number.isFinite(n) && n >= 1) {
                        updateSettings({ planRetention: { ...settings.planRetention, amount: Math.floor(n) } });
                      }
                    }}
                    onBlur={() => setRetentionAmountText(String(settings.planRetention.amount))}
                  />
                  <select
                    className="voice-select retention-unit-select"
                    value={settings.planRetention.unit}
                    onChange={(e) => updateSettings({ planRetention: { ...settings.planRetention, unit: e.target.value as RetentionUnit } })}
                  >
                    <option value="days">{t.planRetentionUnitDays}</option>
                    <option value="months">{t.planRetentionUnitMonths}</option>
                    <option value="years">{t.planRetentionUnitYears}</option>
                  </select>
                </div>
              )}
            </div>

            <div className="settings-item">
              <div className="settings-row1">
                <Badge variant="red">{ICONS.bookRed}</Badge>
                <div className="settings-text-col">
                  <div className="settings-title">{t.redLetterSectionLabel}</div>
                  <div className="settings-subtitle">{t.redLetterToggleLabel}</div>
                </div>
                <div className="settings-right">
                  <Switch
                    checked={settings.redLetterEnabled}
                    onChange={(v) => updateSettings({ redLetterEnabled: v })}
                    label={t.redLetterToggleLabel}
                  />
                </div>
              </div>
            </div>

            <div className="settings-item">
              <div className="settings-row1">
                <Badge variant="azure">{ICONS.link}</Badge>
                <div className="settings-text-col">
                  <div className="settings-title">{t.crossRefsSectionLabel}</div>
                  <div className="settings-subtitle">{t.crossRefsToggleLabel}</div>
                </div>
                <div className="settings-right">
                  <Switch
                    checked={settings.crossRefsEnabled}
                    onChange={(v) => updateSettings({ crossRefsEnabled: v })}
                    label={t.crossRefsToggleLabel}
                  />
                </div>
              </div>
            </div>

            <div className="settings-item">
              <div className="settings-row1">
                <Badge variant="azure">{ICONS.sliders}</Badge>
                <div className="settings-text-col"><div className="settings-title">{t.xrefSizeLabel}</div></div>
              </div>
              <input
                className="settings-slider"
                type="range"
                min={1}
                max={2}
                step={0.1}
                value={settings.xrefScale}
                onChange={(e) => {
                  const v = Number(e.target.value);
                  updateSettings({ xrefScale: v });
                  document.documentElement.style.setProperty("--xref-scale", String(v));
                }}
              />
              <div className="xref-row xref-preview">
                <span className="xref-label">{t.xrefSeeAlsoLabel}</span>
                <span className="xref-tag">Mark 4:35</span>
                <span className="xref-tag">Luke 8:22</span>
              </div>
            </div>

          </div>
        </div>

        {isNative && (
          <div className="settings-card">
            <div className="settings-item">
              <div className="settings-row1">
                <Badge variant="pink">{ICONS.bell}</Badge>
                <div className="settings-text-col">
                  <div className="settings-title">{t.planReminderSectionLabel}</div>
                  <div className="settings-subtitle">{t.planReminderToggleLabel}</div>
                </div>
                <div className="settings-right">
                  <Switch
                    checked={settings.planReminderEnabled}
                    onChange={(v) => updateSettings({ planReminderEnabled: v })}
                    label={t.planReminderToggleLabel}
                  />
                </div>
              </div>
              {settings.planReminderEnabled && (
                <>
                  <div className="retention-detail-row">
                    <span>{t.planReminderTimeLabel}</span>
                    <input
                      type="time"
                      className="retention-amount-input"
                      value={settings.planReminderTime}
                      onChange={(e) => updateSettings({ planReminderTime: e.target.value })}
                    />
                  </div>
                  <div className="retention-detail-row reminder-message-row">
                    <span>{t.planReminderMessageLabel}</span>
                    <textarea
                      className="reminder-message-textarea"
                      maxLength={120}
                      rows={2}
                      placeholder={t.planReminderNotificationBody}
                      value={settings.planReminderMessage}
                      onChange={(e) => updateSettings({ planReminderMessage: e.target.value })}
                    />
                  </div>
                  {reminderPermDenied && (
                    <div className="retention-detail-row reminder-perm-row">
                      <span>{t.planReminderPermissionDeniedToast}</span>
                      <button type="button" className="settings-secondary-btn" onClick={() => openNotificationSettings()}>
                        {t.planReminderOpenSettingsButton}
                      </button>
                    </div>
                  )}
                </>
              )}
            </div>
          </div>
        )}

        <div className="settings-card">
          <div className="settings-item">
            <div className="settings-row1">
              <Badge variant="green">{ICONS.note}</Badge>
              <div className="settings-text-col">
                <div className="settings-title">{t.noteRetentionSectionLabel}</div>
                <div className="settings-subtitle">{t.noteRetentionToggleLabel}</div>
              </div>
              <div className="settings-right">
                <Switch
                  checked={settings.noteRetention.enabled}
                  onChange={(v) => updateSettings({ noteRetention: { ...settings.noteRetention, enabled: v } })}
                  label={t.noteRetentionToggleLabel}
                />
              </div>
            </div>
            {settings.noteRetention.enabled && (
              <div className="retention-detail-row">
                <span>{t.planRetentionAfterLabel}</span>
                <input
                  type="number"
                  min={1}
                  className="retention-amount-input"
                  value={noteRetentionAmountText}
                  onChange={(e) => {
                    const text = e.target.value;
                    setNoteRetentionAmountText(text);
                    const n = Number(text);
                    if (text !== "" && Number.isFinite(n) && n >= 1) {
                      updateSettings({ noteRetention: { ...settings.noteRetention, amount: Math.floor(n) } });
                    }
                  }}
                  onBlur={() => setNoteRetentionAmountText(String(settings.noteRetention.amount))}
                />
                <select
                  className="voice-select retention-unit-select"
                  value={settings.noteRetention.unit}
                  onChange={(e) => updateSettings({ noteRetention: { ...settings.noteRetention, unit: e.target.value as RetentionUnit } })}
                >
                  <option value="days">{t.planRetentionUnitDays}</option>
                  <option value="months">{t.planRetentionUnitMonths}</option>
                  <option value="years">{t.planRetentionUnitYears}</option>
                </select>
              </div>
            )}
          </div>
        </div>

        <div className="settings-group">
          <div className="settings-group-head settings-group-head--muted">
            {ICONS.info}
            <h3>{t.settingsAppInfoGroupLabel}</h3>
          </div>
          <div className="settings-card">

            <div
              className={`settings-item settings-update-row${updateAvailable ? " available" : ""}`}
              onClick={() => {
                if (updateAvailable) applyUpdate();
                else if (!checkingForUpdate) checkForUpdate();
              }}
              style={checkingForUpdate ? { opacity: 0.6, pointerEvents: "none" } : undefined}
            >
              <div className="settings-row1">
                <Badge variant={updateAvailable ? "available" : "azure"}>{ICONS.refresh}</Badge>
                <div className="settings-text-col"><div className="settings-title">{t.updateStatusLabel}</div></div>
                <div className="settings-right">
                  {updateAvailable ? (
                    <button type="button" className="settings-update-pill" onClick={(e) => { e.stopPropagation(); applyUpdate(); }}>
                      {t.updateApplyButton}
                    </button>
                  ) : (
                    ICONS.chevron
                  )}
                </div>
              </div>
              <div className="update-hint">
                {checkingForUpdate ? t.updateCheckingLabel : updateAvailable ? t.updateAvailableLabel : t.updateUpToDateLabel}
              </div>
            </div>

            <div className="settings-item">
              <div className="settings-row1">
                <Badge variant="neutral">{ICONS.info}</Badge>
                <div className="settings-text-col"><div className="settings-title">{t.aboutLabel}</div></div>
              </div>
              <div className="about-row">
                <span>{t.versionLabel}</span>
                <span className="v">0.1.0</span>
              </div>
              <button type="button" className="settings-secondary-btn" onClick={onOpenCredits}>
                {t.creditsButtonLabel}
              </button>
            </div>

          </div>
        </div>

      </div>
    </div>
  );
}
