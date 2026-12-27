import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  poweredByHeader: false,
  images: {
    // AVIF primeiro, WebP como alternativa; o navegador escolhe o que suporta.
    formats: ["image/avif", "image/webp"],
    // A maior imagem do site tem 1024px; não precisa gerar versões 1920/2048/3840.
    deviceSizes: [640, 750, 828, 1080, 1200],
    minimumCacheTTL: 2678400, // 31 dias no cache da Vercel
  },
  experimental: {
    // CSS embutido no HTML, como no site original (sem requisição extra de CSS).
    inlineCss: true,
  },
  async headers() {
    return [
      {
        // Somente arquivos de imagem estáticos. HTML, checkout e rastreamento não recebem cache longo.
        source: "/img/:path*",
        headers: [{ key: "Cache-Control", value: "public, max-age=604800, stale-while-revalidate=86400" }],
      },
    ];
  },
  async rewrites() {
    // Mantém as páginas antigas que já existiam no site.
    return [
      { source: "/v2", destination: "/v2/index.html" },
      { source: "/antiga", destination: "/antiga/index.html" },
    ];
  },
};

export default nextConfig;
