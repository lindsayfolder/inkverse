import { useEffect, useState } from "react";
import { Capacitor } from "@capacitor/core";
import { useApp } from "../context/AppContext";
import { UI, LANGUAGES, fmt } from "../data/languages";
import { GENESIS_1 } from "../data/genesis1";
import { tts, type VoiceInfo } from "../lib/tts";
import type { RetentionUnit } from "../lib/db";

const isNative = Capacitor.isNativePlatform();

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

  return (
    <div className={`modal-screen${open ? " open" : ""}`}>
      <div className="modal-head">
        <h2>{t.drawerSettings}</h2>
        <button type="button" className="modal-close" onClick={onClose} aria-label="Close">
          &#10005;
        </button>
      </div>
      <div className={`modal-body settings-body${lang === "zh-hant" || lang === "zh-hans" ? " zh" : ""}`}>
        <div className="settings-section">
          <div className="settings-label">{t.fontSizeLabel}</div>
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

        <div className="settings-section">
          <div className="settings-label">{t.themeLabel}</div>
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

        <div className="settings-section">
          <div className="settings-label">{t.voiceLabel}</div>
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

        <div className="settings-section">
          <div className="settings-label">{t.offlineStatusLabel}</div>
          <div className={`offline-status${offlineReady ? " ready" : ""}`}>
            <span className="dot" />
            {offlineReady ? t.offlineReadyLabel : fmt(t.offlinePreparingTpl, { n: offlineCount, total: offlineTotal })}
          </div>
        </div>

        <div className="settings-section">
          <div className="settings-label">{t.planRetentionSectionLabel}</div>
          <label className="retention-toggle-row">
            <input
              type="checkbox"
              checked={settings.planRetention.enabled}
              onChange={(e) => updateSettings({ planRetention: { ...settings.planRetention, enabled: e.target.checked } })}
            />
            <span>{t.planRetentionToggleLabel}</span>
          </label>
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

        <div className="settings-section">
          <div className="settings-label">{t.redLetterSectionLabel}</div>
          <label className="retention-toggle-row">
            <input
              type="checkbox"
              checked={settings.redLetterEnabled}
              onChange={(e) => updateSettings({ redLetterEnabled: e.target.checked })}
            />
            <span>{t.redLetterToggleLabel}</span>
          </label>
        </div>

        <div className="settings-section">
          <div className="settings-label">{t.crossRefsSectionLabel}</div>
          <label className="retention-toggle-row">
            <input
              type="checkbox"
              checked={settings.crossRefsEnabled}
              onChange={(e) => updateSettings({ crossRefsEnabled: e.target.checked })}
            />
            <span>{t.crossRefsToggleLabel}</span>
          </label>
          <div className="settings-label xref-size-label">{t.xrefSizeLabel}</div>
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

        {isNative && (
          <div className="settings-section">
            <div className="settings-label">{t.planReminderSectionLabel}</div>
            <label className="retention-toggle-row">
              <input
                type="checkbox"
                checked={settings.planReminderEnabled}
                onChange={(e) => updateSettings({ planReminderEnabled: e.target.checked })}
              />
              <span>{t.planReminderToggleLabel}</span>
            </label>
            {settings.planReminderEnabled && (
              <div className="retention-detail-row">
                <span>{t.planReminderTimeLabel}</span>
                <input
                  type="time"
                  className="retention-amount-input"
                  value={settings.planReminderTime}
                  onChange={(e) => updateSettings({ planReminderTime: e.target.value })}
                />
              </div>
            )}
          </div>
        )}

        <div className="settings-section">
          <div className="settings-label">{t.noteRetentionSectionLabel}</div>
          <label className="retention-toggle-row">
            <input
              type="checkbox"
              checked={settings.noteRetention.enabled}
              onChange={(e) => updateSettings({ noteRetention: { ...settings.noteRetention, enabled: e.target.checked } })}
            />
            <span>{t.noteRetentionToggleLabel}</span>
          </label>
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

        <div className="settings-section">
          <div className="settings-label">{t.updateStatusLabel}</div>
          {updateAvailable ? (
            <button type="button" className="update-btn available" onClick={() => applyUpdate()}>
              {t.updateAvailableLabel} — {t.updateApplyButton}
            </button>
          ) : (
            <button type="button" className="update-btn" disabled={checkingForUpdate} onClick={() => checkForUpdate()}>
              {checkingForUpdate ? t.updateCheckingLabel : t.updateCheckButton}
            </button>
          )}
          {!updateAvailable && !checkingForUpdate && (
            <div className="update-hint">{t.updateUpToDateLabel}</div>
          )}
        </div>

        <div className="settings-section settings-about">
          <div className="settings-label">{t.aboutLabel}</div>
          <div className="about-row">
            <span>{t.versionLabel}</span>
            <span className="v">0.1.0</span>
          </div>
          <button type="button" className="update-btn" onClick={onOpenCredits}>
            {t.creditsButtonLabel}
          </button>
        </div>
      </div>
    </div>
  );
}
