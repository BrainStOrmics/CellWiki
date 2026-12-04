import { Moon, Sun } from "lucide-react";
import { useEffect, useState } from "react";
import { productFetch } from "../runtime";
import { useUiStore } from "../stores/ui-store";
import type { AppSettings } from "../types";

function systemPrefersDark(): boolean {
  return typeof window !== "undefined" && window.matchMedia("(prefers-color-scheme: dark)").matches;
}

/** Apply theme from global ~/.cellwiki/settings.json (`ui.theme`) and persist toggles back to it. */
export function ThemeToggle({ lightLabel, darkLabel }: { lightLabel: string; darkLabel: string }) {
  const themeOverride = useUiStore((state) => state.themeOverride);
  const setThemeOverride = useUiStore((state) => state.setThemeOverride);
  const clearThemeOverride = useUiStore((state) => state.clearThemeOverride);
  const [systemDark, setSystemDark] = useState(systemPrefersDark);

  useEffect(() => {
    let active = true;
    void productFetch("/api/settings")
      .then((response) => (response.ok ? (response.json() as Promise<AppSettings>) : null))
      .then((payload) => {
        if (!active || !payload?.ui_theme) return;
        const normalized = payload.ui_theme.toLowerCase();
        if (normalized === "dark" || normalized.startsWith("dark-")) {
          setThemeOverride("dark");
        } else if (normalized === "light" || normalized.startsWith("light-")) {
          setThemeOverride("light");
        } else {
          clearThemeOverride();
        }
      })
      .catch(() => {
        // Offline or test environments without /api/settings fall back cleanly to OS theme.
      });
    return () => {
      active = false;
    };
  }, [setThemeOverride, clearThemeOverride]);

  useEffect(() => {
    const media = window.matchMedia("(prefers-color-scheme: dark)");
    setSystemDark(media.matches);
    if (themeOverride) return;
    const handleChange = (event: MediaQueryListEvent) => setSystemDark(event.matches);
    media.addEventListener?.("change", handleChange);
    return () => media.removeEventListener?.("change", handleChange);
  }, [themeOverride]);

  const isDark = themeOverride ? themeOverride === "dark" : systemDark;

  useEffect(() => {
    document.documentElement.dataset.theme = isDark ? "dark" : "light";
    document.documentElement.style.colorScheme = isDark ? "dark" : "light";
  }, [isDark]);

  const nextTheme = isDark ? "light" : "dark";
  const label = isDark ? lightLabel : darkLabel;

  function toggleTheme() {
    setThemeOverride(nextTheme);
    void productFetch("/api/settings", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ scope: "global", ui_theme: nextTheme }),
    }).catch(() => {
      // Best-effort persistence to global settings.json.
    });
  }

  return (
    <button
      className="theme-toggle"
      type="button"
      onClick={toggleTheme}
      title={label}
      aria-label={label}
    >
      {isDark ? <Sun size={14} /> : <Moon size={14} />}
    </button>
  );
}
