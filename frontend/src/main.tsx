import { Component, StrictMode, type ErrorInfo, type ReactNode } from "react";
import { createRoot } from "react-dom/client";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { App } from "./App";
import { LanguageProvider } from "./i18n";
import { initializeRuntime } from "./runtime";
import { errorReporting } from "./lib/error-reporting";
import "./styles.css";

class AppErrorBoundary extends Component<
  { children: ReactNode },
  { error: Error | null }
> {
  state: { error: Error | null } = { error: null };

  static getDerivedStateFromError(error: Error) {
    return { error };
  }

  componentDidCatch(error: Error, info: ErrorInfo) {
    void errorReporting.report(
      errorReporting.createReport("react", error, { componentStack: info.componentStack }),
    );
  }

  render() {
    if (this.state.error) {
      return (
        <div className="error-boundary-fallback" role="alert">
          <h2>Something went wrong</h2>
          <p>{this.state.error.message || "Unexpected rendering error."}</p>
          <button type="button" onClick={() => window.location.reload()}>
            Reload
          </button>
        </div>
      );
    }
    return this.props.children;
  }
}

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 2_000,
      retry: 1,
      refetchOnWindowFocus: true,
    },
  },
});

async function bootstrap() {
  const root = document.getElementById("root");
  if (!root) throw new Error("CellWiki root element is unavailable");
  root.textContent = "Starting CewiPilot Runtime…";
  // Resolve the random sidecar origin and launch token before any Product request.
  await initializeRuntime();

  // Initialize global error handlers for error reporting
  errorReporting.initialize();
  createRoot(root).render(
    <StrictMode>
      <AppErrorBoundary>
        <QueryClientProvider client={queryClient}>
          <LanguageProvider><App /></LanguageProvider>
        </QueryClientProvider>
      </AppErrorBoundary>
    </StrictMode>,
  );
}

void bootstrap();
