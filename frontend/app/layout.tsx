import "./globals.css";
import { IBM_Plex_Sans_Arabic } from "next/font/google";

const arabicFont = IBM_Plex_Sans_Arabic({
  subsets: ["arabic"],
  weight: ["400", "500", "600", "700"],
  variable: "--font-ibm-plex-arabic",
});

export const metadata = {
  title: "منصة الاستشارات القانونية | Saudi Legal RAG",
  description: "منصة بحث قانوني ذكية للأنظمة السعودية",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="ar" dir="rtl" className={arabicFont.variable}>
      <body className="font-arabic bg-ink text-parchment antialiased">
        {children}
      </body>
    </html>
  );
}
