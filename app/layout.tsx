import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Juan Manuel Díaz Burbano — Full Stack Developer",
  // Description intentionally omitted: it depends on approval #1 (the message).
  // See docs/16-approvals.md. Add it the moment that decision is signed.
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
