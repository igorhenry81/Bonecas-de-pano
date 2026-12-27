import Image from "next/image";

export default function Hero() {
  return (
    <section className="hero creme">
      <div className="wrap">
        <h1>
          Aprenda a criar bonecas lindas e conheça o método que vai te levar a <span>faturar de 3 a 4 mil reais todo mês</span>
        </h1>
        {/* Imagem principal (LCP): carregada com prioridade, sem lazy loading */}
        <Image
          src="/img/hero.webp"
          alt="Curso Bonecas de Pano da Mariana"
          width={1024}
          height={827}
          preload
          loading="eager"
          fetchPriority="high"
          sizes="(max-width: 768px) 100vw, 560px"
        />
      </div>
    </section>
  );
}
