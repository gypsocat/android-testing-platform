import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Web Test Lab",
  description: "AI-powered web automation testing platform"
};

export default function RootLayout({
  children
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="zh-CN">
      <body>{children}</body>
    </html>
  );
}
