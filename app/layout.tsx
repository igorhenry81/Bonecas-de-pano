import type { Metadata, Viewport } from "next";
import localFont from "next/font/local";
import "./globals.css";

// Mesmas famílias e pesos do site original (antes vinham do Google Fonts), agora servidas pelo próprio domínio.
// Arquivos em public/fonts (Fontsource, licença OFL), subconjunto "latin" — cobre todos os acentos do português.
const montserrat = localFont({ src: "../public/fonts/montserrat-latin-wght-normal.woff2", weight: "400 700", variable: "--f-montserrat", display: "swap" });
const roboto = localFont({ src: "../public/fonts/roboto-latin-wght-normal.woff2", weight: "400 700", variable: "--f-roboto", display: "swap" });
const robotoSlab = localFont({ src: "../public/fonts/roboto-slab-latin-wght-normal.woff2", weight: "400", variable: "--f-robotoslab", display: "swap", preload: false });
const poppins = localFont({
  src: [
    { path: "../public/fonts/poppins-latin-500-normal.woff2", weight: "500", style: "normal" },
    { path: "../public/fonts/poppins-latin-600-normal.woff2", weight: "600", style: "normal" },
    { path: "../public/fonts/poppins-latin-700-normal.woff2", weight: "700", style: "normal" },
    { path: "../public/fonts/poppins-latin-800-normal.woff2", weight: "800", style: "normal" },
    { path: "../public/fonts/poppins-latin-900-normal.woff2", weight: "900", style: "normal" },
  ],
  variable: "--f-poppins",
  display: "swap",
  preload: false,
});

export const metadata: Metadata = {
  title: "Curso Bonecas de Pano – Inscreva-se Agora Mesmo",
  description: "Aprenda a criar bonecas de pano lindas. Mais de 70 videoaulas completas e detalhadas, moldes e certificado.",
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: "#FF0078",
};

// Rastreamento (Sentinel) — idêntico ao original. Ele mesmo carrega o Pixel da Meta e envia o PageView.
const SENTINEL = `(function(s,e,n,t,i){s[n]=s[n]||function(){(s[n].q=s[n].q||[]).push(arguments)};
var js=e.createElement('script');js.async=1;js.src=t+'?tid='+i;
e.head.appendChild(js)})(window,document,'sentinel','https://trackk.bonecasdepano.com.br/api/t/tracker.js','3640a620-12ee-4666-8caf-b9c938386127');`;

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  const fonts = [montserrat.variable, roboto.variable, poppins.variable, robotoSlab.variable].join(" ");
  return (
    <html lang="pt-BR" className={fonts} data-scroll-behavior="smooth">
      <head>
        <link rel="preconnect" href="https://trackk.bonecasdepano.com.br" />
        <link rel="preconnect" href="https://connect.facebook.net" crossOrigin="" />
        <link rel="preconnect" href="https://www.facebook.com" />
        <link rel="preload" as="script" href="https://trackk.bonecasdepano.com.br/api/t/tracker.js?tid=3640a620-12ee-4666-8caf-b9c938386127" />
        <script dangerouslySetInnerHTML={{ __html: SENTINEL }} />
        {/* painel.cyou — idêntico ao original */}
        <script src="https://www.painel.cyou/live.js" data-area="7a1853e57da383752dc1881b" async {...{ nowprocket: "" }} />
      </head>
      <body>{children}</body>
    </html>
  );
}
