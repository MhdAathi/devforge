import type { Metadata, Viewport } from "next";
import { Newsreader, Public_Sans } from "next/font/google";
import "./globals.css";
import { appConfig } from "@/lib/app-config";
import { isIndexable, siteUrl } from "@/lib/env";

const display = Newsreader({ subsets: ["latin"], variable: "--font-display", display: "swap" });
const body = Public_Sans({ subsets: ["latin"], variable: "--font-body", display: "swap" });

export const metadata: Metadata = {
  metadataBase: new URL(siteUrl),
  title: { default: appConfig.name, template: `%s | ${appConfig.name}` },
  description: appConfig.description,
  // Preview and staging deployments must never be indexed.
  robots: isIndexable ? { index: true, follow: true } : { index: false, follow: false },
};

// Browser UI colour must be a literal here; keep it equal to --color-brand in globals.css.
// viewport-fit=cover lets the page use the full screen; globals.css then pads for notches and home bars.
export const viewport: Viewport = { themeColor: "#0f4c4a", viewportFit: "cover" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en-GB" className={`${display.variable} ${body.variable}`}>
      <body className="min-h-dvh">
        <a href="#main" className="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-4 focus:z-50 focus:rounded-control focus:bg-surface focus:px-4 focus:py-2 focus:font-semibold">
          Skip to main content
        </a>
        {children}
      </body>
    </html>
  );
}
