import type { Metadata, Viewport } from "next";
import { Bricolage_Grotesque, Instrument_Sans } from "next/font/google";
import "./globals.css";
import { SiteFooter } from "@/components/sections/site-footer";
import { SiteHeader } from "@/components/sections/site-header";
import { organizationJsonLd, serializeJsonLd } from "@/lib/json-ld";
import { isIndexable, siteConfig } from "@/lib/site";

const display = Bricolage_Grotesque({ subsets: ["latin"], variable: "--font-display-face", display: "swap" });
const body = Instrument_Sans({ subsets: ["latin"], variable: "--font-body", display: "swap" });

export const metadata: Metadata = {
  metadataBase: new URL(siteConfig.url),
  title: { default: siteConfig.name, template: `%s | ${siteConfig.name}` },
  description: siteConfig.description,
  alternates: { canonical: "./" },
  openGraph: { type: "website", siteName: siteConfig.name, locale: siteConfig.locale.replace("-", "_") },
  // Preview and staging deployments must never be indexed.
  robots: isIndexable ? { index: true, follow: true } : { index: false, follow: false },
};

// Browser UI colour must be a literal here; keep it equal to --color-brand in globals.css.
// viewport-fit=cover lets the page use the full screen; globals.css then pads for notches and home bars.
export const viewport: Viewport = { themeColor: "#0f1714", viewportFit: "cover" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en-GB" className={`${display.variable} ${body.variable}`}>
      <body className="flex min-h-dvh flex-col">
        <a href="#main" className="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-4 focus:z-50 focus:rounded-control focus:bg-surface focus:px-4 focus:py-2 focus:font-semibold">
          Skip to main content
        </a>
        <SiteHeader />
        <main id="main" className="flex-1">{children}</main>
        <SiteFooter />
        {/* JSON-LD built by serializeJsonLd (JSON.stringify with "<" escaped), never from user input. */}
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: serializeJsonLd(organizationJsonLd) }} />
      </body>
    </html>
  );
}
