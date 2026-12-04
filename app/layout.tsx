import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Juan Manuel Díaz Burbano — Desarrollador Full Stack",
  // La descripción se omite a propósito: depende de la aprobación #1 (el mensaje).
  // Ver 16-approvals.md. Se añade en cuanto esa decisión se firme.
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="es">
      <body>{children}</body>
    </html>
  );
}
